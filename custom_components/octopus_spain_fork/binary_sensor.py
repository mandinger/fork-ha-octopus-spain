"""Binary sensors of Octopus Spain: whether Octopus is smart charging the car."""
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .estimate import (
    ESTIMATE_BINARY_SENSORS,
    EstimateBinarySensor,
    async_setup_estimate,
)
from .intelligent import BINARY_SENSORS, CarBinarySensor, async_setup_car_entities
from .runtime import OctopusSpainConfigEntry


async def async_setup_entry(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the binary sensors."""
    async_setup_car_entities(entry, async_add_entities, BINARY_SENSORS, CarBinarySensor)
    async_setup_estimate(
        hass, entry, async_add_entities, ESTIMATE_BINARY_SENSORS, EstimateBinarySensor, "binary_sensor"
    )
