"""Switches of Octopus Spain: pause smart charging, or charge now."""
from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Any

from homeassistant.components.switch import SwitchEntity, SwitchEntityDescription
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import OctopusIntelligentCoordinator
from .intelligent import (
    CarDescription,
    CarEntity,
    async_setup_car_entities,
    can_boost,
)
from .lib.charging import CAN_PAUSE, STATE_BOOSTING
from .runtime import OctopusSpainConfigEntry


@dataclass(frozen=True, kw_only=True)
class CarSwitchDescription(SwitchEntityDescription, CarDescription):
    """A switch of a car."""

    set_fn: Callable[[OctopusIntelligentCoordinator, str, bool], Awaitable[None]]


def _set_boost(coordinator: OctopusIntelligentCoordinator, device_id: str, active: bool) -> Awaitable[None]:
    return coordinator.async_start_boost(device_id) if active else coordinator.async_stop_boost(device_id)


# pylint cannot see the fields that Home Assistant's description classes generate.
# pylint: disable=unexpected-keyword-arg
SWITCHES = (
    CarSwitchDescription(
        key="ev_smart_control",
        icon="mdi:calendar-check",
        entity_category=EntityCategory.CONFIG,
        value_fn=lambda car, _now: not car.device.suspended,
        exists_fn=lambda car: CAN_PAUSE in car.device.capabilities,
        set_fn=lambda coordinator, device_id, on: coordinator.async_set_smart_control(device_id, on),
    ),
    CarSwitchDescription(
        key="ev_boost",
        icon="mdi:flash",
        entity_category=EntityCategory.CONFIG,
        value_fn=lambda car, _now: car.device.state == STATE_BOOSTING,
        exists_fn=can_boost,
        set_fn=_set_boost,
    ),
)
# pylint: enable=unexpected-keyword-arg


class CarSwitch(CarEntity, SwitchEntity):
    """A switch of a car."""

    entity_description: CarSwitchDescription

    @property
    def is_on(self) -> bool:
        """Return the state."""
        return self._compute(self.entity_description.value_fn)

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn it on."""
        await self.entity_description.set_fn(self.coordinator, self._device_id, True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn it off."""
        await self.entity_description.set_fn(self.coordinator, self._device_id, False)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the switches."""
    async_setup_car_entities(entry, async_add_entities, SWITCHES, CarSwitch)
