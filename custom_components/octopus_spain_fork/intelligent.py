"""Entities for smart charging (Intelligent Octopus Go), one Home Assistant device per car."""
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from homeassistant.components.binary_sensor import (
    BinarySensorEntity,
    BinarySensorEntityDescription,
)
from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import PERCENTAGE, UnitOfEnergy, UnitOfPower
from homeassistant.core import callback
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util, slugify

from .const import DOMAIN
from .coordinator import CarData, OctopusIntelligentCoordinator
from .lib.charging import (
    CAN_SET_GOAL,
    CAN_START_BOOST,
    CAN_STOP_BOOST,
    SMART,
    STATUS_SCHEDULED,
    STATUS_SMART_CHARGING,
    STATUS_UNPLUGGED,
    STATUSES,
    ChargeSlot,
    GoalLimits,
    Reading,
    charger_status,
    current_or_next,
    pending,
)
from .runtime import OctopusSpainConfigEntry


def _local(moment: datetime | None) -> str | None:
    """Format a time for an attribute."""
    return dt_util.as_local(moment).isoformat() if moment else None


def _status(car: CarData, now: datetime) -> str | None:
    return charger_status(car.device, car.slots, now)


def _smart_charging(car: CarData, now: datetime) -> bool | None:
    status = _status(car, now)
    if status == STATUS_SCHEDULED and car.slots is None:
        # Octopus is in control, but without the plan we cannot tell if it charges now.
        return None
    return status == STATUS_SMART_CHARGING


def _charge(car: CarData, now: datetime) -> ChargeSlot | None:
    return current_or_next(car.slots, now)


def _charge_type(car: CarData, now: datetime) -> dict[str, Any] | None:
    charge = _charge(car, now)
    return {"type": charge.kind.lower()} if charge else None


def _planned_energy(car: CarData, now: datetime) -> float | None:
    if car.slots is None:
        return None
    slots = pending(car.slots, now)
    amounts = [slot.energy_kwh for slot in slots if slot.energy_kwh is not None]
    return round(sum(amounts), 2) if amounts or not slots else None


def _plan(car: CarData, now: datetime) -> dict[str, Any] | None:
    """Split the planned energy the way it is priced: a boost pays the home tariff."""
    if car.slots is None:
        return None
    slots = pending(car.slots, now)
    smart = [(slot.energy_kwh or 0, slot.solar_share) for slot in slots if slot.kind == SMART]
    return {
        "solar_hours_kwh": round(sum(energy * share for energy, share in smart), 2),
        "other_hours_kwh": round(sum(energy * (1 - share) for energy, share in smart), 2),
        "boost_kwh": round(sum(slot.energy_kwh or 0 for slot in slots if slot.kind != SMART), 2),
        "slots": [
            {
                "start": _local(slot.start),
                "end": _local(slot.end),
                "type": slot.kind.lower(),
                "kwh": None if slot.energy_kwh is None else round(slot.energy_kwh, 2),
            }
            for slot in slots
        ],
    }


def _charging_power(car: CarData, now: datetime) -> float | None:
    """Return the power, which is 0 when unplugged: the last reading stays there for hours."""
    if _status(car, now) == STATUS_UNPLUGGED:
        return 0.0
    return car.device.power.value if car.device.power else None


def can_set_goal(car: CarData) -> bool:
    """Tell whether the target and the ready-by time of a car can be changed."""
    device = car.device
    return CAN_SET_GOAL in device.capabilities and device.goal is not None and device.limits is not None


def can_boost(car: CarData) -> bool:
    """Tell whether a car can be told to charge now, and to stop."""
    return {CAN_START_BOOST, CAN_STOP_BOOST} <= car.device.capabilities


def _reported(reading: Reading | None) -> dict[str, Any] | None:
    return {"reported_at": _local(reading.at)} if reading else None


def _last_charge(car: CarData, _now: datetime) -> dict[str, Any] | None:
    charge = car.last_charge
    if charge is None:
        return None
    return {
        "start": _local(charge.start),
        "end": _local(charge.end),
        "type": charge.kind.lower() if charge.kind else None,
        "battery_added": charge.battery_added,
        "battery_level": charge.battery_level,
        "problems": [problem.lower() for problem in charge.problems],
    }


@dataclass(frozen=True, kw_only=True)
class CarDescription:
    """What an entity shows, computed from the car's data and the current time."""

    value_fn: Callable[[CarData, datetime], Any]
    attributes_fn: Callable[[CarData, datetime], dict[str, Any] | None] = lambda _car, _now: None
    exists_fn: Callable[[CarData], bool] = lambda _car: True


@dataclass(frozen=True, kw_only=True)
class CarSensorDescription(SensorEntityDescription, CarDescription):
    """A sensor of a car."""


@dataclass(frozen=True, kw_only=True)
class CarBinarySensorDescription(BinarySensorEntityDescription, CarDescription):
    """A binary sensor of a car."""


# pylint cannot see the fields that Home Assistant's description classes generate.
# pylint: disable=unexpected-keyword-arg
SENSORS = (
    CarSensorDescription(
        key="ev_status",
        icon="mdi:ev-station",
        device_class=SensorDeviceClass.ENUM,
        options=STATUSES,
        value_fn=_status,
        attributes_fn=lambda car, _now: {"octopus_state": car.device.state},
    ),
    CarSensorDescription(
        key="ev_charge_start",
        icon="mdi:clock-start",
        device_class=SensorDeviceClass.TIMESTAMP,
        value_fn=lambda car, now: charge.start if (charge := _charge(car, now)) else None,
        attributes_fn=_charge_type,
    ),
    CarSensorDescription(
        key="ev_charge_end",
        icon="mdi:clock-end",
        device_class=SensorDeviceClass.TIMESTAMP,
        value_fn=lambda car, now: charge.end if (charge := _charge(car, now)) else None,
        attributes_fn=_charge_type,
    ),
    CarSensorDescription(
        key="ev_planned_energy",
        icon="mdi:calendar-clock",
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        suggested_display_precision=1,
        value_fn=_planned_energy,
        attributes_fn=_plan,
    ),
    CarSensorDescription(
        key="ev_battery",
        device_class=SensorDeviceClass.BATTERY,
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=0,
        value_fn=lambda car, _now: car.device.battery.value if car.device.battery else None,
        attributes_fn=lambda car, _now: _reported(car.device.battery),
        exists_fn=lambda car: car.device.battery is not None,
    ),
    CarSensorDescription(
        key="ev_charging_power",
        icon="mdi:ev-plug-type2",
        device_class=SensorDeviceClass.POWER,
        native_unit_of_measurement=UnitOfPower.KILO_WATT,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
        value_fn=_charging_power,
        attributes_fn=lambda car, _now: _reported(car.device.power),
        exists_fn=lambda car: car.device.power is not None,
    ),
    CarSensorDescription(
        key="ev_last_charge",
        icon="mdi:history",
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        suggested_display_precision=1,
        value_fn=lambda car, _now: car.last_charge.energy_kwh if car.last_charge else None,
        attributes_fn=_last_charge,
    ),
)

BINARY_SENSORS = (
    CarBinarySensorDescription(
        key="ev_smart_charging",
        icon="mdi:ev-station",
        value_fn=_smart_charging,
    ),
)
# pylint: enable=unexpected-keyword-arg


class CarEntity(CoordinatorEntity[OctopusIntelligentCoordinator]):
    """Base of the entities of one car."""

    entity_description: CarDescription
    _attr_has_entity_name = True
    _unrecorded_attributes = frozenset({"slots"})

    def __init__(
        self,
        coordinator: OctopusIntelligentCoordinator,
        device_id: str,
        description: CarDescription,
    ) -> None:
        super().__init__(coordinator)
        car = coordinator.data[device_id]
        self._device_id = device_id
        self.entity_description = description
        self._attr_translation_key = description.key
        # The account comes last: the cleanup of deselected accounts looks for it there.
        self._attr_unique_id = f"{description.key}_{device_id}_{slugify(car.account)}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, device_id)},
            name=car.device.name,
            manufacturer=car.device.make,
            model=car.device.model,
        )

    @property
    def available(self) -> bool:
        """Whether the last refresh worked and still includes this car."""
        return super().available and self._device_id in self.coordinator.data

    def _compute(self, function: Callable[[CarData, datetime], Any]) -> Any:
        return function(self.coordinator.data[self._device_id], dt_util.utcnow())

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """Return the details behind the state."""
        return self._compute(self.entity_description.attributes_fn)


class CarGoalEntity(CarEntity):
    """Base of the controls that change the target or the ready-by time."""

    _last_limits: GoalLimits

    @property
    def available(self) -> bool:
        """Whether Octopus still returns a goal that can be changed."""
        return super().available and can_set_goal(self.coordinator.data[self._device_id])

    @property
    def _limits(self) -> GoalLimits:
        """Return what Octopus accepts. Home Assistant asks even when the car is gone."""
        car = self.coordinator.data.get(self._device_id)
        if car is not None and car.device.limits is not None:
            self._last_limits = car.device.limits
        return self._last_limits


class CarSensor(CarEntity, SensorEntity):
    """A sensor of a car."""

    @property
    def native_value(self) -> Any:
        """Return the state."""
        return self._compute(self.entity_description.value_fn)


class CarBinarySensor(CarEntity, BinarySensorEntity):
    """A binary sensor of a car."""

    @property
    def is_on(self) -> bool | None:
        """Return the state."""
        return self._compute(self.entity_description.value_fn)


@callback
def async_setup_car_entities(
    entry: OctopusSpainConfigEntry,
    async_add_entities: AddEntitiesCallback,
    descriptions: Iterable[CarDescription],
    entity_class: Callable[..., Entity],
    wanted: Callable[[str, CarData], bool] = lambda _device_id, _car: True,
) -> None:
    """Add the entities of every car, now and whenever a car or reading appears."""
    coordinator = entry.runtime_data.intelligent
    added: set[tuple[str, str]] = set()

    @callback
    def add_new() -> None:
        new = []
        for device_id, car in coordinator.data.items():
            for description in descriptions:
                key = (device_id, description.key)
                if key not in added and description.exists_fn(car) and wanted(device_id, car):
                    added.add(key)
                    new.append(entity_class(coordinator, device_id, description))
        if new:
            async_add_entities(new)

    add_new()
    # Also keeps the coordinator refreshing when there is no car yet.
    entry.async_on_unload(coordinator.async_add_listener(add_new))
