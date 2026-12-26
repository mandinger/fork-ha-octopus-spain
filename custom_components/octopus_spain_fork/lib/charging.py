"""Intelligent Octopus Go: queries, models and rules for smart EV charging.

Pure code, without network or Home Assistant. See docs/FEATURE_PORT_PLAN.md.
"""
from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, replace
from datetime import datetime, time, timedelta, timezone
from math import ceil
from typing import Any
from zoneinfo import ZoneInfo

_STATUS_FIELDS = "stateOfCharge { value timestamp } activePower { value timestamp }"

DEVICES_QUERY = """
query getChargingDevices($account: String!) {
  devices(accountNumber: $account) {
    __typename
    id
    name
    status {
      currentState
      isSuspended
      ... on SmartFlexVehicleStatus { %s }
      ... on SmartFlexChargePointStatus { %s }
    }
    preferences { targetType unit mode schedules { dayOfWeek time min max } }
    preferenceSetting { scheduleSettings { timeFrom timeTo timeStep min max step } }
    capabilities { __typename capabilitySupport { supportType } }
    ... on SmartFlexVehicle { make model vehicleBatterySize chargePointPowerOutput }
    ... on SmartFlexChargePoint { make model vehicleBatterySize chargePointPowerOutput }
  }
}
""" % (_STATUS_FIELDS, _STATUS_FIELDS)

PLANNED_QUERY = """
query getPlannedCharges($device: String!) {
  flexPlannedDispatches(deviceId: $device) { start end type energyAddedKwh }
}
"""

SESSIONS_QUERY = """
query getChargingSessions($account: String!, $device: String!) {
  devices(accountNumber: $account, deviceId: $device) {
    ... on ElectricDevice {
      chargingSessions(last: 10, sessionTypes: [SMART, BOOST]) {
        edges {
          node {
            start
            end
            stateOfChargeChange
            stateOfChargeFinal
            energyAdded { value }
            ... on SmartFlexChargingSession {
              type
              problems {
                ... on SmartFlexChargingError { cause }
                ... on SmartFlexChargingTruncation { truncationCause }
              }
            }
          }
        }
      }
    }
  }
}
"""

SET_GOAL_MUTATION = """
mutation setChargeGoal($input: SmartFlexDevicePreferencesInput!) {
  setDevicePreferences(input: $input) { id }
}
"""

SMART_CONTROL_MUTATION = """
mutation setSmartControl($input: SmartControlInput!) {
  updateDeviceSmartControl(input: $input) { id }
}
"""

BOOST_MUTATION = """
mutation setBoostCharge($input: UpdateBoostChargeInput!) {
  updateBoostCharge(input: $input) { id }
}
"""

SMART = "SMART"
STATE_READY = "SMART_CONTROL_CAPABLE"
STATE_BOOSTING = "BOOSTING"

CAN_SET_GOAL = "FlexUpdatePreferencesCapability"
CAN_PAUSE = "FlexSuspendDeviceCapability"
CAN_START_BOOST = "FlexTriggerBoostChargeCapability"
CAN_STOP_BOOST = "FlexCancelBoostChargeCapability"
# Other support types mean that the control only works in another company's app.
_SUPPORTED_HERE = "FLEX_SERVICE"

_DAYS = ("MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY")
_TARGET_IS_ADDED = {"ABSOLUTE_STATE_OF_CHARGE": False, "RELATIVE_STATE_OF_CHARGE": True}

# The devices query also returns inverters, batteries and other devices.
_CHARGING_TYPES = {"SmartFlexVehicle", "SmartFlexChargePoint"}
_RETIRED = "RETIRED"

# Octopus prices the car's energy by mainland time, also in the Canary Islands.
SOLAR_TIMEZONE = ZoneInfo("Europe/Madrid")
SOLAR_START_HOUR = 12
SOLAR_END_HOUR = 17

# Part of the energy that reaches the battery. Octopus's own plans use about the same.
CHARGING_EFFICIENCY = 0.9
# Cars do not charge with less.
LOWEST_AMPS = 5

# Slots or sessions this close together are one charge.
_SAME_CHARGE_GAP = timedelta(minutes=5)
# Octopus closes a session and opens another when it changes the plan. Not a problem.
_REPLANNED = "CHARGING_OPTIMISATION_CREATED"

# What each API state means for the user. SMART_CONTROL_IN_PROGRESS covers both a
# planned and a running charge; charger_status() tells them apart with the plan.
STATUS_SMART_CHARGING = "smart_charging"
STATUS_SCHEDULED = "scheduled"
STATUS_PAUSED = "paused"
STATUS_UNPLUGGED = "unplugged"
STATUS_BY_STATE = {
    STATE_READY: "ready",
    "SMART_CONTROL_IN_PROGRESS": STATUS_SCHEDULED,
    STATE_BOOSTING: "boosting",
    "SMART_CONTROL_OFF": STATUS_PAUSED,
    "SMART_CONTROL_NOT_AVAILABLE": STATUS_UNPLUGGED,
    "LOST_CONNECTION": "connection_lost",
    "AUTHENTICATION_PENDING": "setting_up",
    "AUTHENTICATION_COMPLETE": "setting_up",
    "TEST_CHARGE_IN_PROGRESS": "setting_up",
    "TEST_CHARGE_NOT_AVAILABLE": "setting_up",
    "SETUP_COMPLETE": "setting_up",
    "AUTHENTICATION_FAILED": "needs_attention",
    "TEST_CHARGE_FAILED": "needs_attention",
    "PENDING_RETIREMENT": "needs_attention",
}
STATUSES = [*dict.fromkeys([STATUS_SMART_CHARGING, *STATUS_BY_STATE.values()])]


@dataclass(frozen=True, slots=True)
class Reading:
    """A value the car reported and when."""

    value: float
    at: datetime | None


@dataclass(frozen=True, slots=True)
class ChargeGoal:
    """What the user asked for: one target and one time, the same every day.

    The target is a battery level for a car. Chargers do not know the level, so for
    them it is the percentage to add (``added``).
    """

    target: float
    ready_by: time
    minimum: float | None
    added: bool


@dataclass(frozen=True, slots=True)
class GoalLimits:
    """The targets and times Octopus accepts for a device."""

    lowest: float
    highest: float
    step: float
    times: tuple[time, ...]


@dataclass(frozen=True, slots=True)
class ChargingDevice:
    """A car or charger that Octopus controls."""

    id: str
    name: str
    make: str | None
    model: str | None
    state: str | None
    suspended: bool
    battery: Reading | None
    power: Reading | None
    goal: ChargeGoal | None
    limits: GoalLimits | None
    capabilities: frozenset[str]
    # Given when the car was connected. Octopus plans with them, whatever the real power is.
    battery_kwh: float | None = None
    charger_kw: float | None = None


@dataclass(frozen=True, slots=True)
class ChargeSlot:
    """A planned charge. ``kind`` is SMART, BOOST or TEST."""

    start: datetime
    end: datetime
    kind: str
    energy_kwh: float | None

    @property
    def solar_share(self) -> float:
        """Part of the slot (0 to 1) inside the solar hours."""
        inside = timedelta()
        day = self.start.astimezone(SOLAR_TIMEZONE).date()
        while day <= self.end.astimezone(SOLAR_TIMEZONE).date():
            opens = datetime(day.year, day.month, day.day, SOLAR_START_HOUR, tzinfo=SOLAR_TIMEZONE)
            closes = opens.replace(hour=SOLAR_END_HOUR)
            inside += max(timedelta(), min(self.end, closes) - max(self.start, opens))
            day += timedelta(days=1)
        return inside / (self.end - self.start)


@dataclass(frozen=True, slots=True)
class ChargeSession:
    """A charge that happened, or that is happening."""

    start: datetime
    end: datetime
    kind: str | None
    energy_kwh: float | None
    battery_added: float | None
    battery_level: float | None
    problems: tuple[str, ...]


def _number(value: Any) -> float | None:
    """Parse the text numbers of the API."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _energy(value: Any) -> float | None:
    """Parse an energy amount. Planned charges come as negative numbers."""
    number = _number(value)
    return None if number is None else abs(number)


def _time(value: Any) -> datetime | None:
    """Parse a time, which must include its offset."""
    try:
        parsed = datetime.fromisoformat(value)
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else None


def _reading(raw: Any) -> Reading | None:
    value = _number((raw or {}).get("value"))
    return None if value is None else Reading(value, _time(raw.get("timestamp")))


def _clock(value: Any) -> time | None:
    """Parse a time of day."""
    try:
        return time.fromisoformat(value)
    except (TypeError, ValueError):
        return None


def _goal(raw: Any) -> ChargeGoal | None:
    """Return the charge the user asked for, or None if it is not one we can change.

    Octopus Spain has one target and time for the whole week. If the days differ,
    writing would flatten them, so that goal is not offered.
    """
    raw = raw or {}
    rows = raw.get("schedules") or []
    added = _TARGET_IS_ADDED.get(raw.get("targetType"))
    same = {(row.get("time"), row.get("max"), row.get("min")) for row in rows}
    if (raw.get("mode"), raw.get("unit")) != ("CHARGE", "PERCENTAGE") or added is None:
        return None
    if len(same) != 1 or sorted(str(row.get("dayOfWeek")) for row in rows) != sorted(_DAYS):
        return None
    when, target, minimum = same.pop()
    ready_by, target = _clock(when), _number(target)
    if ready_by is None or target is None:
        return None
    return ChargeGoal(target, ready_by, _number(minimum), added)


def _limits(raw: Any) -> GoalLimits | None:
    """Return the accepted targets and times, or None if they are missing or unclear."""
    settings = (raw or {}).get("scheduleSettings") or []
    if len(settings) != 1:
        return None
    first, last = _clock(settings[0].get("timeFrom")), _clock(settings[0].get("timeTo"))
    numbers = [_number(settings[0].get(name)) for name in ("min", "max", "step", "timeStep")]
    if first is None or last is None or None in numbers or min(numbers[2:]) <= 0:
        return None
    lowest, highest, step, minutes = numbers
    start, end = first.hour * 60 + first.minute, last.hour * 60 + last.minute
    times = tuple(time(moment // 60, moment % 60) for moment in range(start, end + 1, int(minutes)))
    return GoalLimits(lowest, highest, step, times)


def _capabilities(raw: Iterable[dict] | None) -> frozenset[str]:
    """Return the controls that Octopus itself offers for a device."""
    return frozenset(
        item.get("__typename")
        for item in raw or []
        if (item.get("capabilitySupport") or {}).get("supportType") == _SUPPORTED_HERE
    )


def _plain(number: float) -> int | str:
    """Write a percentage the way Octopus accepts it: not as a decimal number."""
    return int(number) if number == int(number) else str(number)


def goal_input(device_id: str, goal: ChargeGoal) -> dict:
    """Build the preferences input: all seven days, and no minimum unless there is one."""
    row = {"time": goal.ready_by.strftime("%H:%M"), "max": _plain(goal.target)}
    if goal.minimum is not None:
        row["min"] = _plain(goal.minimum)
    schedules = [{"dayOfWeek": day, **row} for day in _DAYS]
    return {"deviceId": device_id, "mode": "CHARGE", "unit": "PERCENTAGE", "schedules": schedules}


def parse_devices(raw: Iterable[dict] | None) -> list[ChargingDevice]:
    """Return the cars and chargers, leaving out other devices and retired ones."""
    devices = []
    for item in raw or []:
        status = item.get("status") or {}
        state = status.get("currentState")
        if item.get("__typename") not in _CHARGING_TYPES or state == _RETIRED:
            continue
        make, model = item.get("make"), item.get("model")
        devices.append(
            ChargingDevice(
                id=item["id"],
                name=item.get("name") or " ".join(filter(None, (make, model))) or "EV",
                make=make,
                model=model,
                state=state,
                suspended=bool(status.get("isSuspended")),
                battery=_reading(status.get("stateOfCharge")),
                power=_reading(status.get("activePower")),
                goal=_goal(item.get("preferences")),
                limits=_limits(item.get("preferenceSetting")),
                capabilities=_capabilities(item.get("capabilities")),
                battery_kwh=_number(item.get("vehicleBatterySize")) or None,
                charger_kw=_number(item.get("chargePointPowerOutput")) or None,
            )
        )
    return devices


def parse_slots(raw: Iterable[dict] | None) -> tuple[ChargeSlot, ...]:
    """Return the planned charges in time order."""
    slots = []
    for item in raw or []:
        start, end = _time(item.get("start")), _time(item.get("end"))
        if start and end and end > start:
            slots.append(ChargeSlot(start, end, item.get("type") or SMART, _energy(item.get("energyAddedKwh"))))
    return tuple(sorted(slots, key=lambda slot: slot.start))


def parse_sessions(raw_devices: Iterable[dict] | None) -> list[ChargeSession]:
    """Return the charging sessions of a devices answer."""
    sessions = []
    for device in raw_devices or []:
        for edge in (device.get("chargingSessions") or {}).get("edges") or []:
            node = (edge or {}).get("node") or {}
            start, end = _time(node.get("start")), _time(node.get("end"))
            if not start or not end:
                continue
            problems = (item.get("cause") or item.get("truncationCause") for item in node.get("problems") or [])
            sessions.append(
                ChargeSession(
                    start=start,
                    end=end,
                    kind=node.get("type"),
                    energy_kwh=_energy((node.get("energyAdded") or {}).get("value")),
                    battery_added=_number(node.get("stateOfChargeChange")),
                    battery_level=_number(node.get("stateOfChargeFinal")),
                    problems=tuple(item for item in problems if item and item != _REPLANNED),
                )
            )
    return sessions


def _add(first: float | None, second: float | None) -> float | None:
    """Add two amounts, either of which may be missing."""
    return first if second is None else second if first is None else first + second


def last_finished(
    sessions: Iterable[ChargeSession], slots: Iterable[ChargeSlot] | None, now: datetime
) -> ChargeSession | None:
    """Return the newest finished charge, putting together the pieces Octopus splits it into.

    A piece that the running slot continues is not a finished charge. Neither is a
    session with a future end: its end and energy are only planned.
    """
    charges: list[ChargeSession] = []
    for item in sorted(sessions, key=lambda item: item.start):
        last = charges[-1] if charges else None
        if last and last.kind == item.kind and item.start - last.end <= _SAME_CHARGE_GAP:
            charges[-1] = replace(
                last,
                end=item.end,
                energy_kwh=_add(last.energy_kwh, item.energy_kwh),
                battery_added=_add(last.battery_added, item.battery_added),
                battery_level=item.battery_level if item.battery_level is not None else last.battery_level,
                problems=last.problems + item.problems,
            )
        else:
            charges.append(item)

    running = next((slot for slot in pending(slots, now) if slot.start <= now), None)
    for charge in reversed(charges):
        continues = running and running.kind == charge.kind and running.start - charge.end <= _SAME_CHARGE_GAP
        if charge.end <= now and not continues:
            return charge
    return None


def pending(slots: Iterable[ChargeSlot] | None, now: datetime) -> list[ChargeSlot]:
    """Return the slots that have not finished, the running one included."""
    return [slot for slot in slots or () if slot.end > now]


def current_or_next(slots: Iterable[ChargeSlot] | None, now: datetime) -> ChargeSlot | None:
    """Return the running charge or else the next one, joining slots that follow each other."""
    charge = None
    for slot in pending(slots, now):
        if charge is None:
            charge = slot
        elif slot.kind == charge.kind and slot.start - charge.end <= _SAME_CHARGE_GAP:
            charge = replace(charge, end=max(charge.end, slot.end))
        else:
            break
    return charge


def charger_status(
    device: ChargingDevice, slots: Iterable[ChargeSlot] | None, now: datetime
) -> str | None:
    """Return what the car is doing, or None for a state this version does not know."""
    if device.suspended:
        return STATUS_PAUSED
    status = STATUS_BY_STATE.get(device.state)
    if status == STATUS_SCHEDULED and any(
        slot.kind == SMART and slot.start <= now for slot in pending(slots, now)
    ):
        return STATUS_SMART_CHARGING
    return status


@dataclass(frozen=True, slots=True)
class SolarCharge:
    """What a car can charge in the current or next solar hours.

    ``end`` is when it reaches the target, even after the solar hours. It is None if the
    car is already there or the power is unknown. ``amps`` is the lowest current that
    reaches the target in time, 0 if there is nothing to charge.
    """

    start: datetime
    end: datetime | None
    level: float | None
    amps: int
    enough: bool


def _solar_hours(now: datetime) -> tuple[datetime, datetime]:
    """Return what is left of today's solar hours, or else tomorrow's."""
    day = now.astimezone(SOLAR_TIMEZONE).replace(hour=0, minute=0, second=0, microsecond=0)
    opens, closes = day.replace(hour=SOLAR_START_HOUR), day.replace(hour=SOLAR_END_HOUR)
    if now >= closes:
        opens, closes = opens + timedelta(days=1), closes + timedelta(days=1)
    return max(opens, now).astimezone(timezone.utc), closes.astimezone(timezone.utc)


def solar_charge(
    *,
    level: float,
    target: float,
    battery_kwh: float,
    power_kw: float | None,
    kw_per_amp: float,
    max_amps: int,
    now: datetime,
) -> SolarCharge:
    """Work out a charge that runs without breaks from the start of the solar hours."""
    start, closes = _solar_hours(now)
    if level >= target:
        return SolarCharge(start, None, level, 0, True)
    hours = (closes - start) / timedelta(hours=1)
    needed = (target - level) / 100 * battery_kwh / CHARGING_EFFICIENCY
    # The small margin keeps a rounding error from asking for one amp more.
    exact = needed / hours / kw_per_amp - 1e-9
    amps = min(max(ceil(exact), LOWEST_AMPS), max_amps)
    enough = exact <= max_amps
    if not power_kw:
        return SolarCharge(start, None, None if power_kw is None else level, amps, enough)
    end = start + timedelta(hours=needed / power_kw)
    reached = level + power_kw * hours * CHARGING_EFFICIENCY / battery_kwh * 100
    return SolarCharge(start, end, round(min(target, reached), 1), amps, enough)
