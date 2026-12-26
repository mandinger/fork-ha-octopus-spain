"""Tests for the "solar hours only" automation, run by Home Assistant itself."""

import asyncio
from datetime import datetime
from pathlib import Path
import shutil
from zoneinfo import ZoneInfo

from homeassistant.setup import async_setup_component
import pytest
from pytest_homeassistant_custom_component.common import async_fire_time_changed

BLUEPRINT = "octopus_spain_fork/solar_hours_only.yaml"
SOURCE = Path(__file__).parents[1] / "blueprints" / "automation" / BLUEPRINT
MADRID = ZoneInfo("Europe/Madrid")
STATUS, BATTERY, TARGET = "sensor.car_status", "sensor.car_battery", "number.car_target"


@pytest.fixture
async def run(hass, tmp_path, freezer):
    """Start the automation with the car in a state, at a time, and return what it sets."""
    hass.config.config_dir = str(tmp_path)
    copy = tmp_path / "blueprints" / "automation" / BLUEPRINT
    copy.parent.mkdir(parents=True)
    shutil.copy(SOURCE, copy)
    await hass.config.async_set_time_zone("Europe/Madrid")
    values: list[int] = []

    async def set_value(call) -> None:
        # Like the real control, it takes a moment and then shows the new value.
        assert call.data["entity_id"] == [TARGET]
        values.append(call.data["value"])
        for _ in range(5):
            await asyncio.sleep(0)
        hass.states.async_set(TARGET, str(call.data["value"]))

    hass.services.async_register("number", "set_value", set_value)

    async def start(clock: str, status: str, battery: str, target: str, **inputs) -> list[int]:
        freezer.move_to(datetime.fromisoformat(f"2026-01-15T{clock}").replace(tzinfo=MADRID))
        for entity, value in ((STATUS, status), (BATTERY, battery), (TARGET, target)):
            hass.states.async_set(entity, value)
        entities = {"status_entity": STATUS, "battery_entity": BATTERY, "target_entity": TARGET}
        config = {"use_blueprint": {"path": BLUEPRINT, "input": {**entities, **inputs}}}
        assert await async_setup_component(hass, "automation", {"automation": config})
        await hass.async_block_till_done()
        freezer.tick(601)
        async_fire_time_changed(hass)
        await hass.async_block_till_done()
        return values

    yield start
    automations = hass.states.async_entity_ids("automation")
    await hass.services.async_call("automation", "turn_off", {"entity_id": automations}, blocking=True)


@pytest.mark.parametrize(
    ("clock", "status", "battery", "target", "expected"),
    [
        # Solar hours: charge up to the high target, and leave it there.
        ("12:00", "ready", "60.7", "60", [100]),
        ("14:00", "smart_charging", "85", "100", []),
        # Other hours: no more than the battery already has.
        ("17:00", "smart_charging", "98.4", "100", [98]),
        ("20:00", "ready", "60.7", "100", [60]),
        ("20:00", "ready", "60.7", "60", []),
        ("11:00", "scheduled", "70", "100", [70]),
        # Too empty for tomorrow: charge up to the minimum, whatever the hour.
        ("20:00", "scheduled", "20", "100", [50]),
        ("23:00", "smart_charging", "30", "50", []),
        # The target also limits the car itself, so raise it for a trip or a boost.
        ("09:00", "unplugged", "87", "87", [100]),
        ("22:00", "boosting", "87", "87", [100]),
        # Do nothing when paused or when something is unknown.
        ("17:00", "paused", "90", "100", []),
        ("17:00", "connection_lost", "90", "100", []),
        ("17:00", "unavailable", "unavailable", "100", []),
        ("17:00", "ready", "90", "unavailable", []),
        # The integration is still loading: the target is back but the level is not.
        ("11:56", "ready", "unavailable", "59", []),
        # Without a battery level, the minimum is the safe choice.
        ("20:00", "ready", "unknown", "100", [50]),
    ],
)
async def test_target_for_each_situation(run, clock, status, battery, target, expected):
    assert await run(clock, status, battery, target) == expected


async def test_acts_when_plugged_in_without_waiting(run, hass):
    values = await run("20:00", "unplugged", "60.7", "100")
    assert values == []
    hass.states.async_set(STATUS, "scheduled")
    await hass.async_block_till_done()
    assert values == [60]


async def test_acts_the_second_the_solar_hours_end(run, hass, freezer):
    values = await run("16:45", "smart_charging", "98.4", "100")
    assert values == []
    freezer.move_to(datetime(2026, 1, 15, 17, 0, tzinfo=MADRID))
    async_fire_time_changed(hass)
    await hass.async_block_till_done()
    assert values == [98]


@pytest.mark.parametrize(("lead", "raised_at"), [(None, 55), (20, 40), (0, 60)])
async def test_raises_the_target_some_minutes_before(run, hass, freezer, lead, raised_at):
    """It happens on the minute, not at the next check every ten minutes."""
    inputs = {} if lead is None else {"lead": lead}
    values = await run("11:21", "ready", "60.7", "60", **inputs)
    for minute in range(32, 61):
        freezer.move_to(datetime(2026, 1, 15, 11 + minute // 60, minute % 60, tzinfo=MADRID))
        async_fire_time_changed(hass)
        await hass.async_block_till_done()
        assert values == ([100] if minute >= raised_at else []), minute


async def test_own_values(run):
    inputs = {"solar_target": 80, "minimum": 30, "start": "13:00:00", "end": "16:00:00"}
    assert await run("12:15", "ready", "20", "80", **inputs) == [30]


async def test_a_lost_change_is_sent_again_at_once(run, hass):
    """Seen live: a target sent one second after "Charge now" stopped did not stay."""
    values = await run("01:05", "boosting", "59.4", "80", solar_target=80)
    assert values == []
    hass.states.async_set(STATUS, "ready")
    await hass.async_block_till_done()
    assert values == [59]
    hass.states.async_set(TARGET, "80")
    await hass.async_block_till_done()
    assert values == [59, 59]
