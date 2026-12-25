"""Tests for smart charging inside Home Assistant: coordinator, entities and setup."""

from dataclasses import replace
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path

from homeassistant.const import STATE_UNAVAILABLE, STATE_UNKNOWN
from homeassistant.helpers import device_registry as dr, entity_registry as er
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry, async_fire_time_changed

from custom_components.octopus_spain_fork import async_remove_config_entry_device
from custom_components.octopus_spain_fork.const import CONF_ACCOUNTS, CONF_APIKEY, DOMAIN
from custom_components.octopus_spain_fork.lib import charging
from custom_components.octopus_spain_fork.lib.octopus_spain_fork import (
    OctopusApiError,
    OctopusLoginError,
    OctopusSpain,
    _empty_account_payload,
)

ACCOUNT = "A-1234ABCD"
FIXTURE = json.loads((Path(__file__).parent / "fixtures" / "intelligent" / "car_boosting.json").read_text(encoding="utf-8"))
BOOSTING = charging.parse_devices(FIXTURE["devices"]["data"]["devices"])[0]
SMART = replace(BOOSTING, state="SMART_CONTROL_IN_PROGRESS")
SESSIONS = charging.parse_sessions(FIXTURE["sessions"]["data"]["devices"])
# 13:00 in Madrid, before the first slot of the plan below.
NOW = datetime(2026, 1, 16, 12, 0, tzinfo=timezone.utc)
PLAN = charging.parse_slots(
    [
        {"start": "2026-01-16T14:00:00+00:00", "end": "2026-01-16T18:00:00+00:00", "type": "SMART", "energyAddedKwh": "-8.0"},
        {"start": "2026-01-17T03:00:00+00:00", "end": "2026-01-17T04:00:00+00:00", "type": "SMART", "energyAddedKwh": "-2.0"},
    ]
)


class FakeOctopus:
    """The answers of the API, which tests change as they go."""

    def __init__(self) -> None:
        self.devices = [SMART]
        self.plan = PLAN
        self.sessions = SESSIONS
        self.calls = {"devices": 0, "plan": 0, "sessions": 0}

    def _answer(self, name, value):
        self.calls[name] += 1
        if isinstance(value, Exception):
            raise value
        return value


@pytest.fixture(autouse=True)
def _custom_integrations(recorder_mock, enable_custom_integrations):
    """Let Home Assistant load the integration from this repository.

    The recorder has to be requested first: it must exist before Home Assistant starts.
    """


@pytest.fixture
def octopus(monkeypatch, freezer, tmp_path, hass):
    """Replace every network call of the client."""
    freezer.move_to(NOW)
    hass.config.config_dir = str(tmp_path)
    fake = FakeOctopus()

    async def nothing(*_args, **_kwargs):
        return None

    async def empty(*_args, **_kwargs):
        return []

    async def login(self):
        self._token = "token"  # pylint: disable=protected-access
        return True

    async def accounts(_self):
        return [ACCOUNT, "A-9999FFFF"]

    async def account(_self, _account, **_kwargs):
        return _empty_account_payload()

    async def devices(_self, _account):
        return fake._answer("devices", fake.devices)

    async def plan(_self, _device_id):
        return fake._answer("plan", fake.plan)

    async def sessions(_self, _account, _device_id):
        return fake._answer("sessions", fake.sessions)

    for name, function in {
        "login": login,
        "accounts": accounts,
        "account": account,
        "supply_points": nothing,
        "hourly_consumption": empty,
        "daily_consumption": empty,
        "charging_devices": devices,
        "planned_charges": plan,
        "charging_sessions": sessions,
    }.items():
        monkeypatch.setattr(OctopusSpain, name, function)
    return fake


@pytest.fixture
async def entry(hass, octopus):
    """An entry ready to be set up."""
    config_entry = MockConfigEntry(domain=DOMAIN, data={CONF_APIKEY: "key", CONF_ACCOUNTS: [ACCOUNT]})
    config_entry.add_to_hass(hass)
    return config_entry


async def _setup(hass, entry) -> None:
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()


async def _after(hass, freezer, **delta) -> None:
    freezer.tick(timedelta(**delta))
    async_fire_time_changed(hass)
    await hass.async_block_till_done()


def _state(hass, key: str, domain: str = "sensor"):
    unique_id = f"{key}_{BOOSTING.id}_a_1234abcd"
    entity_id = er.async_get(hass).async_get_entity_id(domain, DOMAIN, unique_id)
    return hass.states.get(entity_id) if entity_id else None


async def test_sensors_of_a_planned_smart_charge(hass, entry):
    await _setup(hass, entry)

    assert _state(hass, "ev_status").state == "scheduled"
    assert _state(hass, "ev_status").attributes["octopus_state"] == "SMART_CONTROL_IN_PROGRESS"
    assert _state(hass, "ev_smart_charging", "binary_sensor").state == "off"
    assert _state(hass, "ev_charge_start").state == "2026-01-16T14:00:00+00:00"
    assert _state(hass, "ev_charge_end").state == "2026-01-16T18:00:00+00:00"
    assert _state(hass, "ev_charge_end").attributes["type"] == "smart"
    assert _state(hass, "ev_battery").state == "55.2"
    assert _state(hass, "ev_charging_power").state == "7.0"

    planned = _state(hass, "ev_planned_energy")
    assert float(planned.state) == 10.0
    # 15:00 to 17:00 of a slot from 15:00 to 19:00 in Madrid, and nothing at night.
    assert (planned.attributes["solar_hours_kwh"], planned.attributes["other_hours_kwh"]) == (4.0, 6.0)
    assert [slot["kwh"] for slot in planned.attributes["slots"]] == [8.0, 2.0]

    last = _state(hass, "ev_last_charge")
    assert float(last.state) == 14.1
    assert (last.attributes["type"], last.attributes["problems"]) == ("boost", [])


async def test_car_is_one_device_and_ids_end_with_the_account(hass, entry):
    await _setup(hass, entry)
    device = dr.async_get(hass).async_get_device({(DOMAIN, BOOSTING.id)})
    assert (device.name, device.manufacturer, device.model) == ("Example car", "Example", "EV One")
    entities = er.async_entries_for_device(er.async_get(hass), device.id)
    assert len(entities) == 8
    assert all(entity.unique_id.endswith("_a_1234abcd") for entity in entities)


async def test_boost_is_not_a_smart_charge(hass, entry, octopus):
    octopus.devices = [BOOSTING]
    octopus.plan = (charging.ChargeSlot(NOW - timedelta(hours=1), NOW + timedelta(hours=2), "BOOST", 9.0),)
    await _setup(hass, entry)
    assert _state(hass, "ev_status").state == "boosting"
    assert _state(hass, "ev_smart_charging", "binary_sensor").state == "off"
    planned = _state(hass, "ev_planned_energy").attributes
    assert (planned["solar_hours_kwh"], planned["other_hours_kwh"], planned["boost_kwh"]) == (0, 0, 9.0)


async def test_smart_charging_changes_exactly_with_the_slot(hass, entry, octopus, freezer):
    await _setup(hass, entry)

    # One minute before, a refresh is due. At the exact time only the slot timer runs.
    await _after(hass, freezer, hours=1, minutes=59)
    calls = dict(octopus.calls)
    assert _state(hass, "ev_smart_charging", "binary_sensor").state == "off"
    await _after(hass, freezer, minutes=1)
    assert _state(hass, "ev_smart_charging", "binary_sensor").state == "on"
    assert _state(hass, "ev_status").state == "smart_charging"
    assert octopus.calls == calls

    await _after(hass, freezer, hours=3, minutes=59)
    calls = dict(octopus.calls)
    assert _state(hass, "ev_smart_charging", "binary_sensor").state == "on"
    await _after(hass, freezer, minutes=1)
    assert _state(hass, "ev_smart_charging", "binary_sensor").state == "off"
    assert _state(hass, "ev_charge_start").state == "2026-01-17T03:00:00+00:00"
    assert octopus.calls == calls


async def test_slot_changes_between_two_refreshes_are_all_seen(hass, entry, octopus, freezer):
    minute = timedelta(minutes=1)
    octopus.plan = (charging.ChargeSlot(NOW + minute, NOW + 2 * minute, "SMART", 0.1),)
    await _setup(hass, entry)
    calls = dict(octopus.calls)
    seen = []
    for _ in range(2):
        await _after(hass, freezer, minutes=1)
        seen.append(_state(hass, "ev_smart_charging", "binary_sensor").state)
    assert seen == ["on", "off"]
    assert octopus.calls == calls


async def test_account_without_a_car_gets_nothing_and_is_rarely_asked(hass, entry, octopus, freezer):
    octopus.devices = []
    await _setup(hass, entry)
    assert not [item for item in er.async_get(hass).entities.values() if item.unique_id.startswith("ev_")]
    assert octopus.calls == {"devices": 1, "plan": 0, "sessions": 0}
    await _after(hass, freezer, minutes=30)
    assert octopus.calls["devices"] == 1


async def test_a_car_added_later_appears_without_a_reload(hass, entry, octopus, freezer):
    octopus.devices = []
    await _setup(hass, entry)
    octopus.devices = [replace(SMART, battery=None)]
    await _after(hass, freezer, hours=2, minutes=1)
    # By now the first slot has started.
    assert _state(hass, "ev_status").state == "smart_charging"
    assert _state(hass, "ev_battery") is None

    # The battery level can start arriving later still.
    octopus.devices = [SMART]
    await _after(hass, freezer, minutes=4)
    assert _state(hass, "ev_battery").state == "55.2"


async def test_failed_plan_keeps_the_last_one_for_a_while(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    octopus.plan = OctopusApiError("limit", {"KT-CT-1199"})
    await _after(hass, freezer, minutes=4)
    assert float(_state(hass, "ev_planned_energy").state) == 10.0

    for _ in range(9):
        await _after(hass, freezer, minutes=4)
    assert _state(hass, "ev_planned_energy").state == STATE_UNKNOWN
    assert _state(hass, "ev_smart_charging", "binary_sensor").state == STATE_UNKNOWN
    # The car itself still answers.
    assert _state(hass, "ev_battery").state == "55.2"


async def test_outage_makes_the_car_unavailable_and_it_comes_back(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    octopus.devices = OctopusApiError("down")
    await _after(hass, freezer, minutes=4)
    assert _state(hass, "ev_status").state == STATE_UNAVAILABLE
    octopus.devices = [SMART]
    await _after(hass, freezer, minutes=4)
    assert _state(hass, "ev_status").state == "scheduled"


async def test_smart_charging_failure_does_not_stop_the_rest(hass, entry, octopus):
    octopus.devices = OctopusApiError("down")
    await _setup(hass, entry)
    assert hass.states.get(f"sensor.octopus_credit_{'a_1234abcd'}") is not None


async def test_refused_login_is_not_repeated_every_few_minutes(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    octopus.devices = OctopusLoginError("refused")
    await _after(hass, freezer, minutes=4)
    calls = octopus.calls["devices"]
    await _after(hass, freezer, minutes=20)
    assert octopus.calls["devices"] == calls
    await _after(hass, freezer, minutes=11)
    assert octopus.calls["devices"] == calls + 1


async def test_sessions_are_read_often_only_after_a_charge_ends(hass, entry, octopus, freezer):
    async def reads(refreshes: int) -> int:
        before = octopus.calls["sessions"]
        for _ in range(refreshes):
            await _after(hass, freezer, minutes=4)
        return octopus.calls["sessions"] - before

    await _setup(hass, entry)
    await reads(6)
    # Nothing changes: two reads in 64 minutes.
    assert await reads(16) == 2
    # The charge ends, and Octopus publishes the session a few minutes later.
    octopus.devices = [replace(SMART, state="SMART_CONTROL_CAPABLE")]
    assert await reads(4) == 4
    await reads(3)
    assert await reads(16) == 2


async def test_unplugged_car_draws_no_power(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    octopus.devices = [replace(SMART, state="SMART_CONTROL_NOT_AVAILABLE")]
    octopus.plan = ()
    await _after(hass, freezer, minutes=4)
    assert _state(hass, "ev_status").state == "unplugged"
    # The last reading was 7 kW and stays in the answers.
    assert float(_state(hass, "ev_charging_power").state) == 0
    assert float(_state(hass, "ev_planned_energy").state) == 0
    assert _state(hass, "ev_charge_start").state == STATE_UNKNOWN


async def test_deselecting_an_account_removes_every_kind_of_entity(hass, entry):
    registry = er.async_get(hass)
    old = [
        registry.async_get_or_create(domain, DOMAIN, f"ev_x_{domain}_a_9999ffff", config_entry=entry).entity_id
        for domain in ("sensor", "binary_sensor")
    ]
    await _setup(hass, entry)
    assert [registry.async_get(entity_id) for entity_id in old] == [None, None]
    assert _state(hass, "ev_smart_charging", "binary_sensor") is not None


async def test_only_a_car_that_is_gone_can_be_deleted(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    device = dr.async_get(hass).async_get_device({(DOMAIN, BOOSTING.id)})
    assert not await async_remove_config_entry_device(hass, entry, device)
    octopus.devices = []
    await _after(hass, freezer, minutes=4)
    assert _state(hass, "ev_status").state == STATE_UNAVAILABLE
    assert await async_remove_config_entry_device(hass, entry, device)


async def test_unknown_state_is_reported_once(hass, entry, octopus, freezer, caplog):
    octopus.devices = [replace(SMART, state="BRAND_NEW_STATE")]
    await _setup(hass, entry)
    await _after(hass, freezer, minutes=4)
    assert _state(hass, "ev_status").state == STATE_UNKNOWN
    assert caplog.text.count("Unknown car state BRAND_NEW_STATE") == 1


async def test_unload_stops_the_slot_timer(hass, entry):
    await _setup(hass, entry)
    coordinator = entry.runtime_data.intelligent
    assert await hass.config_entries.async_unload(entry.entry_id)
    assert coordinator._cancel_slot_timer is None  # pylint: disable=protected-access
