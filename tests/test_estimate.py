"""Tests for the charge estimate inside Home Assistant: options, entities and updates."""

from dataclasses import replace

from homeassistant.helpers import entity_registry as er
import pytest

from custom_components.octopus_spain_fork.const import CONF_ACCOUNTS, CONF_APIKEY, DOMAIN

# The fixtures replace Octopus, and pytest finds them by name.
from tests.test_intelligent import (  # noqa: F401
    BOOSTING,
    SMART,
    _custom_integrations,
    _setup,
    _state,
    entry,
    octopus,
)

AMPS = "sensor.car_amps"
KEYS = {
    "ev_estimated_end": "sensor",
    "ev_solar_battery": "sensor",
    "ev_recommended_amps": "sensor",
    "ev_slow_charge": "binary_sensor",
}
CHOICES = {
    "car_id": BOOSTING.id,
    "amps_entity": AMPS,
    "max_amps": 32,
    "target": 80,
    "voltage": 230,
    "phases": "1",
}


async def _choose(hass, entry, choices):  # noqa: F811
    """Fill in the form of the options."""
    flow = await hass.config_entries.options.async_init(entry.entry_id)
    assert (flow["type"], flow["menu_options"]) == ("menu", ["car", "login"])
    flow = await hass.config_entries.options.async_configure(flow["flow_id"], {"next_step_id": "car"})
    assert (flow["type"], flow["step_id"]) == ("form", "car")
    flow = await hass.config_entries.options.async_configure(flow["flow_id"], choices)
    assert flow["type"] == "create_entry"
    await hass.async_block_till_done()


def _values(hass):
    return {key: state and state.state for key, domain in KEYS.items() for state in [_state(hass, key, domain)]}


@pytest.fixture
async def configured(hass, entry, octopus):  # noqa: F811
    """A car at 55.2% of 50 kWh, at 13:00 in Madrid, set to 10 A."""
    hass.states.async_set(AMPS, "10", {"device_class": "current"})
    await _setup(hass, entry)
    await _choose(hass, entry, CHOICES)
    return entry


async def test_nothing_is_added_until_it_is_configured(hass, entry):  # noqa: F811
    await _setup(hass, entry)
    assert set(_values(hass).values()) == {None}


async def test_estimate_with_the_amps_of_the_car(hass, configured):
    # 24.8% of 50 kWh is 13.8 kWh with losses: six hours at 2.3 kW, but only four are left.
    values = _values(hass)
    assert values["ev_estimated_end"].startswith("2026-01-16T17:59")
    assert (values["ev_solar_battery"], values["ev_recommended_amps"]) == ("71.8", "15")
    slow = _state(hass, "ev_slow_charge", "binary_sensor")
    assert (slow.state, slow.attributes["car_kw"], slow.attributes["octopus_kw"]) == ("on", 2.3, 7.4)


async def test_saving_the_options_reloads_once(hass, configured, octopus):  # noqa: F811
    before = octopus.calls["devices"]
    await _choose(hass, configured, {**CHOICES, "max_amps": 10})
    assert _values(hass)["ev_recommended_amps"] == "10"
    assert octopus.calls["devices"] == before + 1


async def test_changing_the_amps_updates_it_at_once(hass, configured):
    hass.states.async_set(AMPS, "32", {"device_class": "current"})
    await hass.async_block_till_done()
    values = _values(hass)
    assert (values["ev_solar_battery"], values["ev_slow_charge"]) == ("80.0", "off")
    hass.states.async_set(AMPS, "unavailable")
    await hass.async_block_till_done()
    values = _values(hass)
    assert (values["ev_solar_battery"], values["ev_slow_charge"], values["ev_recommended_amps"]) == ("unknown", "unknown", "15")


async def test_no_warning_while_unplugged(hass, entry, octopus):  # noqa: F811
    octopus.devices = [replace(SMART, state="SMART_CONTROL_NOT_AVAILABLE")]
    hass.states.async_set(AMPS, "10", {"device_class": "current"})
    await _setup(hass, entry)
    await _choose(hass, entry, CHOICES)
    assert _values(hass)["ev_slow_charge"] == "off"


async def test_emptying_the_sensor_removes_the_estimate(hass, configured):
    await _choose(hass, configured, {key: value for key, value in CHOICES.items() if key != "amps_entity"})
    assert set(_values(hass).values()) == {None}
    assert _state(hass, "ev_battery").state == "55.2"


async def test_login_options_and_estimate_do_not_erase_each_other(hass, configured, monkeypatch):
    from custom_components.octopus_spain_fork.lib.octopus_spain_fork import OctopusSpain

    async def choices(_self):
        return [{"number": configured.data[CONF_ACCOUNTS][0]}]

    monkeypatch.setattr(OctopusSpain, "account_choices", choices)
    assert configured.data[CONF_APIKEY] == "key"
    flow = await hass.config_entries.options.async_init(configured.entry_id)
    for answer in ({"next_step_id": "login"}, {"auth_type": "apikey"}, {"apikey": "other"}):
        flow = await hass.config_entries.options.async_configure(flow["flow_id"], answer)
    assert flow["type"] == "create_entry"
    await hass.async_block_till_done()
    assert configured.data[CONF_APIKEY] == "other"
    assert _values(hass)["ev_recommended_amps"] == "15"


async def test_without_a_car_the_options_go_straight_to_the_login(hass, entry, octopus):  # noqa: F811
    octopus.devices = []
    await _setup(hass, entry)
    flow = await hass.config_entries.options.async_init(entry.entry_id)
    assert (flow["type"], flow["step_id"]) == ("form", "login")
    assert not [item for item in er.async_get(hass).entities.values() if item.platform == DOMAIN and "ev_" in item.unique_id]
