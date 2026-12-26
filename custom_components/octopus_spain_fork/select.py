"""Selects of Octopus Spain: when the car has to be ready."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import time

from homeassistant.components.select import SelectEntity, SelectEntityDescription
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .intelligent import (
    CarDescription,
    CarGoalEntity,
    async_setup_car_entities,
    can_set_goal,
)
from .runtime import OctopusSpainConfigEntry


@dataclass(frozen=True, kw_only=True)
class CarSelectDescription(SelectEntityDescription, CarDescription):
    """A select of a car."""


SELECTS = (
    # pylint cannot see the fields that Home Assistant's description classes generate.
    CarSelectDescription(  # pylint: disable=unexpected-keyword-arg
        key="ev_ready_by",
        icon="mdi:clock-check-outline",
        entity_category=EntityCategory.CONFIG,
        value_fn=lambda car, _now: f"{car.device.goal.ready_by:%H:%M}" if car.device.goal else None,
        exists_fn=can_set_goal,
    ),
)


class CarSelect(CarGoalEntity, SelectEntity):
    """The time by which the car has to be charged, every day."""

    @property
    def options(self) -> list[str]:
        """Return the times Octopus accepts."""
        return [f"{moment:%H:%M}" for moment in self._limits.times]

    @property
    def current_option(self) -> str | None:
        """Return the current time."""
        return self._compute(self.entity_description.value_fn)

    async def async_select_option(self, option: str) -> None:
        """Change the time."""
        await self.coordinator.async_set_goal(self._device_id, ready_by=time.fromisoformat(option))


async def async_setup_entry(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the selects."""
    async_setup_car_entities(entry, async_add_entities, SELECTS, CarSelect)
