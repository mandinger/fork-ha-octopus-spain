"""Tests for smart charging inside Home Assistant: coordinator, entities and setup."""

import asyncio
from dataclasses import replace
from datetime import datetime, time, timedelta, timezone
import json
from pathlib import Path

from homeassistant.const import STATE_UNAVAILABLE, STATE_UNKNOWN, EntityCategory
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers import device_registry as dr, entity_registry as er
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry, async_fire_time_changed

from custom_components.octopus_spain_fork import async_remove_config_entry_device
from custom_components.octopus_spain_fork.const import CONF_ACCOUNTS, CONF_APIKEY, DOMAIN
from custom_components.octopus_spain_fork.lib import charging
from custom_components.octopus_spain_fork.lib.billing import parse_details
from custom_components.octopus_spain_fork.lib.octopus_spain_fork import (
    OctopusApiError,
    OctopusLoginError,
    OctopusRefusedError,
    OctopusSpain,
    OctopusUnconfirmedError,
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
        self.changes = []
        self.refusal: Exception | None = None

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

    async def details(_self, _account):
        return parse_details({})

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

    def change(name):
        async def send(_self, _device_id, *args, **kwargs):
            await asyncio.sleep(0)
            fake.changes.append((name, *args, *(item for item in kwargs.items() if item[1] is not None)))
            if fake.refusal:
                raise fake.refusal

        return send

    for name in ("set_charge_goal", "set_smart_control", "start_boost", "stop_boost"):
        monkeypatch.setattr(OctopusSpain, name, change(name))
    for name, function in {
        "login": login,
        "accounts": accounts,
        "account": account,
        "supply_points": nothing,
        "billing_details": details,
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


def _device(hass):
    """Return the Home Assistant device of the car."""
    entry = hass.config_entries.async_entries(DOMAIN)[0]
    devices = dr.async_entries_for_config_entry(dr.async_get(hass), entry.entry_id)
    return next(device for device in devices if (DOMAIN, BOOSTING.id) in device.identifiers)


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
    device = _device(hass)
    assert (device.name, device.manufacturer, device.model) == ("Example car", "Example", "EV One")
    entities = er.async_entries_for_device(er.async_get(hass), device.id)
    assert len(entities) == 12
    assert all(entity.unique_id.endswith("_a_1234abcd") for entity in entities)


async def test_account_entities_are_grouped_until_the_account_is_deselected(hass, entry):
    registry, devices = er.async_get(hass), dr.async_get(hass)

    def account_device(account):
        found = dr.async_entries_for_config_entry(devices, entry.entry_id)
        return next((device for device in found if (DOMAIN, account) in device.identifiers), None)

    await _setup(hass, entry)
    device = account_device(ACCOUNT)
    ours = [item for item in er.async_entries_for_config_entry(registry, entry.entry_id) if BOOSTING.id not in item.unique_id]
    assert ours and all(item.device_id == device.id for item in ours)
    # Ids keep the form they had before there was a device.
    assert "sensor.factura_a_1234abcd_emitida" in {item.entity_id for item in ours}
    assert all(ACCOUNT not in item.original_name for item in ours)
    assert not await async_remove_config_entry_device(hass, entry, device)

    hass.config_entries.async_update_entry(entry, data={**entry.data, CONF_ACCOUNTS: ["A-9999FFFF"]})
    await hass.config_entries.async_reload(entry.entry_id)
    await hass.async_block_till_done()
    assert account_device(ACCOUNT) is None and account_device("A-9999FFFF")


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
    device = _device(hass)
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


# --- Controls ---------------------------------------------------------------

GOAL = SMART.goal


def _entity(hass, key: str, domain: str) -> str:
    return _state(hass, key, domain).entity_id


async def _set(hass, domain: str, service: str, key: str, **data) -> None:
    await hass.services.async_call(domain, service, {"entity_id": _entity(hass, key, domain), **data}, blocking=True)
    await hass.async_block_till_done()


async def _act(hass, service: str, **data) -> None:
    device = _device(hass)
    await hass.services.async_call(DOMAIN, service, {"device_id": device.id, **data}, blocking=True)
    await hass.async_block_till_done()


async def test_controls_show_the_current_settings(hass, entry):
    await _setup(hass, entry)
    target = _state(hass, "ev_charge_target", "number")
    assert (float(target.state), target.attributes["min"], target.attributes["max"], target.attributes["step"]) == (80, 10, 100, 1)
    ready_by = _state(hass, "ev_ready_by", "select")
    assert ready_by.state == "07:00"
    assert (ready_by.attributes["options"][0], ready_by.attributes["options"][-1], len(ready_by.attributes["options"])) == ("04:00", "11:00", 15)
    assert _state(hass, "ev_smart_control", "switch").state == "on"
    assert _state(hass, "ev_boost", "switch").state == "off"


async def test_controls_are_left_alone_by_commands_for_a_whole_room(hass, entry):
    await _setup(hass, entry)
    registry = er.async_get(hass)
    controls = [item for item in registry.entities.values() if item.domain in ("number", "select", "switch")]
    assert len(controls) == 4
    # Home Assistant skips entities with a category when a room or device is the target.
    assert {item.entity_category for item in controls} == {EntityCategory.CONFIG}


@pytest.mark.parametrize(
    ("changes", "missing"),
    [
        ({"capabilities": frozenset()}, {"ev_charge_target", "ev_ready_by", "ev_smart_control", "ev_boost"}),
        ({"goal": None}, {"ev_charge_target", "ev_ready_by"}),
        ({"limits": None}, {"ev_charge_target", "ev_ready_by"}),
        ({"capabilities": SMART.capabilities - {charging.CAN_STOP_BOOST}}, {"ev_boost"}),
    ],
)
async def test_only_the_controls_that_octopus_supports_exist(hass, entry, octopus, changes, missing):
    octopus.devices = [replace(SMART, **changes)]
    await _setup(hass, entry)
    domains = {"ev_charge_target": "number", "ev_ready_by": "select", "ev_smart_control": "switch", "ev_boost": "switch"}
    assert {key for key, domain in domains.items() if _state(hass, key, domain) is None} == missing


async def test_a_charger_gets_a_percentage_to_add(hass, entry, octopus):
    octopus.devices = [replace(SMART, goal=replace(GOAL, added=True, target=20.0))]
    await _setup(hass, entry)
    assert _state(hass, "ev_charge_target", "number") is None
    assert float(_state(hass, "ev_charge_amount", "number").state) == 20


async def test_target_keeps_the_time_and_shows_at_once(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    await _set(hass, "number", "set_value", "ev_charge_target", value=90)
    assert octopus.changes == [("set_charge_goal", replace(GOAL, target=90.0))]
    # Octopus still returns the old value, but the control does not jump back.
    assert float(_state(hass, "ev_charge_target", "number").state) == 90
    await _after(hass, freezer, seconds=50)
    assert float(_state(hass, "ev_charge_target", "number").state) == 90
    # From here on Octopus agrees, and later changes made in the app show up.
    octopus.devices = [replace(SMART, goal=replace(GOAL, target=90.0))]
    await _after(hass, freezer, seconds=50)
    octopus.devices = [replace(SMART, goal=replace(GOAL, target=60.0))]
    await _after(hass, freezer, seconds=50)
    assert float(_state(hass, "ev_charge_target", "number").state) == 60


async def test_a_change_that_never_arrives_is_not_shown_for_ever(hass, entry, freezer):
    await _setup(hass, entry)
    await _set(hass, "number", "set_value", "ev_charge_target", value=90)
    for _ in range(5):
        await _after(hass, freezer, seconds=50)
    assert float(_state(hass, "ev_charge_target", "number").state) == 80


async def test_time_keeps_the_target(hass, entry, octopus):
    await _setup(hass, entry)
    await _set(hass, "select", "select_option", "ev_ready_by", option="09:30")
    assert octopus.changes == [("set_charge_goal", replace(GOAL, ready_by=time(9, 30)))]
    assert _state(hass, "ev_ready_by", "select").state == "09:30"


async def test_two_changes_at_the_same_time_do_not_undo_each_other(hass, entry, octopus):
    await _setup(hass, entry)
    await asyncio.gather(
        _set(hass, "number", "set_value", "ev_charge_target", value=90),
        _set(hass, "select", "select_option", "ev_ready_by", option="09:30"),
    )
    assert octopus.changes[-1] == ("set_charge_goal", replace(GOAL, target=90.0, ready_by=time(9, 30)))


async def test_both_in_one_step(hass, entry, octopus):
    await _setup(hass, entry)
    await _act(hass, "set_charge_preferences", percentage=70, ready_by="06:30:00")
    assert octopus.changes == [("set_charge_goal", replace(GOAL, target=70.0, ready_by=time(6, 30)))]


@pytest.mark.parametrize(
    ("data", "key"),
    [
        ({"percentage": 5}, "target_not_allowed"),
        ({"percentage": 80.5}, "target_not_allowed"),
        ({"ready_by": "17:00:00"}, "time_not_allowed"),
        ({"ready_by": "07:15:00"}, "time_not_allowed"),
    ],
)
async def test_values_octopus_would_refuse_are_not_sent(hass, entry, octopus, data, key):
    await _setup(hass, entry)
    with pytest.raises(ServiceValidationError) as refused:
        await _act(hass, "set_charge_preferences", **data)
    assert refused.value.translation_key == key
    assert not octopus.changes


async def test_pause_and_resume(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    await _set(hass, "switch", "turn_off", "ev_smart_control")
    assert octopus.changes == [("set_smart_control", False)]
    assert _state(hass, "ev_smart_control", "switch").state == "off"
    assert _state(hass, "ev_status").state == "paused"
    octopus.devices = [replace(SMART, suspended=True)]
    await _after(hass, freezer, minutes=4)
    await _set(hass, "switch", "turn_on", "ev_smart_control")
    assert octopus.changes[-1] == ("set_smart_control", True)
    assert _state(hass, "ev_smart_control", "switch").state == "on"


async def test_charge_now_and_stop(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    await _set(hass, "switch", "turn_on", "ev_boost")
    assert octopus.changes == [("start_boost",)]
    assert (_state(hass, "ev_boost", "switch").state, _state(hass, "ev_status").state) == ("on", "boosting")
    octopus.devices = [BOOSTING]
    await _after(hass, freezer, seconds=50)
    await _set(hass, "switch", "turn_off", "ev_boost")
    assert octopus.changes[-1] == ("stop_boost",)
    assert _state(hass, "ev_boost", "switch").state == "off"
    # Octopus goes straight back to a smart charge: the switch must not hide it.
    octopus.devices = [SMART]
    await _after(hass, freezer, seconds=50)
    assert _state(hass, "ev_status").state == "scheduled"


async def test_charge_now_until_a_level_or_a_time(hass, entry, octopus):
    await hass.config.async_set_time_zone("Europe/Madrid")
    await _setup(hass, entry)
    await _act(hass, "start_boost_charge", percentage=90)
    await _act(hass, "start_boost_charge", end_time="2026-01-16 18:30:00")
    assert octopus.changes == [
        ("start_boost", ("target", 90)),
        ("start_boost", ("end_time", datetime(2026, 1, 16, 17, 30, tzinfo=timezone.utc))),
    ]


async def test_a_wrong_end_time_or_device_is_not_sent(hass, entry, octopus):
    await _setup(hass, entry)
    for moment in (NOW - timedelta(hours=1), NOW + timedelta(days=15)):
        with pytest.raises(ServiceValidationError) as refused:
            await _act(hass, "start_boost_charge", end_time=moment.isoformat())
        assert refused.value.translation_key == "end_time_not_allowed"
    with pytest.raises(ServiceValidationError) as refused:
        await hass.services.async_call(DOMAIN, "start_boost_charge", {"device_id": "nope"}, blocking=True)
    assert refused.value.translation_key == "car_not_found"
    assert not octopus.changes


@pytest.mark.parametrize(
    ("refusal", "key"),
    [
        (OctopusRefusedError("no", {"KT-CT-4357"}, ["BC_DEVICE_NOT_AT_HOME"]), "car_not_plugged_in"),
        (OctopusRefusedError("no", {"KT-CT-4357"}, ["BC_DEVICE_FULLY_CHARGED"]), "car_full"),
        (OctopusRefusedError("Something new", {"KT-CT-1"}, ["BC_SOMETHING_NEW"]), "refused"),
        (OctopusUnconfirmedError("no answer"), "unconfirmed"),
        (OctopusLoginError("no login"), "not_sent"),
    ],
)
async def test_a_failed_change_is_explained_and_not_shown_as_done(hass, entry, octopus, freezer, refusal, key):
    await _setup(hass, entry)
    octopus.refusal = refusal
    with pytest.raises(HomeAssistantError) as failed:
        await _set(hass, "switch", "turn_on", "ev_boost")
    assert failed.value.translation_key == key
    assert _state(hass, "ev_boost", "switch").state == "off"
    # What we knew was perhaps outdated, so it was read again, and is soon read once more.
    assert octopus.calls["devices"] == 2
    await _after(hass, freezer, seconds=50)
    assert octopus.calls["devices"] == 3
    assert _state(hass, "ev_boost", "switch").state == "off"
    assert len(octopus.changes) == 1


async def test_refreshes_faster_for_a_few_minutes_after_a_change(hass, entry, octopus, freezer):
    await _setup(hass, entry)
    await _set(hass, "number", "set_value", "ev_charge_target", value=90)
    before = octopus.calls["plan"]
    for _ in range(3):
        await _after(hass, freezer, seconds=50)
    assert octopus.calls["plan"] - before == 3
    await _after(hass, freezer, minutes=4)
    before = octopus.calls["plan"]
    for _ in range(3):
        await _after(hass, freezer, seconds=50)
    assert octopus.calls["plan"] - before <= 1


async def test_actions_disappear_with_the_last_entry(hass, entry):
    await _setup(hass, entry)
    assert {"set_charge_preferences", "start_boost_charge"} <= hass.services.async_services()[DOMAIN].keys()
    assert await hass.config_entries.async_unload(entry.entry_id)
    assert not hass.services.async_services().get(DOMAIN)
