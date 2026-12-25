from __future__ import annotations

from dataclasses import dataclass

from homeassistant.config_entries import ConfigEntry

from .coordinator import OctopusCoordinator, OctopusIntelligentCoordinator


@dataclass(slots=True)
class OctopusSpainRuntimeData:
    """Runtime data stored on the config entry."""

    coordinator: OctopusCoordinator
    intelligent: OctopusIntelligentCoordinator


OctopusSpainConfigEntry = ConfigEntry[OctopusSpainRuntimeData]
