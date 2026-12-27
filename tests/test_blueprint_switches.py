"""Tests for the "pause devices while charging" automation, run by Home Assistant itself."""

import asyncio
from datetime import datetime
from pathlib import Path
import shutil

from homeassistant.setup import async_setup_component
import pytest
from pytest_homeassistant_custom_component.common import async_fire_time_changed

BLUEPRINT = "octopus_spain_fork/pause_switches.yaml"
SOURCE = Path(__file__).parents[1] / "blueprints" / "automation" / BLUEPRINT
STATUS, POWER, MEMORY = "sensor.car_status", "sensor.car_power", "input_text.memory"
HEATER, WASHER, LAMP = "switch.heater", "switch.washer", "switch.lamp"
LIVING, BEDROOM = "climate.living", "climate.bedroom"
DISHWASHER, DISHWASHER_POWER = "switch.dishwasher", "sensor.dishwasher_power"


class House:
    """The car, the switches and the clock."""

    def __init__(self, hass, freezer) -> None:
        self.hass, self.freezer = hass, freezer
        self.calls: list[tuple[str, list[str]]] = []
        self.modes: list[tuple[str, str]] = []

    async def switch(self, call) -> None:
        """Act like real switches: one that is offline ignores the order."""
        state = call.service.removeprefix("turn_")
        self.calls.append((state, sorted(call.data["entity_id"])))
        for entity in call.data["entity_id"]:
            if self.state(entity) != "unavailable":
                self.hass.states.async_set(entity, state)

    async def set_mode(self, call) -> None:
        """Act like a real air conditioner: one that is offline ignores the order."""
        for entity in call.data["entity_id"]:
            self.modes.append((entity, call.data["hvac_mode"]))
            if self.state(entity) != "unavailable":
                self.hass.states.async_set(entity, call.data["hvac_mode"])

    def state(self, entity: str) -> str:
        return self.hass.states.get(entity).state

    async def set(self, entity: str, state: str, unit: str = "kW") -> None:
        attributes = {"unit_of_measurement": unit} if entity.startswith("sensor.") else {}
        self.hass.states.async_set(entity, state, attributes)
        await self.hass.async_block_till_done()

    async def wait(self, minutes: int) -> None:
        for _ in range(minutes):
            self.freezer.tick(60)
            async_fire_time_changed(self.hass)
            await self.hass.async_block_till_done()


@pytest.fixture
def protected() -> list[dict[str, str]]:
    """No appliance is protected, as in an automation made before that setting existed."""
    return []


@pytest.fixture
async def house(hass, tmp_path, freezer, protected):
    """Start the automation with the car plugged in and idle, the heater and washer on."""
    hass.config.config_dir = str(tmp_path)
    copy = tmp_path / "blueprints" / "automation" / BLUEPRINT
    copy.parent.mkdir(parents=True)
    shutil.copy(SOURCE, copy)
    freezer.move_to(datetime.fromisoformat("2026-01-15T11:01:00+00:00"))
    home = House(hass, freezer)
    for service in ("turn_on", "turn_off"):
        hass.services.async_register("switch", service, home.switch)
    hass.services.async_register("climate", "set_hvac_mode", home.set_mode)
    await home.set(STATUS, "ready")
    await home.set(POWER, "0")
    start = ((HEATER, "on"), (WASHER, "on"), (LAMP, "off"), (LIVING, "off"), (BEDROOM, "off"))
    for entity, state in start:
        await home.set(entity, state)
    assert await async_setup_component(hass, "input_text", {"input_text": {"memory": {}}})
    inputs = {
        "status_entity": STATUS,
        "power_entity": POWER,
        "devices": [HEATER, WASHER, LAMP, LIVING, BEDROOM],
        "memory": MEMORY,
    }
    if protected:
        await home.set(DISHWASHER, "on")
        await home.set(DISHWASHER_POWER, "0.6", "W")
        inputs["protected"] = protected
    config = {"use_blueprint": {"path": BLUEPRINT, "input": inputs}}
    assert await async_setup_component(hass, "automation", {"automation": config})
    await hass.async_block_till_done()
    yield home
    automations = hass.states.async_entity_ids("automation")
    await hass.services.async_call("automation", "turn_off", {"entity_id": automations}, blocking=True)


async def test_only_the_ones_that_were_on_go_off_and_come_back(house):
    await house.set(POWER, "2")
    assert house.calls == [("off", [HEATER, WASHER])]
    await house.wait(12)
    await house.set(POWER, "0")
    await house.wait(1)
    assert len(house.calls) == 1
    await house.wait(2)
    assert house.calls[1:] == [("on", [HEATER, WASHER])]
    assert house.state(LAMP) == "off"
    assert house.state(MEMORY) == ""
    await house.wait(12)
    assert len(house.calls) == 2


async def test_a_short_cut_does_not_turn_them_on(house):
    await house.set(POWER, "2")
    await house.set(POWER, "0")
    await house.wait(1)
    await house.set(POWER, "2")
    await house.wait(6)
    assert house.calls == [("off", [HEATER, WASHER])]


async def test_one_turned_on_by_hand_stays_on(house):
    await house.set(POWER, "2")
    await house.set(LAMP, "on")
    await house.set(HEATER, "on")
    await house.set(POWER, "2.1")
    await house.wait(12)
    assert len(house.calls) == 1
    assert (house.state(LAMP), house.state(HEATER)) == ("on", "on")


async def test_nothing_was_on(house):
    await house.set(HEATER, "off")
    await house.set(WASHER, "off")
    await house.set(POWER, "2")
    await house.set(LAMP, "on")
    await house.wait(6)
    await house.set(POWER, "0")
    await house.wait(6)
    assert house.calls == []
    assert house.state(MEMORY) == ""


async def test_a_restart_during_the_charge(house):
    """The sensors come back as unknown, and by then the car has finished."""
    await house.set(POWER, "2")
    await house.set(STATUS, "unavailable")
    await house.set(POWER, "unavailable")
    await house.wait(6)
    assert len(house.calls) == 1
    await house.set(STATUS, "ready")
    await house.set(POWER, "0")
    await house.wait(3)
    assert house.calls[1:] == [("on", [HEATER, WASHER])]


async def test_charging_away_from_home(house):
    await house.set(STATUS, "unplugged")
    await house.set(POWER, "150")
    await house.wait(6)
    assert house.calls == []


async def test_unplugging_turns_them_on_at_once(house):
    await house.set(POWER, "2")
    await house.set(STATUS, "unplugged")
    assert house.calls[1:] == [("on", [HEATER, WASHER])]


@pytest.mark.parametrize(("power", "expected"), [("30", 0), ("2000", 1)])
async def test_a_sensor_in_watts(house, power, expected):
    await house.set(POWER, power, "W")
    assert len(house.calls) == expected


async def test_one_that_is_offline_comes_back_later(house, hass, freezer):
    await house.set(POWER, "2")
    await house.set(HEATER, "unavailable")
    # Real time does not move, so step over the 40 seconds that it waits for the switch.
    hass.states.async_set(STATUS, "unplugged")
    for _ in range(1000):
        await asyncio.sleep(0)
    assert house.state(MEMORY).startswith("charging,")
    freezer.tick(41)
    async_fire_time_changed(hass)
    await hass.async_block_till_done()
    assert house.state(WASHER) == "on"
    assert house.state(MEMORY).startswith("pending,")
    await house.set(HEATER, "off")
    await house.wait(6)
    assert house.state(HEATER) == "on"
    assert house.state(MEMORY) == ""


async def test_air_conditioners_go_back_to_their_mode(house):
    await house.set(LIVING, "heat")
    await house.set(POWER, "2")
    assert house.modes == [(LIVING, "off")]
    await house.set(POWER, "0")
    await house.wait(3)
    assert house.modes[1:] == [(LIVING, "heat")]
    assert house.state(BEDROOM) == "off"
    assert house.state(MEMORY) == ""


async def test_an_air_conditioner_changed_by_hand_keeps_its_mode(house):
    await house.set(LIVING, "heat")
    await house.set(BEDROOM, "cool")
    await house.set(POWER, "2")
    await house.set(LIVING, "dry")
    await house.set(POWER, "0")
    await house.wait(3)
    assert house.modes[2:] == [(BEDROOM, "cool")]
    assert house.state(LIVING) == "dry"


async def test_charging_again_while_one_is_pending(house):
    """The mode of the one that is offline survives a second charge."""
    await house.set(LIVING, "heat")
    await house.set(POWER, "2")
    await house.set(LIVING, "unavailable")
    # Too soon for the wait to end: go straight to the state it would leave.
    memory = house.state(MEMORY).split(",")
    await house.set(MEMORY, "pending," + next(item for item in memory if item.endswith("=heat")))
    await house.set(BEDROOM, "cool")
    await house.set(POWER, "2.1")
    assert house.modes[1:] == [(BEDROOM, "off")]
    await house.set(LIVING, "off")
    await house.set(STATUS, "unplugged")
    assert sorted(house.modes[2:]) == [(BEDROOM, "cool"), (LIVING, "heat")]


with_dishwasher = pytest.mark.parametrize("protected", [[{"device": DISHWASHER, "power": DISHWASHER_POWER}]])


@with_dishwasher
@pytest.mark.parametrize(("power", "unit"), [("1829", "W"), ("42", "W"), ("0.04", "kW"), ("unavailable", "W")])
async def test_an_appliance_in_use_is_not_turned_off(house, power, unit):
    """Only the others go off, and it is not touched when the charge ends either."""
    await house.wait(60)
    await house.set(DISHWASHER_POWER, power, unit)
    await house.wait(60)
    await house.set(POWER, "2")
    assert house.calls == [("off", [HEATER, WASHER])]
    await house.set(STATUS, "unplugged")
    assert house.calls[1:] == [("on", [HEATER, WASHER])]


@with_dishwasher
async def test_an_idle_appliance_goes_off_and_comes_back(house):
    await house.wait(31)
    await house.set(POWER, "2")
    assert house.calls == [("off", [DISHWASHER, HEATER, WASHER])]
    await house.set(STATUS, "unplugged")
    assert house.calls[1:] == [("on", [DISHWASHER, HEATER, WASHER])]


@with_dishwasher
@pytest.mark.parametrize(("quiet", "expected"), [(22, "on"), (31, "off")])
async def test_a_pause_in_the_program_is_not_the_end(house, quiet, expected):
    """A real dishwasher draws nothing for up to 22 minutes while it dries."""
    await house.set(DISHWASHER_POWER, "1829", "W")
    await house.wait(10)
    await house.set(DISHWASHER_POWER, "0.6", "W")
    await house.wait(quiet)
    await house.set(POWER, "2")
    assert house.state(DISHWASHER) == expected


@with_dishwasher
async def test_an_appliance_that_finishes_during_the_charge_stays_on(house):
    await house.set(DISHWASHER_POWER, "1829", "W")
    await house.set(POWER, "2")
    await house.set(DISHWASHER_POWER, "0.6", "W")
    await house.wait(60)
    assert house.calls == [("off", [HEATER, WASHER])]


@pytest.mark.parametrize("protected", [[{"device": HEATER, "power": DISHWASHER_POWER}]])
async def test_an_appliance_in_both_lists_is_protected(house):
    await house.set(DISHWASHER_POWER, "1829", "W")
    await house.set(POWER, "2")
    assert house.calls == [("off", [WASHER])]
