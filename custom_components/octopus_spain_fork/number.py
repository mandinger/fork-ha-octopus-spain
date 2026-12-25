"""Numbers of Octopus Spain: how much to charge the car."""
from __future__ import annotations

from dataclasses import dataclass

from homeassistant.components.number import (
    NumberEntity,
    NumberEntityDescription,
    NumberMode,
)
from homeassistant.const import PERCENTAGE, EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import CarData
from .intelligent import (
    CarDescription,
    CarGoalEntity,
    async_setup_car_entities,
    can_set_goal,
)
from .runtime import OctopusSpainConfigEntry


@dataclass(frozen=True, kw_only=True)
class CarNumberDescription(NumberEntityDescription, CarDescription):
    """A number of a car."""


def _describe(key: str, added: bool) -> CarNumberDescription:
    """Describe the target: a battery level, or for chargers the percentage to add."""

    def exists(car: CarData) -> bool:
        return can_set_goal(car) and car.device.goal.added is added

    # pylint cannot see the fields that Home Assistant's description classes generate.
    return CarNumberDescription(  # pylint: disable=unexpected-keyword-arg
        key=key,
        icon="mdi:battery-charging-high",
        native_unit_of_measurement=PERCENTAGE,
        entity_category=EntityCategory.CONFIG,
        mode=NumberMode.SLIDER,
        value_fn=lambda car, _now: car.device.goal.target if car.device.goal else None,
        exists_fn=exists,
    )


NUMBERS = (_describe("ev_charge_target", added=False), _describe("ev_charge_amount", added=True))


class CarNumber(CarGoalEntity, NumberEntity):
    """How much to charge the car, every day."""

    @property
    def native_value(self) -> float | None:
        """Return the current target."""
        return self._compute(self.entity_description.value_fn)

    @property
    def native_min_value(self) -> float:
        """Return the lowest target Octopus accepts."""
        return self._limits.lowest

    @property
    def native_max_value(self) -> float:
        """Return the highest target Octopus accepts."""
        return self._limits.highest

    @property
    def native_step(self) -> float:
        """Return the step between targets."""
        return self._limits.step

    async def async_set_native_value(self, value: float) -> None:
        """Change the target."""
        await self.coordinator.async_set_goal(self._device_id, target=value)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the numbers."""
    async_setup_car_entities(entry, async_add_entities, NUMBERS, CarNumber)
