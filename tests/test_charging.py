"""Tests for the smart-charging models and rules (lib/charging.py)."""

from dataclasses import replace
from datetime import datetime, time, timedelta, timezone
import json
from pathlib import Path
import re

import pytest

from custom_components.octopus_spain_fork.coordinator import _REFUSALS
from custom_components.octopus_spain_fork.estimate import (
    ESTIMATE_BINARY_SENSORS,
    ESTIMATE_SENSORS,
)
from custom_components.octopus_spain_fork.intelligent import BINARY_SENSORS, SENSORS
from custom_components.octopus_spain_fork.lib import charging
from custom_components.octopus_spain_fork.lib.charging import ChargeSlot
from custom_components.octopus_spain_fork.number import NUMBERS
from custom_components.octopus_spain_fork.select import SELECTS
from custom_components.octopus_spain_fork.switch import SWITCHES

FIXTURES = Path(__file__).parent / "fixtures" / "intelligent"
CAR = json.loads((FIXTURES / "car_boosting.json").read_text(encoding="utf-8"))
DURING_BOOST = datetime(2026, 1, 15, 12, 45, tzinfo=timezone.utc)


def _car():
    return charging.parse_devices(CAR["devices"]["data"]["devices"])[0]


def _slot(start: str, end: str, kind: str = "SMART", energy: float | None = 5.0) -> ChargeSlot:
    return ChargeSlot(datetime.fromisoformat(start), datetime.fromisoformat(end), kind, energy)


def test_parse_devices_reads_the_car():
    car = _car()
    assert (car.name, car.make, car.model) == ("Example car", "Example", "EV One")
    assert (car.state, car.suspended) == ("BOOSTING", False)
    assert car.battery.value == 55.2
    assert car.battery.at == datetime(2026, 1, 15, 12, 40, 10, tzinfo=timezone.utc)
    assert car.power.value == 7.0


def test_parse_devices_leaves_out_inverters_and_retired_cars():
    raw = CAR["devices"]["data"]["devices"][0]
    retired = {**raw, "status": {**raw["status"], "currentState": "RETIRED"}}
    assert charging.parse_devices([{**raw, "__typename": "SmartFlexInverter"}, retired]) == []
    assert charging.parse_devices(None) == []


def test_parse_devices_survives_missing_readings_and_name():
    raw = CAR["devices"]["data"]["devices"][0]
    status = {"currentState": "SMART_CONTROL_NOT_AVAILABLE", "stateOfCharge": None, "activePower": None}
    car = charging.parse_devices([{**raw, "name": None, "status": status}])[0]
    assert (car.name, car.battery, car.power, car.suspended) == ("Example EV One", None, None, False)


def _with(**changes):
    """Return the car after changing parts of the raw answer."""
    return charging.parse_devices([{**CAR["devices"]["data"]["devices"][0], **changes}])[0]


def _preferences(**changes):
    return {**CAR["devices"]["data"]["devices"][0]["preferences"], **changes}


def test_parse_devices_reads_the_goal_and_what_octopus_accepts():
    car = _car()
    assert car.goal == charging.ChargeGoal(80.0, time(7, 0), None, added=False)
    assert (car.limits.lowest, car.limits.highest, car.limits.step) == (10.0, 100.0, 1.0)
    assert (car.limits.times[0], car.limits.times[1], car.limits.times[-1]) == (time(4), time(4, 30), time(11))
    assert {charging.CAN_SET_GOAL, charging.CAN_PAUSE, charging.CAN_START_BOOST, charging.CAN_STOP_BOOST} < car.capabilities


def test_goal_of_a_charger_is_a_percentage_to_add():
    assert _with(preferences=_preferences(targetType="RELATIVE_STATE_OF_CHARGE")).goal.added is True


def test_a_goal_that_writing_would_damage_is_not_offered():
    rows = _preferences()["schedules"]
    different_day = [{**rows[0], "max": 50.0}, *rows[1:]]
    for changes in (
        {"schedules": different_day},
        {"schedules": rows[:6]},
        {"schedules": [*rows[:6], rows[0]]},
        {"schedules": None},
        {"mode": "HEAT"},
        {"targetType": "ABSOLUTE_TEMPERATURE"},
    ):
        assert _with(preferences=_preferences(**changes)).goal is None, changes
    assert _with(preferences=None).goal is None


def test_limits_are_never_guessed():
    setting = CAR["devices"]["data"]["devices"][0]["preferenceSetting"]["scheduleSettings"][0]
    assert _with(preferenceSetting=None).limits is None
    assert _with(preferenceSetting={"scheduleSettings": [setting, setting]}).limits is None
    for name in ("timeFrom", "timeTo", "timeStep", "min", "max", "step"):
        assert _with(preferenceSetting={"scheduleSettings": [{**setting, name: None}]}).limits is None, name


def test_controls_of_other_apps_are_not_offered():
    third_party = [{"__typename": charging.CAN_PAUSE, "capabilitySupport": {"supportType": "THIRD_PARTY_SERVICE"}}]
    assert _with(capabilities=third_party).capabilities == frozenset()
    assert _with(capabilities=None).capabilities == frozenset()


def test_goal_input_sends_the_same_seven_days():
    goal = charging.ChargeGoal(85.0, time(9, 30), None, added=False)
    change = charging.goal_input("car", goal)
    assert (change["deviceId"], change["mode"], change["unit"]) == ("car", "CHARGE", "PERCENTAGE")
    assert [row.pop("dayOfWeek")[:3] for row in change["schedules"]] == ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    # Octopus refuses an empty minimum, so it is left out. Whole numbers go without decimals.
    assert all(row == {"time": "09:30", "max": 85} and isinstance(row["max"], int) for row in change["schedules"])
    kept = charging.goal_input("car", replace(goal, minimum=20.0, target=82.5))["schedules"][0]
    assert (kept["min"], kept["max"]) == (20, "82.5")


def test_parse_slots_orders_them_and_drops_unreadable_ones():
    slots = charging.parse_slots(
        [
            {"start": "2026-01-16T03:00:00+00:00", "end": "2026-01-16T04:00:00+00:00", "type": "SMART", "energyAddedKwh": None},
            {"start": "2026-01-15T13:29:00+00:00", "end": "2026-01-15T17:00:00+00:00", "type": "SMART", "energyAddedKwh": "-9.14"},
            {"start": None, "end": "2026-01-15T17:00:00+00:00", "type": "SMART"},
            {"start": "2026-01-15T17:00:00", "end": "2026-01-15T18:00:00", "type": "SMART"},
        ]
    )
    assert [slot.energy_kwh for slot in slots] == [9.14, None]
    assert slots[0].start < slots[1].start


@pytest.mark.parametrize(
    ("start", "end", "share"),
    [
        ("2026-01-15T14:00:00+01:00", "2026-01-15T18:00:00+01:00", 0.75),
        ("2026-01-15T12:00:00+01:00", "2026-01-15T17:00:00+01:00", 1.0),
        ("2026-01-15T23:00:00+01:00", "2026-01-16T09:00:00+01:00", 0.0),
        # Starts before one solar window and ends inside the next day's.
        ("2026-01-15T11:00:00+01:00", "2026-01-16T13:00:00+01:00", 6 / 26),
        # Summer time: 12:00 in Madrid is 10:00 UTC.
        ("2026-07-15T10:00:00+00:00", "2026-07-15T11:00:00+00:00", 1.0),
        # The night the clocks go forward, 00:00 to 14:00 lasts 13 hours.
        ("2026-03-29T00:00:00+01:00", "2026-03-29T14:00:00+02:00", 2 / 13),
        # Canary Islands: 11:00 there is already 12:00 on the mainland.
        ("2026-01-15T11:00:00+00:00", "2026-01-15T12:00:00+00:00", 1.0),
    ],
)
def test_solar_share_follows_mainland_time(start, end, share):
    assert _slot(start, end).solar_share == pytest.approx(share)


def test_last_finished_ignores_the_running_charge():
    sessions = charging.parse_sessions(CAR["sessions"]["data"]["devices"])
    assert [item.kind for item in sessions] == ["SMART", "BOOST"]
    boost = charging.parse_slots(CAR["planned"]["data"]["flexPlannedDispatches"])
    last = charging.last_finished(sessions, boost, DURING_BOOST)
    assert (last.kind, last.energy_kwh, last.battery_added, last.battery_level) == ("SMART", 10.91, 20.5, 48.0)
    # The boost ends in the future, so it is not finished even if the plan is unknown.
    assert charging.last_finished(sessions, None, DURING_BOOST).kind == "SMART"
    after = datetime(2026, 1, 15, 15, 0, tzinfo=timezone.utc)
    assert charging.last_finished(sessions, (), after).kind == "BOOST"
    assert charging.last_finished(sessions, None, after).kind == "BOOST"
    assert charging.last_finished([], (), after) is None


def test_last_finished_puts_the_pieces_of_a_replanned_charge_together():
    def piece(start, end, energy, added, level, problems=(), kind="SMART"):
        times = (datetime.fromisoformat(f"2026-01-15T{time}:00+00:00") for time in (start, end))
        return charging.ChargeSession(*times, kind, energy, added, level, problems)

    night = piece("01:00", "02:00", 3.0, 5.0, 60.0)
    first = piece("13:29", "13:54", 1.5, 2.5, 62.5)
    second = piece("13:55", "15:10", 4.5, None, None, ("DISCONNECTED",))
    boost = piece("15:12", "15:20", 0.5, None, None, kind="BOOST")
    running = (_slot("2026-01-15T13:55:00+00:00", "2026-01-15T16:00:00+00:00"),)
    planned = (_slot("2026-01-15T17:00:00+00:00", "2026-01-15T18:00:00+00:00"),)
    now = datetime(2026, 1, 15, 14, 0, tzinfo=timezone.utc)

    # While the charge goes on, its first piece is not "the last charge".
    assert charging.last_finished([first, night], running, now) == night
    assert charging.last_finished([first, night], planned, now) == first
    later = datetime(2026, 1, 15, 15, 11, tzinfo=timezone.utc)
    whole = charging.last_finished([night, second, first], (), later)
    assert (whole.start, whole.end) == (first.start, second.end)
    assert (whole.energy_kwh, whole.battery_added, whole.battery_level) == (6.0, 2.5, 62.5)
    assert whole.problems == ("DISCONNECTED",)
    # A boost right after a smart charge is another charge.
    end = datetime(2026, 1, 15, 15, 30, tzinfo=timezone.utc)
    assert charging.last_finished([night, second, first, boost], (), end) == boost


def test_parse_sessions_keeps_the_reasons_of_a_problem():
    node = CAR["sessions"]["data"]["devices"][0]["chargingSessions"]["edges"][0]["node"]
    replanned = {"truncationCause": "CHARGING_OPTIMISATION_CREATED"}
    problems = [{"cause": "SOC_LIMIT_REACHED"}, {"truncationCause": "DISCONNECTED"}, replanned, {}]
    raw = [{"chargingSessions": {"edges": [{"node": {**node, "problems": problems}}, {"node": None}]}}, {}]
    assert charging.parse_sessions(raw)[0].problems == ("SOC_LIMIT_REACHED", "DISCONNECTED")


def test_current_or_next_joins_slots_that_follow_each_other():
    slots = (
        _slot("2026-01-15T22:00:00+00:00", "2026-01-15T22:30:00+00:00"),
        _slot("2026-01-15T22:30:00+00:00", "2026-01-15T23:00:00+00:00"),
        _slot("2026-01-16T03:00:00+00:00", "2026-01-16T04:00:00+00:00"),
    )
    charge = charging.current_or_next(slots, slots[0].start)
    assert (charge.start, charge.end) == (slots[0].start, slots[1].end)
    # A finished slot no longer counts from the moment it ends.
    assert charging.current_or_next(slots, slots[1].end) == slots[2]
    assert charging.current_or_next(slots, slots[2].end) is None
    assert charging.current_or_next(None, slots[0].start) is None


def test_current_or_next_does_not_join_a_boost_with_a_smart_charge():
    boost = _slot("2026-01-15T22:00:00+00:00", "2026-01-15T22:30:00+00:00", "BOOST")
    smart = _slot("2026-01-15T22:30:00+00:00", "2026-01-15T23:00:00+00:00")
    assert charging.current_or_next((boost, smart), boost.start) == boost


def test_status_tells_planned_from_running():
    car = replace(_car(), state="SMART_CONTROL_IN_PROGRESS")
    slot = _slot("2026-01-15T22:00:00+00:00", "2026-01-15T23:00:00+00:00")
    second = timedelta(seconds=1)
    assert charging.charger_status(car, (slot,), slot.start - second) == "scheduled"
    assert charging.charger_status(car, (slot,), slot.start) == "smart_charging"
    assert charging.charger_status(car, (slot,), slot.end) == "scheduled"
    assert charging.charger_status(car, None, slot.start) == "scheduled"
    # Right after a change the state can lag behind the plan.
    assert charging.charger_status(car, (replace(slot, kind="BOOST"),), slot.start) == "scheduled"


def test_status_of_other_states():
    car = _car()
    boost = charging.parse_slots(CAR["planned"]["data"]["flexPlannedDispatches"])
    assert charging.charger_status(car, boost, DURING_BOOST) == "boosting"
    assert charging.charger_status(replace(car, suspended=True), boost, DURING_BOOST) == "paused"
    assert charging.charger_status(replace(car, state="SMART_CONTROL_NOT_AVAILABLE"), (), DURING_BOOST) == "unplugged"
    assert charging.charger_status(replace(car, state="BRAND_NEW_STATE"), (), DURING_BOOST) is None
    assert set(charging.STATUS_BY_STATE.values()) < set(charging.STATUSES)


@pytest.mark.parametrize("name", ["strings.json", "translations/en.json", "translations/es.json"])
def test_every_entity_and_status_has_a_name(name):
    path = Path(__file__).parents[1] / "custom_components" / "octopus_spain_fork" / name
    names = json.loads(path.read_text(encoding="utf-8"))["entity"]
    entities = {
        "binary_sensor": BINARY_SENSORS + ESTIMATE_BINARY_SENSORS,
        "number": NUMBERS,
        "select": SELECTS,
        "sensor": SENSORS + ESTIMATE_SENSORS,
        "switch": SWITCHES,
    }
    assert {kind: set(texts) for kind, texts in names.items()} == {
        kind: {item.key for item in items} for kind, items in entities.items()
    }
    assert set(names["sensor"]["ev_status"]["state"]) == set(charging.STATUSES)


@pytest.mark.parametrize("name", ["strings.json", "translations/en.json", "translations/es.json"])
def test_every_error_and_action_has_a_text(name):
    folder = Path(__file__).parents[1] / "custom_components" / "octopus_spain_fork"
    texts = json.loads((folder / name).read_text(encoding="utf-8"))
    code = "".join((folder / module).read_text(encoding="utf-8") for module in ("coordinator.py", "actions.py"))
    used = set(re.findall(r'(?:translation_key|key) ?= ?"(\w+)"', code)) | set(_REFUSALS.values()) | {"refused"}
    assert set(texts["exceptions"]) == used
    services = set(re.findall(r"^(\w+):", (folder / "services.yaml").read_text(encoding="utf-8"), re.MULTILINE))
    assert set(texts["services"]) == services


def _charge(clock: str, **changes):
    """Charge a 60 kWh car from 59% to 80% on 220 V, asking at a Madrid time."""
    now = datetime.fromisoformat(f"2026-01-15T{clock}+01:00")
    values = {"level": 59, "target": 80, "battery_kwh": 60, "power_kw": 1.98, "kw_per_amp": 0.22, "max_amps": 16}
    return charging.solar_charge(**{**values, **changes}, now=now)


def test_solar_charge_with_too_few_amps():
    charge = _charge("09:00")
    # It needs 14 kWh and 9 A give 9.9 in five hours, of which 90% reaches the battery.
    assert charge.start == datetime(2026, 1, 15, 11, tzinfo=timezone.utc)
    assert charge.end - charge.start == timedelta(hours=14 / 1.98)
    assert (charge.level, charge.amps, charge.enough) == (73.8, 13, True)


def test_the_recommended_amps_are_the_lowest_that_arrive_in_time():
    closes = datetime(2026, 1, 15, 16, tzinfo=timezone.utc)
    assert _charge("09:00", power_kw=13 * 0.22).end <= closes < _charge("09:00", power_kw=12 * 0.22).end
    assert _charge("09:00", power_kw=13 * 0.22).level == 80


@pytest.mark.parametrize(
    ("clock", "changes", "amps", "enough"),
    [
        ("09:00", {"level": 78}, 5, True),
        ("14:30", {}, 16, False),
        ("09:00", {"max_amps": 10}, 10, False),
        ("09:00", {"level": 80}, 0, True),
        ("09:00", {"level": 90}, 0, True),
        ("17:00", {}, 13, True),
    ],
)
def test_recommended_amps(clock, changes, amps, enough):
    charge = _charge(clock, **changes)
    assert (charge.amps, charge.enough) == (amps, enough)


def test_solar_charge_counts_from_now_and_then_from_tomorrow():
    assert _charge("14:30").start == datetime(2026, 1, 15, 13, 30, tzinfo=timezone.utc)
    assert _charge("17:00").start == datetime(2026, 1, 16, 11, tzinfo=timezone.utc)


def test_solar_charge_without_power():
    unknown, off = _charge("09:00", power_kw=None), _charge("09:00", power_kw=0)
    assert (unknown.end, unknown.level, unknown.amps) == (None, None, 13)
    assert (off.end, off.level) == (None, 59)


def test_parse_devices_reads_what_octopus_plans_with():
    assert (_car().battery_kwh, _car().charger_kw) == (50, 7.4)
    assert (_with(vehicleBatterySize=None).battery_kwh, _with(chargePointPowerOutput="0").charger_kw) == (None, None)
