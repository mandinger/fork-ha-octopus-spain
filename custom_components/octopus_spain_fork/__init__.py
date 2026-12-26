"""Balance Neto"""
from __future__ import annotations

import importlib
import logging

import voluptuous as vol

from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.device_registry import DeviceEntry

from .const import (
    ATTR_ACCOUNT,
    CONF_ACCOUNTS,
    CONF_APIKEY,
    CONF_EMAIL,
    CONF_PASSWORD,
    DOMAIN,
    SERVICE_DOWNLOAD_INVOICE,
    SERVICE_SET_CHARGE_PREFERENCES,
    SERVICE_START_BOOST_CHARGE,
)
from .actions import async_register_car_actions
from .coordinator import OctopusCoordinator, OctopusIntelligentCoordinator
from .runtime import OctopusSpainRuntimeData, OctopusSpainConfigEntry

_LOGGER = logging.getLogger(__name__)

PLATFORMS: list[Platform] = [
    Platform.BINARY_SENSOR,
    Platform.NUMBER,
    Platform.SELECT,
    Platform.SENSOR,
    Platform.SWITCH,
]

SERVICE_DOWNLOAD_INVOICE_SCHEMA = vol.Schema(
    {vol.Optional(ATTR_ACCOUNT): cv.string}
)


def _async_register_services(hass: HomeAssistant) -> None:
    if hass.services.has_service(DOMAIN, SERVICE_DOWNLOAD_INVOICE):
        return

    async def _handle_download_invoice(call: ServiceCall) -> None:
        requested = call.data.get(ATTR_ACCOUNT)
        matched = False
        for config_entry in hass.config_entries.async_loaded_entries(DOMAIN):
            coordinator = config_entry.runtime_data.coordinator
            for account in list(coordinator.data or {}):
                if requested and account != requested:
                    continue
                matched = True
                await coordinator.async_download_invoice(account)
        if not matched:
            _LOGGER.warning(
                "download_invoice: no account matched %s",
                requested or "<any>",
            )

    hass.services.async_register(
        DOMAIN,
        SERVICE_DOWNLOAD_INVOICE,
        _handle_download_invoice,
        schema=SERVICE_DOWNLOAD_INVOICE_SCHEMA,
    )


async def async_setup_entry(hass: HomeAssistant, entry: OctopusSpainConfigEntry) -> bool:
    entry_data = {**entry.data, **dict(entry.options)}
    coordinator = OctopusCoordinator(
        hass,
        email=entry_data.get(CONF_EMAIL),
        password=entry_data.get(CONF_PASSWORD),
        api_key=entry_data.get(CONF_APIKEY),
        selected_accounts=entry_data.get(CONF_ACCOUNTS),
    )
    intelligent = OctopusIntelligentCoordinator(
        hass, entry, coordinator.api, accounts=lambda: coordinator.data or {}
    )
    entry.runtime_data = OctopusSpainRuntimeData(coordinator=coordinator, intelligent=intelligent)

    # Ensure config/www/octopus_spain_fork exists: HA only serves /local/ when
    # config/www existed at startup, so create it as early as possible.
    await hass.async_add_executor_job(coordinator.pdf_manager.ensure_base_dir)

    await coordinator.async_config_entry_first_refresh()
    # Smart charging is optional: if it fails, the rest must still load.
    await intelligent.async_refresh()

    for platform in PLATFORMS:
        await hass.async_add_executor_job(importlib.import_module, f"{__name__}.{platform}")
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    _async_register_services(hass)
    async_register_car_actions(hass)

    entry.async_on_unload(entry.add_update_listener(_async_update_options))
    return True


async def async_unload_entry(
    hass: HomeAssistant, config_entry: OctopusSpainConfigEntry
) -> bool:
    """Unload a config entry."""
    unloaded = await hass.config_entries.async_unload_platforms(config_entry, PLATFORMS)
    if unloaded:
        remaining = [
            entry
            for entry in hass.config_entries.async_loaded_entries(DOMAIN)
            if entry.entry_id != config_entry.entry_id
        ]
        if not remaining:
            for service in (
                SERVICE_DOWNLOAD_INVOICE,
                SERVICE_SET_CHARGE_PREFERENCES,
                SERVICE_START_BOOST_CHARGE,
            ):
                hass.services.async_remove(DOMAIN, service)
    return unloaded


async def async_remove_config_entry_device(
    hass: HomeAssistant, config_entry: OctopusSpainConfigEntry, device_entry: DeviceEntry
) -> bool:
    """Let the user delete a car or an account that Octopus no longer returns."""
    data = config_entry.runtime_data
    known = {*data.intelligent.data, *(data.coordinator.data or {})}
    return not any(domain == DOMAIN and item in known for domain, item in device_entry.identifiers)


async def _async_update_options(
    hass: HomeAssistant, config_entry: OctopusSpainConfigEntry
) -> None:
    """Handle options update."""
    data = {**config_entry.data, **config_entry.options}
    if data != config_entry.data:
        # This calls the listener again, which then reloads. Doing both would reload twice.
        hass.config_entries.async_update_entry(config_entry, data=data)
        return
    await hass.config_entries.async_reload(config_entry.entry_id)
