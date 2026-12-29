import logging
import re
from inspect import isawaitable
from datetime import datetime, date, time, timedelta
from decimal import Decimal, InvalidOperation
from typing import Any, Mapping, Callable

from homeassistant.components.sensor import (
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
    SensorDeviceClass,
)
from homeassistant.const import (
    CURRENCY_EURO,
    EntityCategory,
    UnitOfEnergy,
    UnitOfPower,
)
try:
    from homeassistant.const import MATCH_ALL
except ImportError:  # pragma: no cover - older Home Assistant versions
    MATCH_ALL = None
from homeassistant.core import HomeAssistant, callback, valid_entity_id
from homeassistant.helpers.event import (
    async_track_point_in_utc_time,
    async_track_time_change,
)
from tariff_td import Tariff20TD
from homeassistant.helpers import device_registry as dr, entity_registry as er
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import StateType
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util
from homeassistant.util import slugify

from homeassistant.components.recorder import DOMAIN as RECORDER_DOMAIN, get_instance
from homeassistant.components.recorder.statistics import (
    async_add_external_statistics,
    get_last_statistics,
)
try:
    from homeassistant.components.recorder.statistics import async_import_statistics
except ImportError:  # pragma: no cover - older Home Assistant versions
    async_import_statistics = None
try:
    from homeassistant.components.recorder.statistics import STATISTIC_SUM
except ImportError:  # pragma: no cover - fallback if constant missing
    STATISTIC_SUM = "sum"
try:
    from homeassistant.components.recorder.statistics import async_update_statistics_metadata
except ImportError:  # pragma: no cover - older Home Assistant versions
    async_update_statistics_metadata = None
from .const import (
    CONSUMPTION_CATCHUP_DAYS,
    CONSUMPTION_IMPORT_DELAY_DAYS,
    DOMAIN,
    STAT_PREFIX_EXPORT,
    STATISTICS_BACKFILL_CHUNK_DAYS,
    STATISTICS_BACKFILL_DAYS,
)
from .coordinator import OctopusCoordinator
from .estimate import ESTIMATE_SENSORS, EstimateSensor, async_setup_estimate
from .intelligent import SENSORS as CAR_SENSORS, CarSensor, async_setup_car_entities
from .lib.tariffs import contracted_power, current_tariff
from .runtime import OctopusSpainConfigEntry

_LOGGER = logging.getLogger(__name__)

ENERGY_UNIT_CLASS = "energy"
PDF_URL_REFRESH_BUFFER = timedelta(minutes=5)


def _account_slug(account: str) -> str:
    """Return a stable slug for account-scoped entity IDs."""
    return slugify(account)


def _account_name(name: str, account: str) -> str:
    """Return a display name scoped to an Octopus account."""
    return f"{name} ({account})"


def _consumption_statistic_id(account: str) -> str:
    """Return the external recorder statistic_id used for imported history."""
    return f"{DOMAIN}:energy_consumption_{_account_slug(account)}"


def _consumption_unique_id(account: str) -> str:
    """Return the stable entity registry unique_id for the consumption sensor."""
    return f"energy_consumption_{_account_slug(account)}"


def _export_statistic_id(account: str) -> str:
    """Return the external recorder statistic_id for imported solar export."""
    return f"{DOMAIN}:{STAT_PREFIX_EXPORT}_{_account_slug(account)}"


def _export_unique_id(account: str) -> str:
    """Return the stable entity registry unique_id for the export sensor."""
    return f"{STAT_PREFIX_EXPORT}_{_account_slug(account)}"


def _legacy_consumption_unique_id(account: str) -> str:
    """Return the retired v2 unique_id that created a duplicate consumption entity."""
    return f"energy_consumption_v2_{_account_slug(account)}"


def _remove_legacy_consumption_entities(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    accounts: list[str],
) -> None:
    """Remove duplicate v2 consumption entities from the entity registry."""
    registry = er.async_get(hass)
    legacy_unique_ids = {
        _legacy_consumption_unique_id(account) for account in accounts
    }
    entries_for_config_entry = getattr(er, "async_entries_for_config_entry", None)
    if entries_for_config_entry is not None:
        entries = entries_for_config_entry(registry, entry.entry_id)
    else:  # pragma: no cover - compatibility with older Home Assistant versions
        entries = [
            entity_entry
            for entity_entry in registry.entities.values()
            if entity_entry.config_entry_id == entry.entry_id
        ]

    for entity_entry in entries:
        if (
            entity_entry.domain == "sensor"
            and entity_entry.unique_id in legacy_unique_ids
        ):
            registry.async_remove(entity_entry.entity_id)
            _LOGGER.info(
                "Removed duplicate legacy consumption entity %s (%s)",
                entity_entry.entity_id,
                entity_entry.unique_id,
            )


def _config_entry_entities(
    registry: er.EntityRegistry,
    entry: OctopusSpainConfigEntry,
) -> list[Any]:
    """Return this config entry's entity-registry entries (version-tolerant)."""
    entries_for_config_entry = getattr(er, "async_entries_for_config_entry", None)
    if entries_for_config_entry is not None:
        return entries_for_config_entry(registry, entry.entry_id)
    # pragma: no cover - compatibility with older Home Assistant versions
    return [
        entity_entry
        for entity_entry in registry.entities.values()
        if entity_entry.config_entry_id == entry.entry_id
    ]


def _account_for_unique_id(unique_id: str, slug_by_account: dict[str, str]) -> str | None:
    """Map an account-scoped unique_id back to its account.

    Every unique_id ends with ``_{account_slug}``. Slugs can themselves contain
    underscores (e.g. ``a_1234abcd``), so a shorter account's slug can be a
    suffix of a longer account's unique_id. Pick the longest matching slug to
    resolve that ambiguity.
    """
    best_account: str | None = None
    best_len = -1
    for account, slug in slug_by_account.items():
        if (unique_id == slug or unique_id.endswith(f"_{slug}")) and len(slug) > best_len:
            best_len = len(slug)
            best_account = account
    return best_account


def _remove_deselected_account_entities(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    all_accounts: list[str],
    kept_accounts: list[str],
) -> None:
    """Remove registry entities for accounts the user deselected.

    Only the entities are removed; imported long-term statistics (keyed by
    statistic_id in the recorder, not the entity registry) are left intact so
    energy history survives if the account is later re-selected.
    """
    kept = set(kept_accounts)
    deselected = {account for account in all_accounts if account not in kept}
    if not deselected:
        return

    registry = er.async_get(hass)
    slug_by_account = {account: _account_slug(account) for account in all_accounts}
    for entity_entry in _config_entry_entities(registry, entry):
        account = _account_for_unique_id(entity_entry.unique_id, slug_by_account)
        if account in deselected:
            registry.async_remove(entity_entry.entity_id)
            _LOGGER.info(
                "Removed entity %s (%s) for deselected account %s",
                entity_entry.entity_id,
                entity_entry.unique_id,
                account,
            )
    devices = dr.async_get(hass)
    for device in dr.async_entries_for_config_entry(devices, entry.entry_id):
        if any(domain == DOMAIN and item in deselected for domain, item in device.identifiers):
            devices.async_update_device(device.id, remove_config_entry_id=entry.entry_id)


def _street_and_number(address: str | None) -> str:
    """Shorten "CL Mayor, 5, PS. 1, 28001, Madrid" to "CL Mayor, 5"."""
    parts = [" ".join(part.split()) for part in (address or "").split(",")]
    # The number may come after a comma. Five digits are a postcode.
    if len(parts) > 1 and re.match(r"(\d{1,4}(?!\d)|s/?n\b)", parts[1], re.IGNORECASE):
        return ", ".join(parts[:2])
    return parts[0]


def _account_device(account: str, contract: Mapping[str, Any] | None) -> DeviceInfo:
    """Return the device that groups an account's entities, named after its number and street."""
    address = _street_and_number((contract or {}).get("address"))
    return DeviceInfo(
        identifiers={(DOMAIN, account)},
        name=f"{account} · {address}" if address else account,
        manufacturer="Octopus Energy",
        entry_type=DeviceEntryType.SERVICE,
    )


def _group_in_device(
    sensors: list[SensorEntity], account: str, contract: Mapping[str, Any] | None
) -> None:
    """Put an account's sensors in its device.

    Home Assistant shows the device's name before theirs, so theirs no longer need the
    account. Entity ids are set to what they always were: otherwise new ones would
    contain the device's name, and with it the address.
    """
    device = _account_device(account, contract)
    for sensor in sensors:
        name = sensor._attr_name
        sensor.entity_id = f"sensor.{slugify(name)}"
        sensor._attr_name = name.replace(f" ({account})", "")
        sensor._attr_has_entity_name = True
        sensor._attr_device_info = device


def _coerce_date(raw: Any) -> date | None:
    """Coerce an API value (date/datetime/ISO string) into a date."""
    if isinstance(raw, datetime):
        return raw.date()
    if isinstance(raw, date):
        return raw
    if isinstance(raw, str):
        try:
            return date.fromisoformat(raw)
        except ValueError:
            parsed = dt_util.parse_datetime(raw)
            if parsed is not None:
                return dt_util.as_local(parsed).date()
    return None


def _parse_invoice_pdf_expiry(invoice: Mapping[str, Any]) -> datetime | None:
    """Return the parsed PDF URL expiration timestamp in UTC."""
    raw_value = invoice.get("pdf_expires_at")
    if not raw_value:
        return None

    parsed = dt_util.parse_datetime(str(raw_value))
    if parsed is None:
        return None
    return dt_util.as_utc(parsed)


def _invoice_pdf_status(invoice: Mapping[str, Any]) -> tuple[datetime | None, bool]:
    """Return the PDF expiry and whether the current URL is expired."""
    expires_at = _parse_invoice_pdf_expiry(invoice)
    if expires_at is None:
        return None, False
    return expires_at, expires_at <= dt_util.utcnow()


async def async_setup_entry(
    hass: HomeAssistant,
    entry: OctopusSpainConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator = entry.runtime_data.coordinator

    sensors = []
    accounts = list(coordinator.data)
    _remove_legacy_consumption_entities(hass, entry, accounts)
    # Drop entities for accounts the user deselected (in the initial flow or
    # later via Options), keeping only the accounts that survived filtering.
    _remove_deselected_account_entities(hass, entry, coordinator.all_accounts, accounts)
    single_account = len(accounts) == 1
    # The holiday calendar loads its modules on first use, which must not block the event loop.
    await hass.async_add_executor_job(lambda: Tariff20TD(p1=0, p2=0, p3=0))
    for account in accounts:
        first_of_account = len(sensors)
        # Wallets
        sensors.append(
            OctopusWallet(account, "solar_wallet", "Solar Wallet", coordinator, single_account)
        )
        sensors.append(
            OctopusWallet(
                account, "octopus_credit", "Octopus Credit", coordinator, single_account
            )
        )
        # Aggregate invoice entity (back-compat)
        sensors.append(OctopusInvoice(account, coordinator, single_account))
        consumption_sensor = OctopusConsumptionStatisticsSensor(
            account, coordinator, single_account
        )
        sensors.append(consumption_sensor)

        # Solar export statistics: only for accounts with a Solar Wallet, so
        # non-solar users get no entity and no GENERATION queries at all.
        if (coordinator.data.get(account) or {}).get("has_solar_wallet"):
            sensors.append(
                OctopusExportStatisticsSensor(account, coordinator, single_account)
            )

        # Individual Last Invoice fields
        name_prefix = _account_name("Factura", account)
        # Monetary fields (euros)
        sensors.extend(
            [
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="invoiced_amount",
                    name=f"{name_prefix}: Importe facturado",
                    icon="mdi:cash",
                    unit=CURRENCY_EURO,
                    is_numeric=True,
                ),
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="gross_total",
                    name=f"{name_prefix}: Total bruto",
                    icon="mdi:scale-balance",
                    unit=CURRENCY_EURO,
                    is_numeric=True,
                ),
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="net_total",
                    name=f"{name_prefix}: Total neto",
                    icon="mdi:scale-balance",
                    unit=CURRENCY_EURO,
                    is_numeric=True,
                ),
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="tax_total",
                    name=f"{name_prefix}: Impuestos",
                    icon="mdi:percent",
                    unit=CURRENCY_EURO,
                    is_numeric=True,
                ),
            ]
        )
        # Dates
        sensors.extend(
            [
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="issued",
                    name=f"{name_prefix}: Emitida",
                    icon="mdi:calendar-month",
                    device_class=SensorDeviceClass.DATE,
                ),
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="earliest_charge_at",
                    name=f"{name_prefix}: Inicio cargos",
                    icon="mdi:calendar-start",
                    device_class=SensorDeviceClass.DATE,
                ),
            ]
        )
        # PDF URL and ID
        sensors.extend(
            [
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="pdf",
                    name=f"{name_prefix}: PDF",
                    icon="mdi:file-pdf-box",
                ),
                OctopusInvoiceFieldSensor(
                    account,
                    coordinator,
                    field="id",
                    name=f"{name_prefix}: ID",
                    icon="mdi:identifier",
                ),
            ]
        )

        # Contract / tariff sensors (unavailable until contract data arrives)
        account_data = coordinator.data.get(account) or {}
        sensors.extend(
            _contract_sensors(account, coordinator, account_data.get("contract"))
        )

        # Current 2.0TD-period price; only when the tariff has P1/P2/P3 prices.
        if _tariff_period_prices(account_data.get("contract")):
            sensors.append(OctopusCurrentPrice(account, coordinator))

        # kWh total of the most recent day with hourly data.
        sensors.append(OctopusLastDayConsumption(account, coordinator))

        # Billing cycle and payment forecast
        sensors.extend(_billing_sensors(account, coordinator))
        sensors.extend(_insight_sensors(account, coordinator, account_data.get("contract")))
        _group_in_device(sensors[first_of_account:], account, account_data.get("contract"))
    async_add_entities(sensors)
    async_setup_car_entities(entry, async_add_entities, CAR_SENSORS, CarSensor)
    async_setup_estimate(hass, entry, async_add_entities, ESTIMATE_SENSORS, EstimateSensor, "sensor")


class OctopusWallet(CoordinatorEntity[OctopusCoordinator], SensorEntity):

    def __init__(
        self,
        account: str,
        key: str,
        name: str,
        coordinator: OctopusCoordinator,
        single: bool,
    ) -> None:
        super().__init__(coordinator=coordinator)
        self._state = None
        self._key = key
        self._account = account
        safe_account = _account_slug(account)
        self._attrs: Mapping[str, Any] = {}
        self._attr_name = _account_name(name, account)
        self._attr_entity_id = f"sensor.octopus_{key}_{safe_account}"
        self._attr_unique_id = f"{key}_{safe_account}"
        self.entity_description = SensorEntityDescription(
            key=f"{key}_{safe_account}",
            icon="mdi:piggy-bank-outline",
            native_unit_of_measurement=CURRENCY_EURO,
            state_class=SensorStateClass.MEASUREMENT
        )

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._handle_coordinator_update()

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        self._state = self.coordinator.data[self._account].get(self._key)
        self.async_write_ha_state()

    @property
    def native_value(self) -> StateType:
        return self._state


class _InvoiceRefreshMixin(CoordinatorEntity[OctopusCoordinator]):
    """Shared helpers for invoice entities with expiring PDF URLs."""

    _account: str
    _pdf_refresh_requested: bool
    _pdf_expiry_listener: Callable[[], None] | None

    def _cancel_pdf_expiry_listener(self) -> None:
        if self._pdf_expiry_listener is None:
            return
        self._pdf_expiry_listener()
        self._pdf_expiry_listener = None

    def _schedule_pdf_expiry_checkpoint(
        self, invoice: Mapping[str, Any], prefix: str
    ) -> None:
        pdf_url = invoice.get("pdf")
        expires_at = _parse_invoice_pdf_expiry(invoice)
        if not pdf_url or expires_at is None:
            self._cancel_pdf_expiry_listener()
            return

        now = dt_util.utcnow()
        refresh_at = expires_at - PDF_URL_REFRESH_BUFFER
        checkpoint_at: datetime | None = None
        if now < refresh_at:
            checkpoint_at = refresh_at
        elif now < expires_at:
            checkpoint_at = expires_at

        self._cancel_pdf_expiry_listener()
        if checkpoint_at is None:
            return

        @callback
        def _async_pdf_expiry_checkpoint(_: datetime) -> None:
            self._pdf_expiry_listener = None
            _LOGGER.debug(
                "%s: PDF URL checkpoint reached at %s",
                prefix,
                checkpoint_at.isoformat(),
            )
            self._handle_coordinator_update()

        self._pdf_expiry_listener = async_track_point_in_utc_time(
            self.hass,
            _async_pdf_expiry_checkpoint,
            checkpoint_at,
        )

    def _maybe_refresh_invoice_pdf(self, invoice: Mapping[str, Any], prefix: str) -> None:
        pdf_url = invoice.get("pdf")
        expires_at = _parse_invoice_pdf_expiry(invoice)
        if not pdf_url or expires_at is None:
            return
        if expires_at > dt_util.utcnow() + PDF_URL_REFRESH_BUFFER:
            self._pdf_refresh_requested = False
            return
        if self._pdf_refresh_requested:
            return

        self._pdf_refresh_requested = True
        _LOGGER.debug(
            "%s: PDF URL expires at %s, requesting an invoice refresh",
            prefix,
            expires_at.isoformat(),
        )
        self.hass.async_create_task(self._async_refresh_invoice_pdf())

    async def _async_refresh_invoice_pdf(self) -> None:
        try:
            await self.coordinator.async_refresh_account_invoice(self._account)
        finally:
            self._pdf_refresh_requested = False

    async def async_update(self) -> None:
        """Allow manual entity refresh to fetch a fresh signed PDF URL."""
        await self.coordinator.async_refresh_account_invoice(self._account)

    async def async_will_remove_from_hass(self) -> None:
        self._cancel_pdf_expiry_listener()
        await super().async_will_remove_from_hass()


class OctopusInvoice(_InvoiceRefreshMixin, SensorEntity):

    def __init__(self, account: str, coordinator: OctopusCoordinator, single: bool) -> None:
        super().__init__(coordinator=coordinator)
        self._state = None
        self._account = account
        self._pdf_refresh_requested = False
        self._pdf_expiry_listener = None
        safe_account = _account_slug(account)
        self._attrs: Mapping[str, Any] = {}
        self._attr_name = _account_name("Última Factura Octopus", account)
        self._attr_entity_id = f"sensor.octopus_last_invoice_{safe_account}"
        self._attr_unique_id = f"last_invoice_{safe_account}"
        self.entity_description = SensorEntityDescription(
            key=f"last_invoice_{safe_account}",
            icon="mdi:currency-eur",
            native_unit_of_measurement=CURRENCY_EURO,
            state_class=SensorStateClass.MEASUREMENT
        )

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._handle_coordinator_update()

    @callback
    def _handle_coordinator_update(self) -> None:
        """Handle updated data from the coordinator."""
        prefix = f"OctopusInvoice[{self._account}]"
        try:
            account_data = self.coordinator.data.get(self._account)
            if not account_data:
                _LOGGER.debug("%s: no account data available yet", prefix)
                self._state = None
                self._attrs = {}
                self._cancel_pdf_expiry_listener()
                self.async_write_ha_state()
                return

            inv = account_data.get('last_invoice')
            if not inv:
                _LOGGER.debug("%s: 'last_invoice' not present in coordinator data", prefix)
                self._state = None
                self._attrs = {}
                self._cancel_pdf_expiry_listener()
                self.async_write_ha_state()
                return

            self._schedule_pdf_expiry_checkpoint(inv, prefix)
            self._maybe_refresh_invoice_pdf(inv, prefix)
            pdf_expires_at, pdf_is_expired = _invoice_pdf_status(inv)

            # Determine the best amount field to use for state
            amount = (
                inv.get('amount')
                if inv.get('amount') is not None
                else inv.get('invoiced_amount')
                if inv.get('invoiced_amount') is not None
                else inv.get('gross_total')
            )
            # Coerce to float when possible; leave as None if missing
            try:
                self._state = float(amount) if amount is not None else None
            except (TypeError, ValueError):
                _LOGGER.debug("%s: invalid amount value on invoice: %s", prefix, amount)
                self._state = None

            # Attributes: ensure they are JSON-serializable (strings)
            def _to_str(v: Any) -> Any:
                if v is None:
                    return None
                return v.isoformat() if hasattr(v, 'isoformat') else str(v)

            self._attrs = {
                # Legacy fields if still present
                'Inicio': _to_str(inv.get('start')),
                'Fin': _to_str(inv.get('end')),
                # New API fields
                'Emitida': _to_str(inv.get('issued')),
                'Inicio cargos': _to_str(inv.get('earliest_charge_at')),
                'Total bruto': inv.get('gross_total'),
                'Total neto': inv.get('net_total'),
                'Impuestos': inv.get('tax_total'),
                'Importe facturado': inv.get('invoiced_amount'),
                'ID': inv.get('id'),
                'PDF': inv.get('pdf'),
                'PDF caduca': pdf_expires_at.isoformat() if pdf_expires_at else None,
                'PDF expirada': pdf_is_expired,
                # Durable local copy (does not expire, see invoice_pdf.py)
                'PDF local': inv.get('local_url'),
                'PDF local path': inv.get('local_path'),
            }

            _LOGGER.debug(
                "%s: updated invoice state amount=%s attrs=%s",
                prefix,
                self._state,
                self._attrs,
            )
            self.async_write_ha_state()
        except Exception as err:  # pragma: no cover - defensive guard
            _LOGGER.exception("%s: error processing invoice update: %s", prefix, err)

    @property
    def native_value(self) -> StateType:
        return self._state

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        return self._attrs


class OctopusInvoiceFieldSensor(_InvoiceRefreshMixin, SensorEntity):
    """Expose individual fields from last_invoice as separate sensors."""

    def __init__(
        self,
        account: str,
        coordinator: OctopusCoordinator,
        field: str,
        name: str,
        icon: str | None = None,
        unit: str | None = None,
        device_class: SensorDeviceClass | None = None,
        is_numeric: bool = False,
    ) -> None:
        super().__init__(coordinator=coordinator)
        self._state: StateType = None
        self._account = account
        self._pdf_refresh_requested = False
        self._pdf_expiry_listener = None
        self._field = field
        safe_account = _account_slug(account)
        safe_field = slugify(field)
        self._attrs: Mapping[str, Any] = {}
        self._attr_name = name
        self._attr_entity_id = f"sensor.octopus_last_invoice_{safe_field}_{safe_account}"
        self._attr_unique_id = f"last_invoice_{safe_field}_{safe_account}"
        desc_kwargs: dict[str, Any] = {
            "key": f"last_invoice_{safe_field}_{safe_account}",
        }
        if icon:
            desc_kwargs["icon"] = icon
        if unit:
            desc_kwargs["native_unit_of_measurement"] = unit
        if device_class is not None:
            desc_kwargs["device_class"] = device_class
        # Only set MEASUREMENT for numeric monetary values
        if is_numeric:
            desc_kwargs["state_class"] = SensorStateClass.MEASUREMENT
        self.entity_description = SensorEntityDescription(**desc_kwargs)
        self._is_numeric = is_numeric

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._handle_coordinator_update()

    @callback
    def _handle_coordinator_update(self) -> None:
        prefix = f"OctopusInvoiceField[{self._account}:{self._field}]"
        try:
            account_data = self.coordinator.data.get(self._account)
            if not account_data:
                _LOGGER.debug("%s: no account data available yet", prefix)
                self._state = None
                self._attrs = {}
                self._cancel_pdf_expiry_listener()
                self.async_write_ha_state()
                return

            inv = account_data.get("last_invoice") or {}
            if self._field == "pdf":
                self._schedule_pdf_expiry_checkpoint(inv, prefix)
                self._maybe_refresh_invoice_pdf(inv, prefix)
            raw = inv.get(self._field)
            # Handle date device class: needs date/datetime, not string
            if (
                getattr(self.entity_description, "device_class", None)
                == SensorDeviceClass.DATE
            ):
                self._state = _coerce_date(raw)
            elif self._is_numeric and raw is not None:
                try:
                    self._state = float(raw)
                except (TypeError, ValueError):
                    _LOGGER.debug("%s: invalid numeric value: %s", prefix, raw)
                    self._state = None
            else:
                # Non-numeric/text fields. Special-case long PDF URLs (state limit 255)
                if self._field == "pdf":
                    url = str(raw) if raw is not None else None
                    expires_at, is_expired = _invoice_pdf_status(inv)
                    local_url = inv.get("local_url")
                    self._attrs = {
                        "url": url,
                        "expires_at": expires_at.isoformat() if expires_at else None,
                        "is_expired": is_expired,
                        # Durable local copy (does not expire)
                        "local_url": local_url,
                        "local_path": inv.get("local_path"),
                    } if (url or local_url) else {}
                    # keep state short and indicative; a local copy never expires
                    if local_url:
                        self._state = "downloaded"
                    else:
                        self._state = "expired" if is_expired else "available" if url else None
                else:
                    self._state = raw if raw is not None else None

            _LOGGER.debug("%s: state=%s", prefix, self._state)
            self.async_write_ha_state()
        except Exception as err:  # pragma: no cover - defensive guard
            _LOGGER.exception("%s: error updating field sensor: %s", prefix, err)

    @property
    def native_value(self) -> StateType:
        return self._state

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        return self._attrs


class OctopusAccountFieldSensor(CoordinatorEntity[OctopusCoordinator], SensorEntity):
    """Generic sensor over an account-level payload (contract/billing/forecast).

    The payload dict lives at coordinator.data[account][source_key] and may be
    None when the API could not provide it; the sensor then reports
    unavailable instead of a bogus state.
    """

    def __init__(
        self,
        account: str,
        coordinator: OctopusCoordinator,
        *,
        source_key: str,
        key: str,
        name: str,
        value_fn: Callable[[Mapping[str, Any]], Any],
        attrs_fn: Callable[[Mapping[str, Any]], dict[str, Any]] | None = None,
        unit_fn: Callable[[Mapping[str, Any]], str | None] | None = None,
        icon: str | None = None,
        unit: str | None = None,
        device_class: SensorDeviceClass | None = None,
        state_class: SensorStateClass | None = None,
        entity_category: EntityCategory | None = None,
    ) -> None:
        super().__init__(coordinator=coordinator)
        self._account = account
        self._source_key = source_key
        self._key = key
        self._value_fn = value_fn
        self._attrs_fn = attrs_fn
        self._unit_fn = unit_fn
        self._state: StateType = None
        self._attrs: Mapping[str, Any] = {}
        safe_account = _account_slug(account)
        self._attr_name = _account_name(name, account)
        self._attr_entity_id = f"sensor.octopus_{key}_{safe_account}"
        self._attr_unique_id = f"{key}_{safe_account}"
        if icon:
            self._attr_icon = icon
        if unit:
            self._attr_native_unit_of_measurement = unit
        if device_class is not None:
            self._attr_device_class = device_class
        if state_class is not None:
            self._attr_state_class = state_class
        if entity_category is not None:
            self._attr_entity_category = entity_category

    def _source(self) -> Mapping[str, Any] | None:
        account_data = self.coordinator.data.get(self._account) or {}
        source = account_data.get(self._source_key)
        return source if isinstance(source, Mapping) else None

    @property
    def available(self) -> bool:
        return super().available and self._source() is not None

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._handle_coordinator_update()

    @callback
    def _handle_coordinator_update(self) -> None:
        prefix = f"OctopusAccountField[{self._account}:{self._key}]"
        try:
            source = self._source()
            if source is None:
                self._state = None
                self._attrs = {}
                self.async_write_ha_state()
                return

            self._state = self._value_fn(source)
            self._attrs = self._attrs_fn(source) if self._attrs_fn else {}
            if self._unit_fn is not None:
                unit = self._unit_fn(source)
                if unit:
                    self._attr_native_unit_of_measurement = unit
            _LOGGER.debug("%s: state=%s", prefix, self._state)
            self.async_write_ha_state()
        except Exception as err:  # pragma: no cover - defensive guard
            _LOGGER.exception("%s: error updating account field sensor: %s", prefix, err)

    @property
    def native_value(self) -> StateType:
        return self._state

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        return self._attrs


def _first(values: Any) -> float | None:
    """Return the first element of a list-like price/power array."""
    if isinstance(values, (list, tuple)) and values:
        return values[0]
    return None


def _second(values: Any) -> float | None:
    """Return the second element of a list-like price/power array."""
    if isinstance(values, (list, tuple)) and len(values) > 1:
        return values[1]
    return None


def _nth(values: Any, index: int) -> float | None:
    """Return the n-th element of a list-like price/power array."""
    if isinstance(values, (list, tuple)) and len(values) > index:
        return values[index]
    return None


# 2.0TD access-tariff periods in the order Kraken returns price arrays.
TARIFF_PERIOD_INDEX = {"P1": 0, "P2": 1, "P3": 2}
TARIFF_PERIOD_NAMES = [("P1", "Punta"), ("P2", "Llano"), ("P3", "Valle")]


def _last_day_consumption(rows: Any) -> tuple[float, date] | None:
    """Total kWh of the most recent local day present in hourly measurement rows.

    Rows are the lib's measurement dicts ({value, unit, startAt, endAt}).
    Returns (total_kwh, day) or None when nothing is parseable.
    """
    if not isinstance(rows, list):
        return None
    totals_by_day: dict[date, float] = {}
    for row in rows:
        if not isinstance(row, Mapping):
            continue
        start_at = row.get("startAt")
        if not isinstance(start_at, str):
            continue
        parsed = dt_util.parse_datetime(start_at)
        if parsed is None:
            continue
        try:
            value = float(row.get("value"))
        except (TypeError, ValueError):
            continue
        if value < 0:
            continue
        day = dt_util.as_local(dt_util.as_utc(parsed)).date()
        totals_by_day[day] = totals_by_day.get(day, 0.0) + value
    if not totals_by_day:
        return None
    last_day = max(totals_by_day)
    return round(totals_by_day[last_day], 3), last_day


def _tariff_period_prices(contract: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """Return the P1/P2/P3 price arrays from contract data, or None.

    Prefers prices with taxes (what the user actually pays); falls back to the
    plain variable term. Only 3-period (2.0TD) tariffs are supported.
    """
    if not isinstance(contract, Mapping):
        return None
    prices = contract.get("prices") or {}
    with_taxes = prices.get("variable_term_with_taxes")
    without_taxes = prices.get("variable_term")
    if not (isinstance(with_taxes, (list, tuple)) and len(with_taxes) == 3):
        with_taxes = None
    if not (isinstance(without_taxes, (list, tuple)) and len(without_taxes) == 3):
        without_taxes = None
    effective = with_taxes if with_taxes is not None else without_taxes
    if effective is None:
        return None
    return {
        "effective": list(effective),
        "with_taxes": list(with_taxes) if with_taxes is not None else None,
        "without_taxes": list(without_taxes) if without_taxes is not None else None,
    }


def _contract_sensors(
    account: str, coordinator: OctopusCoordinator, contract: Mapping[str, Any] | None
) -> list[OctopusAccountFieldSensor]:
    """Build the tariff/contract sensors for one account."""

    def prices(c: Mapping[str, Any]) -> Mapping[str, Any]:
        return c.get("prices") or {}

    sensors = [
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="contract",
            key="tariff",
            name="Tarifa",
            icon="mdi:tag-text",
            value_fn=lambda c: c.get("product_display_name"),
            attrs_fn=lambda c: {
                "code": c.get("product_code"),
                "full_name": c.get("product_full_name"),
                "valid_from": c.get("valid_from"),
                "valid_to": c.get("valid_to"),
                "cups": c.get("cups"),
                "status": c.get("status"),
                "supplier_change_in_progress": c.get("supplier_change_in_progress"),
            },
        ),
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="contract",
            key="energy_price",
            name="Precio Energía",
            icon="mdi:currency-eur",
            unit=f"{CURRENCY_EURO}/kWh",
            state_class=SensorStateClass.MEASUREMENT,
            value_fn=lambda c: (
                _first(prices(c).get("variable_term_with_taxes"))
                if _first(prices(c).get("variable_term_with_taxes")) is not None
                else _first(prices(c).get("variable_term"))
            ),
            attrs_fn=lambda c: {
                "variable_term": prices(c).get("variable_term"),
                "variable_term_with_taxes": prices(c).get("variable_term_with_taxes"),
                "units": prices(c).get("variable_term_units"),
                "margin_term": prices(c).get("margin_term"),
            },
        ),
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="contract",
            key="power_price",
            name="Precio Potencia",
            icon="mdi:transmission-tower",
            unit=f"{CURRENCY_EURO}/kW/día",
            unit_fn=lambda c: prices(c).get("fixed_term_units"),
            state_class=SensorStateClass.MEASUREMENT,
            value_fn=lambda c: (
                _first(prices(c).get("fixed_term_with_taxes"))
                if _first(prices(c).get("fixed_term_with_taxes")) is not None
                else _first(prices(c).get("fixed_term"))
            ),
            attrs_fn=lambda c: {
                "fixed_term": prices(c).get("fixed_term"),
                "fixed_term_with_taxes": prices(c).get("fixed_term_with_taxes"),
                "units": prices(c).get("fixed_term_units"),
                "daily_fee": prices(c).get("daily_fee"),
                "daily_fee_with_taxes": prices(c).get("daily_fee_with_taxes"),
            },
        ),
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="contract",
            key="contracted_power",
            name="Potencia Contratada",
            icon="mdi:flash",
            unit=UnitOfPower.KILO_WATT,
            device_class=SensorDeviceClass.POWER,
            value_fn=lambda c: _first(c.get("contracted_power")),
            attrs_fn=lambda c: {
                "p1": _first(c.get("contracted_power")),
                "p2": _second(c.get("contracted_power")),
                "all_periods": c.get("contracted_power"),
            },
        ),
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="contract",
            key="cups",
            name="CUPS",
            icon="mdi:meter-electric",
            entity_category=EntityCategory.DIAGNOSTIC,
            value_fn=lambda c: c.get("cups"),
            attrs_fn=lambda c: {
                "status": c.get("status"),
                "self_consumption": c.get("self_consumption"),
            },
        ),
    ]

    # Per-period price sensors (2.0TD): only when the tariff exposes the three
    # P1/P2/P3 values, otherwise flat tariffs would get bogus entities.
    if _tariff_period_prices(contract):
        for period, period_name in TARIFF_PERIOD_NAMES:
            index = TARIFF_PERIOD_INDEX[period]
            sensors.append(
                OctopusAccountFieldSensor(
                    account,
                    coordinator,
                    source_key="contract",
                    key=f"{period.lower()}_price",
                    name=f"Precio {period_name}",
                    icon="mdi:transmission-tower",
                    unit=f"{CURRENCY_EURO}/kWh",
                    state_class=SensorStateClass.MEASUREMENT,
                    value_fn=lambda c, i=index: (
                        _nth(prices(c).get("variable_term_with_taxes"), i)
                        if _nth(prices(c).get("variable_term_with_taxes"), i) is not None
                        else _nth(prices(c).get("variable_term"), i)
                    ),
                    attrs_fn=lambda c, i=index, p=period: {
                        "period": p,
                        "without_taxes": _nth(prices(c).get("variable_term"), i),
                        "with_taxes": _nth(prices(c).get("variable_term_with_taxes"), i),
                    },
                )
            )

    # Only surface a surplus price entity when the account can have one,
    # otherwise non-solar users get a permanently unknown sensor.
    has_surplus = bool(contract and (contract.get("prices") or {}).get("surplus_rate") is not None)
    if has_surplus:
        sensors.append(
            OctopusAccountFieldSensor(
                account,
                coordinator,
                source_key="contract",
                key="surplus_price",
                name="Precio Excedentes",
                icon="mdi:solar-power",
                unit=f"{CURRENCY_EURO}/kWh",
                unit_fn=lambda c: prices(c).get("surplus_rate_units"),
                state_class=SensorStateClass.MEASUREMENT,
                value_fn=lambda c: prices(c).get("surplus_rate"),
            )
        )
    return sensors


def _days_until(day: date | None) -> int | None:
    return (day - dt_util.now().date()).days if day else None


def _insight_sensors(
    account: str, coordinator: OctopusCoordinator, contract: Mapping[str, Any] | None
) -> list[OctopusAccountFieldSensor]:
    """Build the sensors about invoices, and with a contract those about it and its usage."""

    def sensor(source_key: str, key: str, name: str, icon: str, value_fn, **options) -> OctopusAccountFieldSensor:
        return OctopusAccountFieldSensor(
            account, coordinator, source_key=source_key, key=key, name=name, icon=icon, value_fn=value_fn, **options
        )

    sensors = [
        sensor(
            "invoice_history",
            "invoices_last_year",
            "Facturas del Último Año",
            "mdi:file-document-multiple",
            lambda h: h["total"],
            unit=CURRENCY_EURO,
            attrs_fn=lambda h: {"invoices": h["invoices"]},
        ),
        sensor(
            "latest_charge",
            "invoice_charge_date",
            "Cargo de la Última Factura",
            "mdi:bank-transfer-out",
            lambda c: c["date"],
            device_class=SensorDeviceClass.DATE,
            attrs_fn=lambda c: {name: c[name] for name in ("amount", "issued", "paid")},
        ),
        sensor(
            "refund",
            "refundable_credit",
            "Crédito Reembolsable",
            "mdi:cash-refund",
            lambda r: r["amount"],
            unit=CURRENCY_EURO,
            entity_category=EntityCategory.DIAGNOSTIC,
            attrs_fn=lambda r: {"can_request": r["can_request"], "reason": r["reason"]},
        ),
    ]
    if not contract:
        return sensors
    sensors += [
        sensor(
            "network_operator",
            "grid_fault_phone",
            "Teléfono de Averías",
            "mdi:phone-alert",
            lambda o: o["phone"],
            entity_category=EntityCategory.DIAGNOSTIC,
            attrs_fn=lambda o: {"company": o["name"]},
        ),
        sensor(
            "contract",
            "contract_renewal",
            "Renovación del Contrato",
            "mdi:calendar-refresh",
            lambda c: _coerce_date(c.get("valid_to")),
            device_class=SensorDeviceClass.DATE,
            attrs_fn=lambda c: {
                "days_left": _days_until(_coerce_date(c.get("valid_to"))),
                "next_tariff_code": c.get("next_product_code"),
            },
        ),
    ]
    for index, period in enumerate(("Punta", "Llano", "Valle")):
        sensors.append(
            sensor(
                "month_usage",
                f"{period.lower()}_month_usage",
                f"Consumo {period} del Mes",
                "mdi:home-lightning-bolt",
                lambda u, i=index: u["month"][i],
                unit=UnitOfEnergy.KILO_WATT_HOUR,
                device_class=SensorDeviceClass.ENERGY,
                attrs_fn=lambda u, i=index: {
                    "previous_month": u["previous_month"][i],
                    "last_day": u["last_day"],
                    "last_day_kwh": u["latest"][i],
                },
            )
        )
    if current_tariff(contract) is None or contracted_power(contract) is None:
        return sensors
    return [
        *sensors,
        sensor(
            "running_bill",
            "cost_since_invoice",
            "Coste desde la Última Factura",
            "mdi:cash-clock",
            lambda b: b["cost"],
            unit=CURRENCY_EURO,
            attrs_fn=lambda b: {
                name: b[name] for name in ("first_day", "last_day", "days", "kwh", "energy_cost", "power_cost")
            },
        ),
        sensor(
            "running_bill",
            "next_invoice_estimate",
            "Próxima Factura Estimada",
            "mdi:crystal-ball",
            lambda b: b["estimate"],
            unit=CURRENCY_EURO,
            attrs_fn=lambda b: {"first_day": b["first_day"], "last_day": b["estimate_last_day"]},
        ),
        *_tariff_comparison_sensors(account, coordinator, contract),
    ]


def _tariff_comparison_sensors(
    account: str, coordinator: OctopusCoordinator, contract: Mapping[str, Any] | None
) -> list[OctopusAccountFieldSensor]:
    """Build the tariff comparison sensors, if this contract can be compared."""
    if current_tariff(contract) is None or contracted_power(contract or {}) is None:
        return []
    return [
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="tariff_comparison",
            key="cheapest_tariff",
            name="Tarifa Más Barata",
            icon="mdi:tag-search",
            # The current tariff can share its name with today's version at another price.
            value_fn=lambda c: (
                f"Actual ({c['cheapest']['name']})" if c["cheapest"]["current"] else c["cheapest"]["name"]
            ),
            attrs_fn=lambda c: {
                "code": c["cheapest"]["code"],
                "is_current": c["cheapest"]["current"],
                "tariffs": c["tariffs"],
            },
        ),
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="tariff_comparison",
            key="tariff_saving",
            name="Ahorro con Otra Tarifa",
            icon="mdi:piggy-bank",
            unit=CURRENCY_EURO,
            state_class=SensorStateClass.MEASUREMENT,
            value_fn=lambda c: c["saving"],
            attrs_fn=lambda c: {
                name: c[name] for name in ("first_day", "last_day", "days", "punta_kwh", "llano_kwh", "valle_kwh")
            },
        ),
    ]


def _billing_sensors(
    account: str, coordinator: OctopusCoordinator
) -> list[OctopusAccountFieldSensor]:
    """Build the billing-cycle and payment-forecast sensors for one account."""
    return [
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="billing",
            key="next_billing_date",
            name="Próxima Facturación",
            icon="mdi:calendar-clock",
            device_class=SensorDeviceClass.DATE,
            value_fn=lambda b: _coerce_date(b.get("next_billing_date")),
            attrs_fn=lambda b: {
                "period_start": b.get("period_start"),
                "period_end": b.get("period_end"),
                "is_fixed": b.get("is_fixed"),
                "period_start_day": b.get("period_start_day"),
            },
        ),
        OctopusAccountFieldSensor(
            account,
            coordinator,
            source_key="payment_forecast",
            key="next_payment_amount",
            name="Próximo Pago",
            icon="mdi:cash-clock",
            unit=CURRENCY_EURO,
            state_class=SensorStateClass.MEASUREMENT,
            value_fn=lambda f: f.get("amount"),
            attrs_fn=lambda f: {"date": f.get("date")},
        ),
    ]


class OctopusCurrentPrice(CoordinatorEntity[OctopusCoordinator], SensorEntity):
    """Current energy price for the active 2.0TD period (punta/llano/valle).

    Recomputed on every coordinator refresh and at the top of each hour, when
    the access-tariff period can change.
    """

    def __init__(self, account: str, coordinator: OctopusCoordinator) -> None:
        super().__init__(coordinator=coordinator)
        self._account = account
        self._state: StateType = None
        self._attrs: Mapping[str, Any] = {}
        safe_account = _account_slug(account)
        self._attr_name = _account_name("Precio Actual", account)
        self._attr_unique_id = f"current_price_{safe_account}"
        self.entity_description = SensorEntityDescription(
            key=self._attr_unique_id,
            icon="mdi:transmission-tower-import",
            native_unit_of_measurement=f"{CURRENCY_EURO}/kWh",
            state_class=SensorStateClass.MEASUREMENT,
        )

    @property
    def available(self) -> bool:
        contract = (self.coordinator.data.get(self._account) or {}).get("contract")
        return super().available and _tariff_period_prices(contract) is not None

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        # Period changes happen on the hour; a small offset avoids racing it.
        self.async_on_remove(
            async_track_time_change(self.hass, self._tick, minute=0, second=10)
        )
        self._update()

    @callback
    def _tick(self, _now: datetime) -> None:
        self._update()

    @callback
    def _handle_coordinator_update(self) -> None:
        self._update()

    def _update(self) -> None:
        contract = (self.coordinator.data.get(self._account) or {}).get("contract")
        period_prices = _tariff_period_prices(contract)
        if period_prices is None:
            self._state = None
            self._attrs = {}
            self.async_write_ha_state()
            return

        effective = period_prices["effective"]
        tariff = Tariff20TD(p1=effective[0], p2=effective[1], p3=effective[2])
        now = dt_util.now()
        period = tariff.get_period(now)
        index = TARIFF_PERIOD_INDEX.get(period)
        self._state = tariff.get_price(now)
        self._attrs = {
            "period": period,
            "without_taxes": (
                _nth(period_prices["without_taxes"], index)
                if index is not None
                else None
            ),
            "prices_include_taxes": period_prices["with_taxes"] is not None,
        }
        self.async_write_ha_state()

    @property
    def native_value(self) -> StateType:
        return self._state

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        return self._attrs


class OctopusLastDayConsumption(CoordinatorEntity[OctopusCoordinator], SensorEntity):
    """Consumption (kWh) of the last day with data."""

    def __init__(self, account: str, coordinator: OctopusCoordinator) -> None:
        super().__init__(coordinator=coordinator)
        self._account = account
        self._state: StateType = None
        self._attrs: Mapping[str, Any] = {}
        safe_account = _account_slug(account)
        self._attr_name = _account_name("Consumo Último Día", account)
        self._attr_unique_id = f"last_day_consumption_{safe_account}"
        self.entity_description = SensorEntityDescription(
            key=self._attr_unique_id,
            icon="mdi:transmission-tower-import",
            native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
            device_class=SensorDeviceClass.ENERGY,
            state_class=SensorStateClass.TOTAL,
        )

    async def async_added_to_hass(self) -> None:
        await super().async_added_to_hass()
        self._update_value()

    @callback
    def _handle_coordinator_update(self) -> None:
        self._update_value()
        self.async_write_ha_state()

    def _update_value(self) -> None:
        account_data = self.coordinator.data.get(self._account) or {}
        result = _last_day_consumption(account_data.get("hourly_consumption"))
        # The hourly rows cover two days in UTC: they can miss the day's first hours, or
        # be empty when Octopus publishes late. Prefer the daily totals if they are as recent.
        if usage := account_data.get("month_usage"):
            day = date.fromisoformat(usage["last_day"])
            if result is None or day >= result[1]:
                result = round(sum(usage["latest"]), 3), day
        if result is None:
            self._state = None
            self._attrs = {}
            return
        total, day = result
        self._state = total
        self._attrs = {"Fecha": day.isoformat()}

    @property
    def native_value(self) -> StateType:
        return self._state

    @property
    def extra_state_attributes(self) -> Mapping[str, Any] | None:
        return self._attrs


class OctopusConsumptionStatisticsSensor(
    CoordinatorEntity[OctopusCoordinator], SensorEntity
):
    """Expose the imported cumulative consumption statistic as an energy sensor."""

    _unrecorded_attributes = (
        frozenset({MATCH_ALL}) if MATCH_ALL is not None else frozenset()
    )

    def __init__(
        self,
        account: str,
        coordinator: OctopusCoordinator,
        single: bool,
    ) -> None:
        super().__init__(coordinator=coordinator)
        self._state: StateType = None
        self._account = account
        self._single = single
        self._attrs: Mapping[str, Any] = {}
        self._importer: OctopusConsumptionStatisticsImporter | None = None
        self._attr_name = _account_name("Consumo Electrico", account)
        self._attr_unique_id = _consumption_unique_id(account)
        self._statistic_id = _consumption_statistic_id(account)
        self.entity_description = SensorEntityDescription(
            key=self._attr_unique_id,
            icon="mdi:transmission-tower-import",
            device_class=SensorDeviceClass.ENERGY,
            native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        )

    def _importer_kwargs(self) -> dict[str, Any]:
        """Extra importer arguments; overridden by direction-specific sensors."""
        return {}

    async def async_added_to_hass(self) -> None:
        """Start importing statistics once Home Assistant has assigned entity_id."""
        await super().async_added_to_hass()
        self._importer = OctopusConsumptionStatisticsImporter(
            hass=self.hass,
            coordinator=self.coordinator,
            account=self._account,
            single=self._single,
            statistic_id=self._statistic_id,
            state_callback=self.async_set_native_value,
            **self._importer_kwargs(),
        )
        self.async_on_remove(self._importer.close)
        await self._importer.async_setup()

    @callback
    def async_set_native_value(
        self,
        value: float | None,
        attrs: Mapping[str, Any] | None = None,
    ) -> None:
        """Update the sensor from the imported recorder statistic total."""
        previous_value = self._state
        next_value = value
        if (
            previous_value is not None
            and value is not None
            and value < previous_value
        ):
            next_value = previous_value
        self._state = next_value
        if attrs is not None:
            self._attrs = attrs
        # Avoid periodic writes with the same cumulative value. Those writes let
        # recorder synthesize fresh statistics rows from the entity state, which
        # can conflict with the imported cumulative sums when the API is delayed.
        if getattr(self, "_hass", None) is not None and previous_value != next_value:
            self.async_write_ha_state()

    @property
    def native_value(self) -> StateType:
        return self._state

    @property
    def extra_state_attributes(self) -> Mapping[str, Any]:
        return self._attrs

    @property
    def statistic_id(self) -> str:
        """Return the statistic id used by the Energy Dashboard for this sensor."""
        return self._statistic_id


class OctopusExportStatisticsSensor(OctopusConsumptionStatisticsSensor):
    """Expose imported solar export (generation) statistics.

    Only created for accounts with a Solar Wallet ledger; usable as
    "Return to grid" in the Energy Dashboard via its statistic_id.
    """

    def __init__(
        self,
        account: str,
        coordinator: OctopusCoordinator,
        single: bool,
    ) -> None:
        super().__init__(account, coordinator, single)
        self._attr_name = _account_name("Excedente Solar", account)
        self._attr_unique_id = _export_unique_id(account)
        self._statistic_id = _export_statistic_id(account)
        self.entity_description = SensorEntityDescription(
            key=self._attr_unique_id,
            icon="mdi:transmission-tower-export",
            device_class=SensorDeviceClass.ENERGY,
            native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        )

    def _importer_kwargs(self) -> dict[str, Any]:
        return {
            "name": _account_name("Excedente Solar", self._account),
            "seed_key": "hourly_generation",
            "fetch_hourly": self.coordinator.async_fetch_hourly_generation,
            "fetch_daily": self.coordinator.async_fetch_daily_generation,
            # Generation data omits hours without production (night);
            # without zero-fill every day would look incomplete.
            "fill_missing_hours_as_zero": True,
            "log_label": "OctopusExportStats",
        }


class OctopusConsumptionStatisticsImporter:
    """Process coordinator data to feed historical consumption into statistics."""

    def __init__(
        self,
        hass: HomeAssistant,
        coordinator: OctopusCoordinator,
        account: str,
        single: bool,
        statistic_id: str,
        state_callback: Callable[[float | None, Mapping[str, Any] | None], None],
        *,
        name: str | None = None,
        seed_key: str = "hourly_consumption",
        fetch_hourly: Callable[..., Any] | None = None,
        fetch_daily: Callable[..., Any] | None = None,
        fill_missing_hours_as_zero: bool = False,
        log_label: str = "OctopusConsumptionStats",
    ) -> None:
        self._hass = hass
        self._coordinator = coordinator
        self._account = account
        self._single = single
        self._state_callback = state_callback
        self._statistic_id = statistic_id
        self._name = name or _account_name("Consumo Electrico", account)
        self._seed_key = seed_key
        self._fetch_hourly = fetch_hourly or coordinator.async_fetch_hourly_consumption
        self._fetch_daily = fetch_daily or coordinator.async_fetch_daily_consumption
        # GENERATION measurements legitimately omit hours without production
        # (e.g. night); zero-fill keeps those days importable.
        self._fill_missing_hours_as_zero = fill_missing_hours_as_zero
        self._log_label = log_label
        self._remove_listener: Callable[[], None] | None = None
        self._metadata_updated = False
        self._backfill_attempted = False
        self._reconcile_warning_fingerprint_by_day: dict[date, tuple[int, float, float]] = {}
        self._current_month_mismatch_fingerprint: tuple[int, float] | None = None
        self._negative_consumption_fingerprints: set[str] = set()

    async def async_setup(self) -> None:
        """Run an initial sync and subscribe to coordinator updates."""
        await self._async_process_update()
        self._remove_listener = self._coordinator.async_add_listener(self._schedule_update)

    def close(self) -> None:
        """Unsubscribe from coordinator updates."""
        if self._remove_listener:
            self._remove_listener()
            self._remove_listener = None

    def _schedule_update(self) -> None:
        """Schedule processing for the latest coordinator data."""
        self._hass.async_create_task(self._async_process_update())

    async def _async_update_statistics_metadata(self) -> None:
        """Ensure the active recorder metadata is classified as energy."""
        if self._metadata_updated:
            return
        if async_update_statistics_metadata is None:
            self._metadata_updated = True
            return
        try:
            async_update_statistics_metadata(
                self._hass,
                self._statistic_id,
                new_unit_class=ENERGY_UNIT_CLASS,
                new_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
            )
        except TypeError:
            try:
                async_update_statistics_metadata(
                    self._hass,
                    self._statistic_id,
                    new_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
                )
            except Exception as err:  # pragma: no cover - best-effort metadata repair
                _LOGGER.debug(
                    "%s: unable to update statistic metadata: %s",
                    self._statistic_id,
                    err,
                )
        except Exception as err:  # pragma: no cover - best-effort metadata repair
            _LOGGER.debug(
                "%s: unable to update statistic metadata: %s",
                self._statistic_id,
                err,
            )
        self._metadata_updated = True

    @staticmethod
    def _parse_stat_start(value: Any) -> datetime | None:
        if isinstance(value, (int, float)):
            return dt_util.utc_from_timestamp(value)
        if isinstance(value, str):
            parsed = dt_util.parse_datetime(value)
            if parsed is not None:
                return dt_util.as_utc(parsed)
            return None
        if isinstance(value, datetime):
            if value.tzinfo is None:
                return value.replace(tzinfo=dt_util.UTC)
            return dt_util.as_utc(value)
        return None

    @staticmethod
    def _local_day_start_utc(day: date) -> datetime:
        timezone = dt_util.DEFAULT_TIME_ZONE or dt_util.UTC
        return dt_util.as_utc(datetime.combine(day, time.min, tzinfo=timezone))

    @staticmethod
    def _local_date(value: datetime) -> date:
        return dt_util.as_local(value).date()

    @staticmethod
    def _local_hour(value: datetime) -> int:
        return dt_util.as_local(value).hour

    def _parse_non_negative_kwh(self, raw_value: Any, *, prefix: str, label: str) -> float | None:
        try:
            value = float(Decimal(raw_value))
        except (InvalidOperation, ValueError, TypeError):
            return None

        if value < 0:
            fingerprint = f"{label}:{value:.6f}"
            if fingerprint not in self._negative_consumption_fingerprints:
                self._negative_consumption_fingerprints.add(fingerprint)
                _LOGGER.warning(
                    "%s: negative consumption ignored at %s (value=%.6f kWh)",
                    prefix,
                    label,
                    value,
                )
            return None
        return value

    async def _async_add_statistics(self, metadata: dict[str, Any], statistics: list[dict[str, Any]]) -> None:
        if not statistics:
            return
        add_statistics = (
            async_import_statistics
            if valid_entity_id(metadata["statistic_id"])
            else async_add_external_statistics
        )
        if add_statistics is None:
            _LOGGER.warning(
                "%s: this Home Assistant version cannot import entity statistics",
                self._statistic_id,
            )
            return
        result = add_statistics(self._hass, metadata, statistics)
        if isawaitable(result):
            await result

    async def _async_reconcile_current_month(
        self,
        *,
        prefix: str,
        metadata: dict[str, Any],
        today_local: date,
    ) -> None:
        month_start_day = today_local.replace(day=1)
        complete_until = today_local - timedelta(days=1)
        if complete_until < month_start_day:
            return

        range_start = self._local_day_start_utc(month_start_day)
        range_end = self._local_day_start_utc(complete_until + timedelta(days=1))
        daily_rows = await self._fetch_daily(
            self._account,
            range_start,
            range_end,
        )
        if not daily_rows:
            _LOGGER.debug("%s: monthly reconcile daily pull returned no rows", prefix)
            return

        daily_by_day: dict[date, float] = {}
        for row in daily_rows:
            start_at = row.get("startAt")
            if not isinstance(start_at, str):
                continue
            parsed_start = dt_util.parse_datetime(start_at)
            if parsed_start is None:
                continue
            day = self._local_date(dt_util.as_utc(parsed_start))
            if day < month_start_day or day > complete_until:
                continue
            parsed_daily = self._parse_non_negative_kwh(
                row.get("value"),
                prefix=prefix,
                label=f"daily:{day.isoformat()}",
            )
            if parsed_daily is None:
                continue
            # One row per tariff period: add them up.
            daily_by_day[day] = daily_by_day.get(day, 0.0) + parsed_daily

        if not daily_by_day:
            _LOGGER.debug("%s: monthly reconcile has no comparable daily totals", prefix)
            return

        stats_window = ((complete_until.day + 2) * 24) + 48
        existing = await get_instance(self._hass).async_add_executor_job(
            get_last_statistics,
            self._hass,
            stats_window,
            self._statistic_id,
            True,
            {STATISTIC_SUM},
        )
        existing_points_raw = existing.get(self._statistic_id, [])
        existing_points: list[tuple[datetime, float]] = []
        existing_by_start: dict[datetime, float] = {}
        for point in existing_points_raw:
            parsed_start = self._parse_stat_start(point.get("start"))
            if parsed_start is None:
                continue
            raw_sum = point.get("sum")
            if raw_sum is None:
                raw_sum = point.get("state")
            try:
                parsed_sum = float(raw_sum)
            except (TypeError, ValueError):
                continue
            existing_points.append((parsed_start, parsed_sum))
            existing_by_start[parsed_start] = parsed_sum
        existing_points.sort(key=lambda item: item[0])

        tolerance_kwh = 0.05
        reconciled_days = 0

        for day in sorted(daily_by_day):
            day_start = self._local_day_start_utc(day)
            day_end = self._local_day_start_utc(day + timedelta(days=1))

            prev_sum = 0.0
            day_last_sum: float | None = None
            day_hours_seen = 0
            for point_start, point_sum in existing_points:
                if point_start < day_start:
                    prev_sum = point_sum
                    continue
                if point_start >= day_end:
                    break
                day_last_sum = point_sum
                day_hours_seen += 1

            stored_day_total = None if day_last_sum is None else (day_last_sum - prev_sum)
            api_day_total = daily_by_day[day]
            delta = None if stored_day_total is None else (stored_day_total - api_day_total)

            needs_reconcile = (
                stored_day_total is None
                or day_hours_seen < 24
                or (delta is not None and abs(delta) > tolerance_kwh)
            )
            if not needs_reconcile:
                continue

            updated = await self._async_reconcile_day_from_hourly(
                prefix=prefix,
                metadata=metadata,
                day=day,
                api_day_total=api_day_total,
                existing_by_start=existing_by_start,
                existing_points=existing_points,
                tolerance_kwh=tolerance_kwh,
            )
            if updated:
                reconciled_days += 1

        if reconciled_days:
            _LOGGER.info(
                "%s: monthly reconcile updated statistics for %s day(s)",
                prefix,
                reconciled_days,
            )
        else:
            _LOGGER.debug("%s: monthly reconcile found no updatable mismatches", prefix)

    async def _async_reconcile_day_from_hourly(
        self,
        *,
        prefix: str,
        metadata: dict[str, Any],
        day: date,
        api_day_total: float,
        existing_by_start: dict[datetime, float],
        existing_points: list[tuple[datetime, float]],
        tolerance_kwh: float,
    ) -> bool:
        day_start = self._local_day_start_utc(day)
        day_end = self._local_day_start_utc(day + timedelta(days=1))
        hourly_rows = await self._fetch_hourly(
            self._account,
            day_start,
            day_end,
        )
        if not hourly_rows:
            _LOGGER.warning(
                "%s: reconcile day %s skipped, hourly pull returned 0 rows",
                prefix,
                day.isoformat(),
            )
            return False

        hourly_values: dict[datetime, float] = {}
        for row in hourly_rows:
            start_at = row.get("startAt")
            if not isinstance(start_at, str):
                continue
            parsed = dt_util.parse_datetime(start_at)
            if parsed is None:
                continue
            start_utc = dt_util.as_utc(parsed)
            parsed_hourly = self._parse_non_negative_kwh(
                row.get("value"),
                prefix=prefix,
                label=f"hourly:{start_utc.isoformat()}",
            )
            if parsed_hourly is None:
                continue
            hourly_values[start_utc] = parsed_hourly

        if not hourly_values:
            _LOGGER.warning(
                "%s: reconcile day %s skipped, no parseable hourly rows",
                prefix,
                day.isoformat(),
            )
            return False

        present_hours = {self._local_hour(dt) for dt in hourly_values}
        missing_hours = sorted(set(range(24)) - present_hours)
        hourly_total = sum(hourly_values.values())
        if missing_hours and abs(api_day_total - hourly_total) <= tolerance_kwh:
            for hour in missing_hours:
                hourly_values[day_start + timedelta(hours=hour)] = 0.0
            _LOGGER.debug(
                "%s: reconcile day %s filled %s missing hourly interval(s) with 0.0 kWh because daily total matches",
                prefix,
                day.isoformat(),
                len(missing_hours),
            )

        baseline_sum = 0.0
        for point_start, point_sum in existing_points:
            if point_start < day_start:
                baseline_sum = point_sum
            else:
                break

        running = baseline_sum
        day_statistics: list[dict[str, Any]] = []
        mismatch_count = 0
        max_abs_delta = 0.0
        first_mismatch_start: datetime | None = None
        for hour in range(24):
            slot_start = day_start + timedelta(hours=hour)
            if slot_start not in hourly_values:
                continue
            running += hourly_values[slot_start]
            existing_sum = existing_by_start.get(slot_start)
            if existing_sum is None:
                day_statistics.append(
                    {
                        "start": slot_start,
                        "state": running,
                        "sum": running,
                    }
                )
            elif abs(existing_sum - running) > tolerance_kwh:
                mismatch_count += 1
                point_abs_delta = abs(existing_sum - running)
                if point_abs_delta > max_abs_delta:
                    max_abs_delta = point_abs_delta
                if first_mismatch_start is None:
                    first_mismatch_start = slot_start
                day_statistics.append(
                    {
                        "start": slot_start,
                        "state": running,
                        "sum": running,
                    }
                )

        if mismatch_count:
            # Avoid repeating exactly the same warning fingerprint on every refresh.
            fingerprint = (mismatch_count, round(max_abs_delta, 3), round(api_day_total, 3))
            last_fingerprint = self._reconcile_warning_fingerprint_by_day.get(day)
            if last_fingerprint != fingerprint:
                self._reconcile_warning_fingerprint_by_day[day] = fingerprint
                _LOGGER.warning(
                    "%s: reconcile day %s found %s existing statistic mismatch(es), first=%s, max_delta=%.3f kWh. Re-importing corrected cumulative sums.",
                    prefix,
                    day.isoformat(),
                    mismatch_count,
                    first_mismatch_start.isoformat() if first_mismatch_start else "n/a",
                    max_abs_delta,
                )
            else:
                _LOGGER.debug(
                    "%s: reconcile day %s mismatch fingerprint unchanged (%s mismatch(es), max_delta=%.3f kWh), suppressing repeated warning",
                    prefix,
                    day.isoformat(),
                    mismatch_count,
                    max_abs_delta,
                )

        if not day_statistics:
            return False

        await self._async_add_statistics(metadata, day_statistics)
        for point in day_statistics:
            start = point["start"]
            sum_value = point["sum"]
            existing_by_start[start] = sum_value
            existing_points.append((start, sum_value))
        existing_points.sort(key=lambda item: item[0])
        _LOGGER.info(
            "%s: reconcile day %s added %s missing statistics point(s)",
            prefix,
            day.isoformat(),
            len(day_statistics),
        )
        return True

    async def _async_compare_hourly_vs_daily(
        self,
        *,
        prefix: str,
        measurements_by_start: dict[datetime, Any],
        import_end_utc: datetime,
    ) -> None:
        """Compare hourly-summed totals with API daily totals for diagnostics."""
        if not measurements_by_start:
            return

        # We diagnose a recent complete window to avoid noisy partial-day mismatches.
        complete_until = self._local_date(import_end_utc - timedelta(hours=1))
        compare_days = 7
        compare_start_day = complete_until - timedelta(days=compare_days - 1)
        if compare_start_day > complete_until:
            return

        hourly_by_day: dict[date, float] = {}
        hours_seen_by_day: dict[date, set[int]] = {}
        for start_utc, item in measurements_by_start.items():
            day = self._local_date(start_utc)
            if day < compare_start_day or day > complete_until:
                continue
            raw_value = item.get("value") if isinstance(item, Mapping) else item
            val = self._parse_non_negative_kwh(
                raw_value,
                prefix=prefix,
                label=f"seed-hourly:{start_utc.isoformat()}",
            )
            if val is None:
                continue
            hourly_by_day[day] = hourly_by_day.get(day, 0.0) + val
            hours_seen_by_day.setdefault(day, set()).add(self._local_hour(start_utc))

        if not hourly_by_day:
            return

        range_start = self._local_day_start_utc(compare_start_day)
        range_end = self._local_day_start_utc(complete_until + timedelta(days=1))
        daily_rows = await self._fetch_daily(
            self._account,
            range_start,
            range_end,
        )

        def _parse_start_at(value: Any) -> datetime | None:
            if not isinstance(value, str):
                return None
            parsed = dt_util.parse_datetime(value)
            if parsed is None:
                return None
            return dt_util.as_utc(parsed)

        daily_by_day: dict[date, float] = {}
        for row in daily_rows:
            start_at = _parse_start_at(row.get("startAt"))
            if start_at is None:
                continue
            day = self._local_date(start_at)
            if day < compare_start_day or day > complete_until:
                continue
            parsed_daily = self._parse_non_negative_kwh(
                row.get("value"),
                prefix=prefix,
                label=f"diag-daily:{day.isoformat()}",
            )
            if parsed_daily is None:
                continue
            # One row per tariff period: add them up.
            daily_by_day[day] = daily_by_day.get(day, 0.0) + parsed_daily

        if not daily_by_day:
            _LOGGER.debug("%s: daily diagnostic returned 0 comparable rows", prefix)
            return

        tolerance_kwh = 0.05
        for day in sorted(hourly_by_day):
            hourly_total = hourly_by_day[day]
            daily_total = daily_by_day.get(day)
            seen_hours = hours_seen_by_day.get(day, set())
            hours_seen = len(seen_hours)
            missing_hours = sorted(set(range(24)) - seen_hours)
            has_missing_hours = hours_seen < 24

            if daily_total is None:
                if has_missing_hours:
                    _LOGGER.warning(
                        "%s: missing hourly intervals for %s (hours_seen=%s/24, missing_hours=%s, hourly_total=%.3f kWh)",
                        prefix,
                        day.isoformat(),
                        hours_seen,
                        missing_hours,
                        hourly_total,
                    )
                _LOGGER.warning(
                    "%s: no daily value returned for %s while hourly data exists (hourly_total=%.3f kWh)",
                    prefix,
                    day.isoformat(),
                    hourly_total,
                )
                continue

            delta = hourly_total - daily_total
            if abs(delta) > tolerance_kwh:
                _LOGGER.warning(
                    "%s: hourly/daily mismatch on %s (hourly=%.3f kWh, daily=%.3f kWh, delta=%.3f kWh, hours_seen=%s/24, missing_hours=%s)",
                    prefix,
                    day.isoformat(),
                    hourly_total,
                    daily_total,
                    delta,
                    hours_seen,
                    missing_hours,
                )
            else:
                if has_missing_hours:
                    _LOGGER.debug(
                        "%s: hourly/daily aligned on %s despite missing intervals (hours_seen=%s/24, missing_hours=%s, hourly=%.3f kWh, daily=%.3f kWh, delta=%.3f kWh)",
                        prefix,
                        day.isoformat(),
                        hours_seen,
                        missing_hours,
                        hourly_total,
                        daily_total,
                        delta,
                    )
                else:
                    _LOGGER.debug(
                        "%s: hourly/daily aligned on %s (hourly=%.3f kWh, daily=%.3f kWh, delta=%.3f kWh)",
                        prefix,
                        day.isoformat(),
                        hourly_total,
                        daily_total,
                        delta,
                    )

    @staticmethod
    def _parse_api_start(value: Any) -> datetime | None:
        if not isinstance(value, str):
            return None
        parsed = dt_util.parse_datetime(value)
        if parsed is None:
            return None
        return dt_util.as_utc(parsed)

    @staticmethod
    def _current_month_start(now_utc: datetime) -> datetime:
        """Return the Home Assistant-local start of the current month in UTC."""
        month_start_local = dt_util.as_local(now_utc).replace(
            day=1, hour=0, minute=0, second=0, microsecond=0
        )
        return dt_util.as_utc(month_start_local)

    @staticmethod
    def _import_window(now_utc: datetime) -> tuple[datetime, datetime]:
        """Return the Home Assistant-local import window in UTC.

        The window normally spans the current month, but keeps reaching
        CONSUMPTION_CATCHUP_DAYS back into the previous month so readings the
        distributor publishes after the month rolls over are still imported.
        """
        now_local = dt_util.as_local(now_utc)
        month_start_local = now_local.replace(
            day=1, hour=0, minute=0, second=0, microsecond=0
        )
        catchup_start_local = (now_local - timedelta(days=CONSUMPTION_CATCHUP_DAYS)).replace(
            hour=0, minute=0, second=0, microsecond=0
        )
        import_start_local = min(month_start_local, catchup_start_local)
        if CONSUMPTION_IMPORT_DELAY_DAYS <= 0:
            import_end_local = (now_local + timedelta(days=1)).replace(
                hour=0, minute=0, second=0, microsecond=0
            )
        else:
            import_end_local = (now_local - timedelta(days=CONSUMPTION_IMPORT_DELAY_DAYS)).replace(
                hour=0, minute=0, second=0, microsecond=0
            )
        if import_end_local < import_start_local:
            import_end_local = import_start_local
        return dt_util.as_utc(import_start_local), dt_util.as_utc(import_end_local)

    def _local_day_hour_starts(self, day: date) -> list[datetime]:
        """Return expected hourly interval starts for a local day in UTC."""
        day_start = self._local_day_start_utc(day)
        day_end = self._local_day_start_utc(day + timedelta(days=1))
        expected_hours = int((day_end - day_start).total_seconds() // 3600)
        return [day_start + timedelta(hours=hour) for hour in range(expected_hours)]

    def _truncate_incomplete_days(
        self,
        *,
        prefix: str,
        measurements_by_start: dict[datetime, float],
        blocking_from_day: date | None = None,
    ) -> tuple[dict[datetime, float], date | None]:
        """Skip the first incomplete local day and every day after it.

        Days before ``blocking_from_day`` are the month-boundary catch-up tail:
        an incomplete one is dropped on its own instead of truncating, so a
        previous month that never got completed cannot block the current one.
        """
        if not measurements_by_start:
            return measurements_by_start, None

        days = sorted({self._local_date(start_utc) for start_utc in measurements_by_start})
        today_local = dt_util.as_local(dt_util.utcnow()).date()
        for day in days:
            expected_starts = self._local_day_hour_starts(day)
            missing_starts = [
                start_utc for start_utc in expected_starts if start_utc not in measurements_by_start
            ]
            if not missing_starts:
                continue

            if self._fill_missing_hours_as_zero and day < today_local:
                # Hours without production are legitimately absent from the
                # API; treat past-day gaps as zero instead of dropping the day.
                for start_utc in missing_starts:
                    measurements_by_start[start_utc] = 0.0
                _LOGGER.debug(
                    "%s: filled %s missing hour(s) with zero on %s (fill_missing_hours_as_zero)",
                    prefix,
                    len(missing_starts),
                    day.isoformat(),
                )
                continue

            if blocking_from_day is not None and day < blocking_from_day:
                # Catch-up tail: import the hours we do have. Whatever is still
                # missing arrives on a later run, and the cumulative-sum
                # mismatch check re-imports the corrected sums then.
                _LOGGER.debug(
                    "%s: incomplete catch-up day %s (hours_seen=%s/%s); keeping it without truncating later days",
                    prefix,
                    day.isoformat(),
                    len(expected_starts) - len(missing_starts),
                    len(expected_starts),
                )
                continue

            day_starts = [
                start_utc
                for start_utc in measurements_by_start
                if self._local_date(start_utc) == day
            ]
            latest_day_start = max(day_starts, default=None)
            if (
                day == today_local
                and latest_day_start is not None
                and all(start_utc > latest_day_start for start_utc in missing_starts)
            ):
                _LOGGER.debug(
                    "%s: keeping partial current-day data for %s through %s",
                    prefix,
                    day.isoformat(),
                    latest_day_start.isoformat(),
                )
                continue

            day_start = self._local_day_start_utc(day)
            kept_measurements = {
                start_utc: value
                for start_utc, value in measurements_by_start.items()
                if start_utc < day_start
            }
            missing_hours = [dt_util.as_local(start_utc).hour for start_utc in missing_starts]
            _LOGGER.warning(
                "%s: incomplete hourly data detected on %s (hours_seen=%s/%s, missing_hours=%s); skipping that day and all following days",
                prefix,
                day.isoformat(),
                len(expected_starts) - len(missing_starts),
                len(expected_starts),
                missing_hours,
            )
            return kept_measurements, day

        return measurements_by_start, None

    @staticmethod
    def _parse_stat_sum(point: Mapping[str, Any]) -> float | None:
        raw_sum = point.get("sum")
        if raw_sum is None:
            raw_sum = point.get("state")
        try:
            return float(raw_sum)
        except (TypeError, ValueError):
            return None

    async def _async_get_stat_points(
        self,
        *,
        hours_to_fetch: int,
    ) -> list[tuple[datetime, float]]:
        existing = await get_instance(self._hass).async_add_executor_job(
            get_last_statistics,
            self._hass,
            hours_to_fetch,
            self._statistic_id,
            True,
            {STATISTIC_SUM},
        )
        points: list[tuple[datetime, float]] = []
        for point in existing.get(self._statistic_id, []):
            parsed_start = self._parse_stat_start(point.get("start"))
            parsed_sum = self._parse_stat_sum(point)
            if parsed_start is None or parsed_sum is None:
                continue
            points.append((parsed_start, parsed_sum))
        points.sort(key=lambda item: item[0])
        return points

    @staticmethod
    def _backfill_windows(
        range_start: datetime,
        range_end: datetime,
        chunk_days: int = STATISTICS_BACKFILL_CHUNK_DAYS,
    ) -> list[tuple[datetime, datetime]]:
        """Split a backfill range into consecutive fetch windows."""
        windows: list[tuple[datetime, datetime]] = []
        cursor = range_start
        while cursor < range_end:
            window_end = min(cursor + timedelta(days=chunk_days), range_end)
            windows.append((cursor, window_end))
            cursor = window_end
        return windows

    async def _async_backfill_history(
        self,
        *,
        prefix: str,
        metadata: dict[str, Any],
        import_start_utc: datetime,
    ) -> tuple[datetime, float] | None:
        """Import hourly history before the current month into a fresh series.

        Only called when the statistic series is empty. Fetches up to
        STATISTICS_BACKFILL_DAYS back in chunks (a failed chunk leaves a gap
        rather than aborting) and imports cumulative sums starting at 0.
        Returns (last_start, last_sum) of the imported history, or None.
        """
        backfill_start_day = self._local_date(import_start_utc) - timedelta(
            days=STATISTICS_BACKFILL_DAYS
        )
        range_start = self._local_day_start_utc(backfill_start_day)
        if range_start >= import_start_utc:
            return None

        values_by_start: dict[datetime, float] = {}
        for window_start, window_end in self._backfill_windows(range_start, import_start_utc):
            rows = await self._fetch_hourly(self._account, window_start, window_end)
            if not rows:
                continue
            for row in rows:
                if not isinstance(row, Mapping):
                    continue
                start_utc = self._parse_api_start(row.get("startAt"))
                if (
                    start_utc is None
                    or start_utc < range_start
                    or start_utc >= import_start_utc
                ):
                    continue
                value = self._parse_non_negative_kwh(
                    row.get("value"),
                    prefix=prefix,
                    label=f"backfill-hourly:{start_utc.isoformat()}",
                )
                if value is None:
                    continue
                values_by_start[start_utc] = value

        if not values_by_start:
            _LOGGER.debug("%s: backfill returned no historical rows", prefix)
            return None

        running = 0.0
        statistics: list[dict[str, Any]] = []
        for start_utc in sorted(values_by_start):
            running += values_by_start[start_utc]
            statistics.append({"start": start_utc, "state": running, "sum": running})

        await self._async_add_statistics(metadata, statistics)
        last_start = statistics[-1]["start"]
        _LOGGER.info(
            "%s: backfilled %s historical statistics point(s) (%s..%s, total=%.3f kWh)",
            prefix,
            len(statistics),
            statistics[0]["start"].isoformat(),
            last_start.isoformat(),
            running,
        )
        return last_start, running

    async def _async_add_month_baseline_statistic(
        self,
        *,
        metadata: dict[str, Any],
        import_start_utc: datetime,
        baseline_sum: float,
    ) -> None:
        """Create statistics metadata even before delayed consumption is available."""
        await self._async_add_statistics(
            metadata,
            [{
                "start": import_start_utc,
                "state": baseline_sum,
                "sum": baseline_sum,
            }],
        )

    async def _async_fill_confirmed_zero_hours(
        self,
        *,
        prefix: str,
        measurements_by_start: dict[datetime, float],
        import_start_utc: datetime,
        today_local: date,
    ) -> int:
        """Fill omitted zero-consumption hours only when daily totals confirm it."""
        if not measurements_by_start:
            return 0

        complete_until = today_local - timedelta(days=1)
        range_start_day = self._local_date(import_start_utc)
        if complete_until < range_start_day:
            return 0

        range_start = self._local_day_start_utc(range_start_day)
        range_end = self._local_day_start_utc(complete_until + timedelta(days=1))
        daily_rows = await self._fetch_daily(
            self._account,
            range_start,
            range_end,
        )

        daily_by_day: dict[date, float] = {}
        for row in daily_rows:
            start_utc = self._parse_api_start(row.get("startAt"))
            if start_utc is None:
                continue
            day = self._local_date(start_utc)
            if day < range_start_day or day > complete_until:
                continue
            daily_value = self._parse_non_negative_kwh(
                row.get("value"),
                prefix=prefix,
                label=f"zero-fill-daily:{day.isoformat()}",
            )
            if daily_value is None:
                continue
            # One row per tariff period: add them up.
            daily_by_day[day] = daily_by_day.get(day, 0.0) + daily_value

        if not daily_by_day:
            return 0

        tolerance_kwh = 0.05
        filled = 0
        for day, daily_total in sorted(daily_by_day.items()):
            day_start = self._local_day_start_utc(day)
            slots = [day_start + timedelta(hours=hour) for hour in range(24)]
            eligible_slots = [
                slot for slot in slots if slot >= import_start_utc and slot in measurements_by_start
            ]
            if eligible_slots:
                hourly_total = sum(measurements_by_start[slot] for slot in eligible_slots)
                present_hours = {self._local_hour(slot) for slot in eligible_slots}
                missing_hours = sorted(set(range(24)) - present_hours)
            elif abs(daily_total) <= tolerance_kwh:
                hourly_total = 0.0
                missing_hours = list(range(24))
            else:
                continue

            if not missing_hours or abs(hourly_total - daily_total) > tolerance_kwh:
                continue

            filled_for_day = 0
            for hour in missing_hours:
                slot = day_start + timedelta(hours=hour)
                if slot < import_start_utc:
                    continue
                measurements_by_start[slot] = 0.0
                filled_for_day += 1

            if filled_for_day:
                filled += filled_for_day
                _LOGGER.debug(
                    "%s: filled %s zero-consumption hour(s) for %s because daily total matches hourly rows",
                    prefix,
                    filled_for_day,
                    day.isoformat(),
                )

        return filled

    async def _async_fill_gaps_from_daily_totals(
        self,
        *,
        prefix: str,
        measurements_by_start: dict[datetime, float],
    ) -> int:
        """Fill hours the distributor skipped, using the day's published total.

        Only days followed by newer data are filled: the latest day may still be
        arriving. The part of the daily total not covered by the hourly rows is
        shared evenly among the missing hours, so the day adds up. If the real
        readings arrive later, the cumulative-sum mismatch check replaces them.
        Days without a daily total are left alone.
        """
        if not measurements_by_start:
            return 0

        days = sorted({self._local_date(start_utc) for start_utc in measurements_by_start})
        missing_by_day: dict[date, list[datetime]] = {}
        for day in days[:-1]:
            missing = [
                start_utc
                for start_utc in self._local_day_hour_starts(day)
                if start_utc not in measurements_by_start
            ]
            if missing:
                missing_by_day[day] = missing
        if not missing_by_day:
            return 0

        daily_rows = await self._fetch_daily(
            self._account,
            self._local_day_start_utc(min(missing_by_day)),
            self._local_day_start_utc(max(missing_by_day) + timedelta(days=1)),
        )
        daily_by_day: dict[date, float] = {}
        for row in daily_rows:
            start_utc = self._parse_api_start(row.get("startAt"))
            if start_utc is None:
                continue
            day = self._local_date(start_utc)
            daily_value = self._parse_non_negative_kwh(
                row.get("value"),
                prefix=prefix,
                label=f"gap-fill-daily:{day.isoformat()}",
            )
            if daily_value is None:
                continue
            # One row per tariff period: add them up.
            daily_by_day[day] = daily_by_day.get(day, 0.0) + daily_value

        filled = 0
        for day, missing in missing_by_day.items():
            if day not in daily_by_day:
                continue
            hourly_total = sum(
                measurements_by_start.get(start_utc, 0.0)
                for start_utc in self._local_day_hour_starts(day)
            )
            uncovered = max(0.0, daily_by_day[day] - hourly_total)
            for start_utc in missing:
                measurements_by_start[start_utc] = uncovered / len(missing)
            filled += len(missing)
            _LOGGER.info(
                "%s: filled %s missing hour(s) on %s with %.3f kWh from the daily total",
                prefix,
                len(missing),
                day.isoformat(),
                uncovered,
            )
        return filled

    async def _async_process_update(self) -> None:
        prefix = f"{self._log_label}[{self._account}]"
        try:
            measurements_raw = self._coordinator.data[self._account].get(self._seed_key, [])
            meas_count = len(measurements_raw) if isinstance(measurements_raw, list) else "unknown"
            _LOGGER.debug(
                "%s: fetched hourly measurements count=%s type=%s",
                prefix,
                meas_count,
                type(measurements_raw).__name__,
            )

            await self._async_update_statistics_metadata()

            now_utc = dt_util.utcnow()
            import_start_utc, import_end_utc = self._import_window(now_utc)
            month_start_utc = self._current_month_start(now_utc)
            stats_window_hours = max(
                1,
                int((import_end_utc - import_start_utc).total_seconds() // 3600) + 96,
            )

            existing_points = await self._async_get_stat_points(
                hours_to_fetch=stats_window_hours,
            )
            baseline_sum = 0.0
            baseline_start: datetime | None = None
            last_start: datetime | None = None
            last_sum = 0.0
            existing_month_points = 0
            existing_month_values_by_start: dict[datetime, float] = {}
            existing_month_sums_by_start: dict[datetime, float] = {}
            previous_sum = 0.0
            for point_start, point_sum in existing_points:
                last_start = point_start
                last_sum = point_sum
                if point_start < import_start_utc:
                    baseline_start = point_start
                    baseline_sum = point_sum
                    previous_sum = point_sum
                else:
                    existing_month_points += 1
                    if point_start < import_end_utc:
                        existing_month_sums_by_start[point_start] = point_sum
                        existing_value = point_sum - previous_sum
                        if existing_value >= 0:
                            existing_month_values_by_start[point_start] = existing_value
                    previous_sum = point_sum

            if last_start is not None:
                _LOGGER.debug(
                    "%s: last statistics point start=%s last_sum=%s baseline_start=%s baseline_sum=%s existing_month_points=%s",
                    prefix,
                    last_start,
                    last_sum,
                    baseline_start,
                    baseline_sum,
                    existing_month_points,
                )
            else:
                _LOGGER.debug("%s: no existing statistics found, starting fresh", prefix)

            base_attrs: dict[str, Any] = {
                "statistic_id": self._statistic_id,
                "current_month_start": dt_util.as_local(import_start_utc).isoformat(),
                "current_month_start_utc": import_start_utc.isoformat(),
                "import_window_start_utc": import_start_utc.isoformat(),
                "import_window_end_utc": import_end_utc.isoformat(),
                "import_delay_days": CONSUMPTION_IMPORT_DELAY_DAYS,
                "catchup_days": CONSUMPTION_CATCHUP_DAYS,
                "baseline_hour": baseline_start.isoformat() if baseline_start else None,
                "baseline_sum_kwh": round(baseline_sum, 6),
                "previous_last_imported_hour": last_start.isoformat() if last_start else None,
                "previous_last_sum_kwh": round(last_sum, 6) if last_start else None,
            }
            self._state_callback(last_sum if last_start is not None else None, base_attrs)

            metadata = {
                "has_mean": False,
                "mean_type": 0,
                "has_sum": True,
                "name": self._name,
                "source": RECORDER_DOMAIN if valid_entity_id(self._statistic_id) else DOMAIN,
                "statistic_id": self._statistic_id,
                "unit_of_measurement": UnitOfEnergy.KILO_WATT_HOUR,
                "unit_class": ENERGY_UNIT_CLASS,
            }
            _LOGGER.debug("%s: filled metadata statistics metadata=%s", prefix, metadata)

            # Fresh series only: import up to a year of history before the
            # current-month import continues the sums from it. Existing
            # series are never backfilled (their sums would be corrupted).
            if not existing_points and not self._backfill_attempted:
                self._backfill_attempted = True
                backfill_result = await self._async_backfill_history(
                    prefix=prefix,
                    metadata=metadata,
                    import_start_utc=import_start_utc,
                )
                if backfill_result is not None:
                    baseline_start, baseline_sum = backfill_result
                    last_start, last_sum = baseline_start, baseline_sum
                    base_attrs["baseline_hour"] = baseline_start.isoformat()
                    base_attrs["baseline_sum_kwh"] = round(baseline_sum, 6)
                    base_attrs["backfilled_history"] = True

            fetched = await self._fetch_hourly(
                self._account,
                import_start_utc,
                import_end_utc,
            )
            fetched_count = len(fetched) if isinstance(fetched, list) else 0
            if not fetched:
                baseline_imported = not existing_month_values_by_start
                if baseline_imported:
                    await self._async_add_month_baseline_statistic(
                        metadata=metadata,
                        import_start_utc=import_start_utc,
                        baseline_sum=baseline_sum,
                    )
                retained_sum = last_sum if last_start is not None else baseline_sum
                attrs = {
                    **base_attrs,
                    "last_update_success": True,
                    "last_update_message": "No current-month hourly rows returned by API yet",
                    "current_month_hourly_rows": 0,
                    "current_month_api_hourly_rows": 0,
                    "current_month_preserved_existing_hours": len(existing_month_values_by_start),
                    "current_month_baseline_imported": baseline_imported,
                    "current_month_zero_filled_hours": 0,
                    "current_month_imported_total_kwh": 0.0,
                    "api_data_through": None,
                    "hours_not_yet_available": max(
                        0,
                        int((import_end_utc - import_start_utc).total_seconds() // 3600),
                    ),
                }
                self._state_callback(retained_sum, attrs)
                _LOGGER.debug(
                    "%s: current-month hourly pull returned 0 rows for %s..%s",
                    prefix,
                    import_start_utc,
                    import_end_utc,
                )
                return

            api_measurements_by_start: dict[datetime, float] = {}
            api_measurement_starts: set[datetime] = set()
            skipped_seed_unparsed = 0
            skipped_seed_before_window = 0
            if isinstance(measurements_raw, list):
                for item in measurements_raw:
                    start_at = item.get("startAt")
                    if not start_at:
                        continue
                    start_utc = self._parse_api_start(start_at)
                    if start_utc is None:
                        skipped_seed_unparsed += 1
                        continue
                    if start_utc < import_start_utc or start_utc >= import_end_utc:
                        skipped_seed_before_window += 1
                        continue
                    value = self._parse_non_negative_kwh(
                        item.get("value"),
                        prefix=prefix,
                        label=f"seed-hourly:{start_utc.isoformat()}",
                    )
                    if value is None:
                        continue
                    api_measurements_by_start[start_utc] = value
                    api_measurement_starts.add(start_utc)

            skipped_additional_unparsed = 0
            skipped_additional_missing = 0
            skipped_additional_invalid = 0
            for item in fetched:
                start_at = item.get("startAt")
                if not start_at:
                    skipped_additional_missing += 1
                    continue
                start_utc = self._parse_api_start(start_at)
                if start_utc is None:
                    skipped_additional_unparsed += 1
                    continue
                if start_utc < import_start_utc or start_utc >= import_end_utc:
                    continue
                value = self._parse_non_negative_kwh(
                    item.get("value"),
                    prefix=prefix,
                    label=f"import-hourly:{start_utc.isoformat()}",
                )
                if value is None:
                    skipped_additional_invalid += 1
                    continue
                api_measurements_by_start[start_utc] = value
                api_measurement_starts.add(start_utc)

            api_data_through = max(api_measurement_starts) if api_measurement_starts else None
            preserved_existing_values_by_start: dict[datetime, float] = {}
            if api_data_through is not None:
                for start_utc, value in existing_month_values_by_start.items():
                    if start_utc > api_data_through:
                        continue
                    if start_utc in api_measurements_by_start:
                        continue
                    preserved_existing_values_by_start[start_utc] = value

            zero_filled_hours = 0
            if self._fill_missing_hours_as_zero and api_measurements_by_start:
                # Fill confirmed zero hours before truncation so days whose
                # gaps are legitimate (no production) are not discarded.
                zero_filled_hours = await self._async_fill_confirmed_zero_hours(
                    prefix=prefix,
                    measurements_by_start=api_measurements_by_start,
                    import_start_utc=import_start_utc,
                    today_local=dt_util.as_local(now_utc).date(),
                )
                api_measurement_starts.update(api_measurements_by_start)

            estimated_hours = 0
            if not self._fill_missing_hours_as_zero:
                # One hour the distributor never publishes must not stop every later day.
                estimated_hours = await self._async_fill_gaps_from_daily_totals(
                    prefix=prefix,
                    measurements_by_start=api_measurements_by_start,
                )

            api_measurements_by_start, truncated_from_day = self._truncate_incomplete_days(
                prefix=prefix,
                measurements_by_start=api_measurements_by_start,
                blocking_from_day=self._local_date(month_start_utc),
            )
            if truncated_from_day is not None:
                preserved_existing_values_by_start = {
                    start_utc: value
                    for start_utc, value in preserved_existing_values_by_start.items()
                    if self._local_date(start_utc) < truncated_from_day
                }
                api_measurement_starts = {
                    start_utc
                    for start_utc in api_measurement_starts
                    if self._local_date(start_utc) < truncated_from_day
                }
                api_measurements_by_start = {
                    start_utc: value
                    for start_utc, value in api_measurements_by_start.items()
                    if self._local_date(start_utc) < truncated_from_day
                }

            measurements_by_start: dict[datetime, float] = {}
            measurements_by_start.update(preserved_existing_values_by_start)
            measurements_by_start.update(api_measurements_by_start)

            total_measurements = len(measurements_by_start)
            api_data_through = max(api_measurement_starts) if api_measurement_starts else None
            _LOGGER.debug(
                "%s: consolidated current-month measurements total=%s fetched=%s preserved_existing=%s api_data_through=%s seed_skipped_outside_window=%s seed_skipped_unparsed=%s fetched_skipped_unparsed=%s fetched_skipped_missing=%s fetched_skipped_invalid=%s window=%s..%s",
                prefix,
                total_measurements,
                fetched_count,
                len(preserved_existing_values_by_start),
                api_data_through.isoformat() if api_data_through else None,
                skipped_seed_before_window,
                skipped_seed_unparsed,
                skipped_additional_unparsed,
                skipped_additional_missing,
                skipped_additional_invalid,
                import_start_utc,
                import_end_utc,
            )
            if not measurements_by_start:
                baseline_imported = not preserved_existing_values_by_start
                if baseline_imported:
                    await self._async_add_month_baseline_statistic(
                        metadata=metadata,
                        import_start_utc=import_start_utc,
                        baseline_sum=baseline_sum,
                    )
                retained_sum = last_sum if last_start is not None else baseline_sum
                attrs = {
                    **base_attrs,
                    "last_update_success": True,
                    "last_update_message": (
                        f"Incomplete hourly data detected from {truncated_from_day.isoformat()}; "
                        "skipped that day and later"
                        if truncated_from_day is not None
                        else "Current-month API rows were returned but none were parseable"
                    ),
                    "current_month_hourly_rows": 0,
                    "current_month_api_hourly_rows": 0,
                    "current_month_preserved_existing_hours": len(preserved_existing_values_by_start),
                    "current_month_baseline_imported": baseline_imported,
                    "current_month_zero_filled_hours": 0,
                    "current_month_imported_total_kwh": 0.0,
                    "api_data_through": None,
                    "truncated_from_day": truncated_from_day.isoformat() if truncated_from_day else None,
                    "hours_not_yet_available": max(
                        0,
                        int((import_end_utc - import_start_utc).total_seconds() // 3600),
                    ),
                }
                self._state_callback(retained_sum, attrs)
                _LOGGER.debug(
                    "%s: no hourly consumption data available after consolidation",
                    prefix,
                )
                return

            # Diagnostic-only comparison to help identify discrepancies with official app totals.
            await self._async_compare_hourly_vs_daily(
                prefix=prefix,
                measurements_by_start=measurements_by_start,
                import_end_utc=import_end_utc,
            )

            sorted_meas = sorted(measurements_by_start.items(), key=lambda item: item[0])
            _LOGGER.debug("%s: sorted measurements count=%s", prefix, len(sorted_meas))

            statistics = []
            running_sum = baseline_sum
            imported_month_total = 0.0
            reused_existing_points = 0
            mismatched_existing_points = 0
            max_existing_delta = 0.0
            sum_tolerance_kwh = 0.001

            for start_utc, val in sorted_meas:
                running_sum += val
                imported_month_total += val
                _LOGGER.debug(
                    "%s: prepared statistic start=%s value=%s running_sum=%s",
                    prefix,
                    start_utc,
                    val,
                    running_sum,
                )

                existing_sum = existing_month_sums_by_start.get(start_utc)
                if existing_sum is not None:
                    reused_existing_points += 1
                    point_delta = abs(existing_sum - running_sum)
                    if point_delta <= sum_tolerance_kwh:
                        continue

                    mismatched_existing_points += 1
                    if point_delta > max_existing_delta:
                        max_existing_delta = point_delta

                statistics.append({
                    "start": start_utc,
                    "state": running_sum,
                    "sum": running_sum,
                })

            _LOGGER.debug(
                "%s: prepared current-month statistics count=%s imported_month_total=%.6f baseline_sum=%.6f final_sum=%.6f",
                prefix,
                len(statistics),
                imported_month_total,
                baseline_sum,
                running_sum,
            )
            if reused_existing_points:
                _LOGGER.debug(
                    "%s: skipped %s recorder statistic point(s) that already exist for the current month",
                    prefix,
                    reused_existing_points,
                )
            if mismatched_existing_points:
                fingerprint = (
                    mismatched_existing_points,
                    round(max_existing_delta, 3),
                )
                if self._current_month_mismatch_fingerprint != fingerprint:
                    self._current_month_mismatch_fingerprint = fingerprint
                    _LOGGER.warning(
                        "%s: reconstructed current-month totals differ from %s existing recorder point(s) (max_delta=%.3f kWh). Re-importing corrected cumulative sums for those hours.",
                        prefix,
                        mismatched_existing_points,
                        max_existing_delta,
                    )
                else:
                    _LOGGER.debug(
                        "%s: current-month mismatch fingerprint unchanged (%s point(s), max_delta=%.3f kWh)",
                        prefix,
                        mismatched_existing_points,
                        max_existing_delta,
                    )

            last_imported_hour = sorted_meas[-1][0] if sorted_meas else None
            if api_data_through is None:
                hours_not_yet_available = max(
                    0,
                    int((import_end_utc - import_start_utc).total_seconds() // 3600),
                )
            else:
                hours_not_yet_available = max(
                    0,
                    int(
                        (
                            import_end_utc
                            - (api_data_through + timedelta(hours=1))
                        ).total_seconds()
                        // 3600
                    ),
                )

            attrs = {
                **base_attrs,
                "last_update_success": True,
                "last_update_message": (
                    f"Current month statistics synchronized; truncated from {truncated_from_day.isoformat()}"
                    if truncated_from_day is not None
                    else "Current month statistics synchronized"
                ),
                "current_month_hourly_rows": len(sorted_meas),
                "current_month_api_hourly_rows": len(api_measurement_starts),
                "current_month_new_statistics_rows": len(statistics),
                "current_month_existing_statistics_rows": reused_existing_points,
                "current_month_preserved_existing_hours": len(preserved_existing_values_by_start),
                "current_month_baseline_imported": False,
                "current_month_zero_filled_hours": zero_filled_hours,
                "current_month_estimated_hours": estimated_hours,
                "current_month_imported_total_kwh": round(imported_month_total, 6),
                "api_data_through": api_data_through.isoformat() if api_data_through else None,
                "truncated_from_day": truncated_from_day.isoformat() if truncated_from_day else None,
                "hours_not_yet_available": hours_not_yet_available,
                "last_imported_hour": last_imported_hour.isoformat() if last_imported_hour else None,
                "last_imported_sum_kwh": round(running_sum, 6),
            }

            if statistics:
                _LOGGER.debug(
                    "%s: importing current-month statistics metadata=%s statistics=%s",
                    prefix,
                    metadata,
                    statistics,
                )
                await self._async_add_statistics(metadata, statistics)
                self._state_callback(running_sum, attrs)
                _LOGGER.debug(
                    "%s: imported %d current-month statistics entries",
                    prefix,
                    len(statistics),
                )
            else:
                self._state_callback(running_sum, attrs)
                _LOGGER.debug("%s: no new statistics to add (running_sum=%s)", prefix, running_sum)

        except Exception as err:  # pylint: disable=broad-except
            _LOGGER.exception("%s: error importing consumption statistics: %s", prefix, err)
