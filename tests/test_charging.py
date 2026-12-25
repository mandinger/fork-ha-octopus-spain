"""Tests for the smart-charging models and rules (lib/charging.py)."""

from dataclasses import replace
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path

import pytest

from custom_components.octopus_spain_fork.intelligent import BINARY_SENSORS, SENSORS
from custom_components.octopus_spain_fork.lib import charging
from custom_components.octopus_spain_fork.lib.charging import ChargeSlot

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
    last = charging.last_finished(sessions, DURING_BOOST)
    assert (last.kind, last.energy_kwh, last.battery_added, last.battery_level) == ("SMART", 10.91, 20.5, 48.0)
    after = datetime(2026, 1, 15, 15, 0, tzinfo=timezone.utc)
    assert charging.last_finished(sessions, after).kind == "BOOST"
    assert charging.last_finished([], after) is None


def test_parse_sessions_keeps_the_reasons_of_a_problem():
    node = CAR["sessions"]["data"]["devices"][0]["chargingSessions"]["edges"][0]["node"]
    problems = [{"cause": "SOC_LIMIT_REACHED"}, {"truncationCause": "DISCONNECTED"}, {}]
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
    assert set(names["sensor"]) == {item.key for item in SENSORS}
    assert set(names["binary_sensor"]) == {item.key for item in BINARY_SENSORS}
    assert set(names["sensor"]["ev_status"]["state"]) == set(charging.STATUSES)
