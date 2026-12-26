"""What a car can charge in the solar hours with the amps it is set to.

Octopus plans with the charger power given when the car was connected, and the API cannot
change it. A driver who changes the amps in the car needs the numbers for the real power.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
from functools import partial
from typing import Any

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
)
from homeassistant.const import PERCENTAGE, UnitOfElectricCurrent
from homeassistant.core import Event, EventStateChangedData, HomeAssistant, callback
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.util import dt as dt_util

from .const import (
    CONF_CAR,
    CONF_CAR_AMPS_ENTITY,
    CONF_CAR_ID,
    CONF_CAR_MAX_AMPS,
    CONF_CAR_PHASES,
    CONF_CAR_TARGET,
    CONF_CAR_VOLTAGE,
    DOMAIN,
)
from .coordinator import CarData, OctopusIntelligentCoordinator
from .intelligent import CarDescription, CarEntity, async_setup_car_entities
from .lib.charging import (
    STATUS_UNPLUGGED,
    SolarCharge,
    charger_status,
    solar_charge,
)
from .runtime import OctopusSpainConfigEntry

# Rounding and small voltage changes are not worth a warning.
_CLOSE_ENOUGH = 0.95


@dataclass(frozen=True, slots=True)
class CarSettings:
    """What the user chose in the options."""

    car_id: str
    amps_entity: str
    voltage: float
    phases: int
    max_amps: int
    target: float

    @classmethod
    def read(cls, options: Mapping[str, Any]) -> CarSettings | None:
        """Return the settings, or None when the estimate is not configured."""
        raw = options.get(CONF_CAR) or {}
        if not raw.get(CONF_CAR_AMPS_ENTITY):
            return None
        return cls(
            car_id=raw[CONF_CAR_ID],
            amps_entity=raw[CONF_CAR_AMPS_ENTITY],
            voltage=float(raw[CONF_CAR_VOLTAGE]),
            phases=int(raw[CONF_CAR_PHASES]),
            max_amps=int(raw[CONF_CAR_MAX_AMPS]),
            target=float(raw[CONF_CAR_TARGET]),
        )

    @property
    def kw_per_amp(self) -> float:
        """Power of each amp."""
        return self.voltage * self.phases / 1000


@dataclass(frozen=True, slots=True)
class Estimate:
    """The charge that the current amps allow, and the power Octopus plans with."""

    charge: SolarCharge
    power_kw: float | None
    octopus_kw: float | None
    plugged_in: bool

    @property
    def slower_than_planned(self) -> bool | None:
        """Whether Octopus will plan too little time."""
        if self.power_kw is None or self.octopus_kw is None:
            return None
        return self.plugged_in and self.power_kw < self.octopus_kw * _CLOSE_ENOUGH


@dataclass(frozen=True, kw_only=True)
class EstimateDescription(CarDescription):
    """What an entity shows, computed from the estimate."""

    value_fn: Callable[..., Any] = lambda *_: None
    estimate_fn: Callable[[Estimate], Any]
    details_fn: Callable[[Estimate], dict[str, Any] | None] = lambda _estimate: None


@dataclass(frozen=True, kw_only=True)
class EstimateSensorDescription(SensorEntityDescription, EstimateDescription):
    """A sensor of the estimate."""


@dataclass(frozen=True, kw_only=True)
class EstimateBinarySensorDescription(BinarySensorEntityDescription, EstimateDescription):
    """A binary sensor of the estimate."""


def _powers(estimate: Estimate) -> dict[str, Any]:
    power = estimate.power_kw
    return {"car_kw": None if power is None else round(power, 2), "octopus_kw": estimate.octopus_kw}


# pylint cannot see the fields that Home Assistant's description classes generate.
# pylint: disable=unexpected-keyword-arg
ESTIMATE_SENSORS = (
    EstimateSensorDescription(
        key="ev_estimated_end",
        icon="mdi:timer-check-outline",
        device_class=SensorDeviceClass.TIMESTAMP,
        estimate_fn=lambda estimate: estimate.charge.end,
        details_fn=lambda estimate: {"start": dt_util.as_local(estimate.charge.start).isoformat()},
    ),
    EstimateSensorDescription(
        key="ev_solar_battery",
        icon="mdi:battery-clock",
        native_unit_of_measurement=PERCENTAGE,
        suggested_display_precision=0,
        estimate_fn=lambda estimate: estimate.charge.level,
    ),
    EstimateSensorDescription(
        key="ev_recommended_amps",
        icon="mdi:current-ac",
        device_class=SensorDeviceClass.CURRENT,
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        suggested_display_precision=0,
        estimate_fn=lambda estimate: estimate.charge.amps,
        details_fn=lambda estimate: {"reaches_target": estimate.charge.enough},
    ),
)

ESTIMATE_BINARY_SENSORS = (
    EstimateBinarySensorDescription(
        key="ev_slow_charge",
        device_class=BinarySensorDeviceClass.PROBLEM,
        estimate_fn=lambda estimate: estimate.slower_than_planned,
        details_fn=_powers,
    ),
)
# pylint: enable=unexpected-keyword-arg


class EstimateEntity(CarEntity):
    """Base of the estimate's entities, which also follow the car's amps."""

    entity_description: EstimateDescription

    def __init__(
        self,
        coordinator: OctopusIntelligentCoordinator,
        device_id: str,
        description: EstimateDescription,
        settings: CarSettings,
    ) -> None:
        super().__init__(coordinator, device_id, description)
        self._settings = settings

    async def async_added_to_hass(self) -> None:
        """Update as soon as the driver changes the amps."""
        await super().async_added_to_hass()

        @callback
        def changed(_event: Event[EventStateChangedData]) -> None:
            self.async_write_ha_state()

        self.async_on_remove(async_track_state_change_event(self.hass, self._settings.amps_entity, changed))

    def _estimate(self) -> Estimate | None:
        """Work out the charge, or return None without a battery level."""
        car = self.coordinator.data[self._device_id]
        device, settings, now = car.device, self._settings, dt_util.utcnow()
        if device.battery is None or device.battery_kwh is None:
            return None
        state = self.hass.states.get(settings.amps_entity)
        try:
            amps = float(state.state) if state else None
        except ValueError:
            amps = None
        power = None if amps is None else amps * settings.kw_per_amp
        charge = solar_charge(
            level=device.battery.value,
            target=settings.target,
            battery_kwh=device.battery_kwh,
            power_kw=power,
            kw_per_amp=settings.kw_per_amp,
            max_amps=settings.max_amps,
            now=now,
        )
        plugged_in = charger_status(device, car.slots, now) != STATUS_UNPLUGGED
        return Estimate(charge, power, device.charger_kw, plugged_in)

    def _show(self, function: Callable[[Estimate], Any]) -> Any:
        estimate = self._estimate()
        return None if estimate is None else function(estimate)

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """Return the details behind the state."""
        return self._show(self.entity_description.details_fn)


class EstimateSensor(EstimateEntity, SensorEntity):
    """A sensor of the estimate."""

    @property
    def native_value(self) -> Any:
        """Return the state."""
        return self._show(self.entity_description.estimate_fn)


class EstimateBinarySensor(EstimateEntity, BinarySensorEntity):
    """A binary sensor of the estimate."""

    @property
    def is_on(self) -> bool | None:
        """Return the state."""
        return self._show(self.entity_description.estimate_fn)


def _known(car: CarData) -> bool:
    return car.device.battery is not None and car.device.battery_kwh is not None


@callback
def async_setup_estimate(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    async_add_entities: AddEntitiesCallback,
    descriptions: Iterable[EstimateDescription],
    entity_class: Callable[..., Entity],
    domain: str,
) -> None:
    """Add the entities of the car chosen in the options, and remove those of any other."""
    settings = CarSettings.read({**entry.data, **entry.options})
    registry = er.async_get(hass)
    prefixes = tuple(f"{description.key}_" for description in descriptions)
    for item in er.async_entries_for_config_entry(registry, entry.entry_id):
        if item.domain != domain or item.platform != DOMAIN or not item.unique_id.startswith(prefixes):
            continue
        if settings is None or settings.car_id not in item.unique_id:
            registry.async_remove(item.entity_id)
    if settings is not None:
        async_setup_car_entities(
            entry,
            async_add_entities,
            descriptions,
            partial(entity_class, settings=settings),
            wanted=lambda device_id, car: device_id == settings.car_id and _known(car),
        )
