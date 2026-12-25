"""Actions for a car: change how it charges in one step, or charge it now."""
from __future__ import annotations

from datetime import timedelta

import voluptuous as vol

from homeassistant.const import ATTR_DEVICE_ID
from homeassistant.core import HomeAssistant, ServiceCall, callback
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import config_validation as cv, device_registry as dr
from homeassistant.util import dt as dt_util

from .const import DOMAIN, SERVICE_SET_CHARGE_PREFERENCES, SERVICE_START_BOOST_CHARGE
from .coordinator import OctopusIntelligentCoordinator
from .intelligent import can_boost

ATTR_PERCENTAGE = "percentage"
ATTR_READY_BY = "ready_by"
ATTR_END_TIME = "end_time"
# Octopus accepts end times up to two weeks away.
LONGEST_BOOST = timedelta(days=14)

SET_CHARGE_PREFERENCES_SCHEMA = vol.All(
    vol.Schema(
        {
            vol.Required(ATTR_DEVICE_ID): cv.string,
            vol.Optional(ATTR_PERCENTAGE): vol.Coerce(float),
            vol.Optional(ATTR_READY_BY): cv.time,
        }
    ),
    cv.has_at_least_one_key(ATTR_PERCENTAGE, ATTR_READY_BY),
)
START_BOOST_CHARGE_SCHEMA = vol.Schema(
    {
        vol.Required(ATTR_DEVICE_ID): cv.string,
        vol.Exclusive(ATTR_END_TIME, "until"): cv.datetime,
        vol.Exclusive(ATTR_PERCENTAGE, "until"): vol.All(vol.Coerce(int), vol.Range(min=1, max=100)),
    }
)


def _find_car(hass: HomeAssistant, call: ServiceCall) -> tuple[OctopusIntelligentCoordinator, str]:
    """Return the coordinator and the Octopus id of the chosen Home Assistant device."""
    device = dr.async_get(hass).async_get(call.data[ATTR_DEVICE_ID])
    for entry in hass.config_entries.async_loaded_entries(DOMAIN):
        if device is None or entry.entry_id not in device.config_entries:
            continue
        coordinator = entry.runtime_data.intelligent
        for domain, car in device.identifiers:
            if domain == DOMAIN and car in coordinator.data:
                return coordinator, car
    raise ServiceValidationError(translation_domain=DOMAIN, translation_key="car_not_found")


@callback
def async_register_car_actions(hass: HomeAssistant) -> None:
    """Register the actions, once for all entries."""
    if hass.services.has_service(DOMAIN, SERVICE_SET_CHARGE_PREFERENCES):
        return

    async def set_charge_preferences(call: ServiceCall) -> None:
        coordinator, car = _find_car(hass, call)
        await coordinator.async_set_goal(
            car, target=call.data.get(ATTR_PERCENTAGE), ready_by=call.data.get(ATTR_READY_BY)
        )

    async def start_boost_charge(call: ServiceCall) -> None:
        coordinator, car = _find_car(hass, call)
        if not can_boost(coordinator.data[car]):
            raise ServiceValidationError(translation_domain=DOMAIN, translation_key="boost_not_supported")
        end_time = call.data.get(ATTR_END_TIME)
        if end_time is not None:
            end_time = dt_util.as_utc(end_time)
            wait = end_time - dt_util.utcnow()
            if not timedelta(minutes=1) <= wait <= LONGEST_BOOST:
                raise ServiceValidationError(translation_domain=DOMAIN, translation_key="end_time_not_allowed")
        await coordinator.async_start_boost(car, end_time=end_time, target=call.data.get(ATTR_PERCENTAGE))

    hass.services.async_register(
        DOMAIN, SERVICE_SET_CHARGE_PREFERENCES, set_charge_preferences, schema=SET_CHARGE_PREFERENCES_SCHEMA
    )
    hass.services.async_register(
        DOMAIN, SERVICE_START_BOOST_CHARGE, start_boost_charge, schema=START_BOOST_CHARGE_SCHEMA
    )
