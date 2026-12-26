"""Tests for the "pause switches while charging" automation, run by Home Assistant itself."""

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


class House:
    """The car, the switches and the clock."""

    def __init__(self, hass, freezer) -> None:
        self.hass, self.freezer = hass, freezer
        self.calls: list[tuple[str, list[str]]] = []

    async def switch(self, call) -> None:
        """Act like real switches: one that is offline ignores the order."""
        state = call.service.removeprefix("turn_")
        self.calls.append((state, sorted(call.data["entity_id"])))
        for entity in call.data["entity_id"]:
            if self.state(entity) != "unavailable":
                self.hass.states.async_set(entity, state)

    def state(self, entity: str) -> str:
        return self.hass.states.get(entity).state

    async def set(self, entity: str, state: str, unit: str = "kW") -> None:
        attributes = {"unit_of_measurement": unit} if entity == POWER else {}
        self.hass.states.async_set(entity, state, attributes)
        await self.hass.async_block_till_done()

    async def wait(self, minutes: int) -> None:
        for _ in range(minutes):
            self.freezer.tick(60)
            async_fire_time_changed(self.hass)
            await self.hass.async_block_till_done()


@pytest.fixture
async def house(hass, tmp_path, freezer):
    """Start the automation with the car plugged in and idle, the heater and washer on."""
    hass.config.config_dir = str(tmp_path)
    copy = tmp_path / "blueprints" / "automation" / BLUEPRINT
    copy.parent.mkdir(parents=True)
    shutil.copy(SOURCE, copy)
    freezer.move_to(datetime.fromisoformat("2026-01-15T11:01:00+00:00"))
    home = House(hass, freezer)
    for service in ("turn_on", "turn_off"):
        hass.services.async_register("switch", service, home.switch)
    await home.set(STATUS, "ready")
    await home.set(POWER, "0")
    for entity, state in ((HEATER, "on"), (WASHER, "on"), (LAMP, "off")):
        await home.set(entity, state)
    assert await async_setup_component(hass, "input_text", {"input_text": {"memory": {}}})
    inputs = {
        "status_entity": STATUS,
        "power_entity": POWER,
        "switches": [HEATER, WASHER, LAMP],
        "memory": MEMORY,
    }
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
    # Real time does not move, so step over the 10 seconds that it waits for the switch.
    hass.states.async_set(STATUS, "unplugged")
    for _ in range(3):
        for _ in range(50):
            await asyncio.sleep(0)
        freezer.tick(11)
        async_fire_time_changed(hass)
    await hass.async_block_till_done()
    assert house.state(WASHER) == "on"
    assert house.state(MEMORY).startswith("pending,")
    await house.set(HEATER, "off")
    await house.wait(6)
    assert house.state(HEATER) == "on"
    assert house.state(MEMORY) == ""
