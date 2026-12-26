from __future__ import annotations

import asyncio
import logging
from collections.abc import Awaitable, Callable, Iterable
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timedelta, time
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import CALLBACK_TYPE, HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError, ServiceValidationError
from homeassistant.helpers.event import async_track_point_in_utc_time
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.util import dt as dt_util

from .const import (
    AFTER_CHANGE_DURATION,
    AFTER_CHANGE_UPDATE_INTERVAL,
    CAR_UPDATE_INTERVAL,
    CHARGING_SESSIONS_INTERVAL,
    CHARGING_SESSIONS_SETTLE,
    CONSUMPTION_IMPORT_DELAY_DAYS,
    DAILY_USAGE_INTERVAL,
    DOMAIN,
    LOGIN_RETRY,
    NO_CAR_UPDATE_INTERVAL,
    PLAN_MAX_AGE,
    TARIFF_COMPARISON_DAYS,
    UPDATE_INTERVAL,
)
from .invoice_pdf import InvoicePdfManager
from .lib.billing import Details, invoice_history, latest_charge, month_usage, running_bill
from .lib.charging import (
    STATE_BOOSTING,
    STATE_READY,
    STATUS_BY_STATE,
    ChargeSession,
    ChargeSlot,
    ChargingDevice,
    last_finished,
)
from .lib.octopus_spain_fork import (
    OctopusApiError,
    OctopusLoginError,
    OctopusRefusedError,
    OctopusSpain,
    OctopusUnconfirmedError,
)

from .lib.tariffs import SPAIN, DailyUsage, Tariff, compare, contracted_power, current_tariff

_LOGGER = logging.getLogger(__name__)
PDF_REFRESH_BUFFER = timedelta(minutes=5)


def _parse_invoice_expiry(value: Any) -> datetime | None:
    """Parse a stored invoice PDF expiry into UTC."""
    if not value:
        return None
    parsed = dt_util.parse_datetime(str(value))
    if parsed is None:
        return None
    return dt_util.as_utc(parsed)


def _invoice_pdf_needs_refresh(invoice: dict[str, Any] | None) -> bool:
    """Return whether the invoice PDF URL is missing or close to expiry."""
    if not invoice:
        return True
    if not invoice.get("pdf"):
        return True
    expires_at = _parse_invoice_expiry(invoice.get("pdf_expires_at"))
    if expires_at is None:
        return True
    return expires_at <= dt_util.utcnow() + PDF_REFRESH_BUFFER


class OctopusCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """DataUpdateCoordinator for Octopus Spain accounts."""

    def __init__(
        self,
        hass: HomeAssistant,
        email: str | None,
        password: str | None,
        api_key: str | None,
        selected_accounts: list[str] | None = None,
    ) -> None:
        super().__init__(
            hass=hass,
            logger=_LOGGER,
            name="Octopus Spain",
            update_interval=timedelta(hours=UPDATE_INTERVAL),
        )
        self._api = OctopusSpain(email, password, api_key)
        self._data: dict[str, Any] = {}
        self._invoice_refreshing_accounts: set[str] = set()
        # Accounts the user chose to load; None/empty means "load them all".
        self._selected_accounts: set[str] | None = (
            set(selected_accounts) if selected_accounts else None
        )
        # Every account discovered on the last refresh (before filtering); used
        # by the sensor platform to clean up entities for deselected accounts.
        self.all_accounts: list[str] = []
        self.pdf_manager = InvoicePdfManager(hass)
        # The last answers that insights are worked out from, and when they were read.
        self._catalogue: tuple[date, list[Tariff]] | None = None
        self._usage: dict[str, tuple[datetime, DailyUsage]] = {}
        self._details: dict[str, Details] = {}

    @property
    def api(self) -> OctopusSpain:
        """The API client, shared so that every coordinator uses the same token."""
        return self._api

    async def _async_update_data(self) -> dict[str, Any]:
        if await self._api.login():
            self._data = {}
            all_accounts = await self._api.accounts()
            self.all_accounts = all_accounts
            accounts = self._select_accounts(all_accounts, self._selected_accounts)
            for account in accounts:
                acc = await self._api.account(account)
                # Download the PDF right away, while the presigned URL is fresh.
                await self._async_attach_local_pdf(account, acc)
                try:
                    acc["contract"] = await self._api.supply_points(account)
                except Exception:
                    _LOGGER.warning(
                        "Failed to fetch contract details for account %s",
                        account,
                        exc_info=True,
                    )
                    acc["contract"] = None
                acc.update(await self._async_insights(account, acc["contract"]))
                if "hourly_consumption" not in acc:
                    acc["hourly_consumption"] = await self._async_seed_hourly(
                        account, self._api.hourly_consumption
                    )
                if acc.get("has_solar_wallet") and "hourly_generation" not in acc:
                    acc["hourly_generation"] = await self._async_seed_hourly(
                        account, self._api.hourly_generation
                    )
                self._data[account] = acc
        return self._data

    async def _async_try(self, label: str, account: str, request: Awaitable[Any]) -> Any | None:
        """Read an extra. A failure is logged and must never stop the billing data."""
        try:
            return await request
        except OctopusApiError as err:
            _LOGGER.warning("Could not read the %s of account %s: %s", label, account, err)
        except Exception:
            _LOGGER.warning("Unexpected data in the %s of account %s", label, account, exc_info=True)
        return None

    async def _async_insights(self, account: str, contract: dict[str, Any] | None) -> dict[str, Any]:
        """Return what we work out from the usage and the invoices, one entry per sensor group.

        When something cannot be read, the last answer is kept and it is tried again in
        the next cycle.
        """
        now = dt_util.utcnow()
        midnight = now.astimezone(SPAIN).replace(hour=0, minute=0, second=0, microsecond=0)
        today = midnight.date()

        details = await self._async_try("billing details", account, self._api.billing_details(account))
        if details is not None:
            self._details[account] = details
        details = self._details.get(account)

        if contract:
            read_at, daily = self._usage.get(account, (None, None))
            if read_at is None or now - read_at >= DAILY_USAGE_INTERVAL or read_at.astimezone(SPAIN).date() != today:
                start = midnight - timedelta(days=TARIFF_COMPARISON_DAYS)
                found = await self._async_try(
                    "daily usage", account, self._api.daily_usage(account, start, midnight)
                )
                if found is not None:
                    self._usage[account] = (now, found)
                    daily = found
        else:
            daily = None

        insights: dict[str, Any] = {}
        if details is not None:
            insights["invoice_history"] = invoice_history(details, today)
            insights["latest_charge"] = latest_charge(details)
            insights["refund"] = details.refund
            insights["network_operator"] = details.network_operator
        if daily is not None:
            insights["month_usage"] = month_usage(daily, today)

        tariff, power = current_tariff(contract), contracted_power(contract or {})
        if tariff is None or power is None or daily is None:
            return insights
        if details is not None:
            insights["running_bill"] = running_bill(details, tariff, power, daily)
        if self._catalogue is None or self._catalogue[0] != today:
            catalogue = await self._async_try("tariff catalogue", account, self._api.tariff_catalogue())
            if catalogue is not None:
                self._catalogue = (today, catalogue)
        usage = daily.between()
        if self._catalogue is not None and usage is not None:
            insights["tariff_comparison"] = compare(tariff, self._catalogue[1], usage, power)
        return insights

    @staticmethod
    def _select_accounts(
        all_accounts: list[str], selected: set[str] | None
    ) -> list[str]:
        """Keep only the user-selected accounts, preserving discovery order.

        ``None`` means "no filter configured" → load every account (backward
        compatible with entries created before subscription selection existed).
        """
        return [
            account
            for account in all_accounts
            if selected is None or account in selected
        ]

    async def _async_seed_hourly(self, account: str, fetcher) -> list[dict[str, Any]]:
        """Fetch the initial small window of hourly measurements."""
        measurements: list[dict[str, Any]] = []
        today = dt_util.as_local(dt_util.utcnow()).date()
        end_day = today - timedelta(days=CONSUMPTION_IMPORT_DELAY_DAYS)
        start_day = end_day - timedelta(days=2)
        day_cursor = start_day
        while day_cursor < end_day:
            day_start = datetime.combine(day_cursor, time.min, dt_util.UTC)
            day_end = day_start + timedelta(days=1)
            try:
                fetched = await fetcher(account, start=day_start, end=day_end)
            except OctopusApiError as err:
                _LOGGER.warning(
                    "Seed fetch failed for account %s (%s..%s): %s",
                    account,
                    day_start,
                    day_end,
                    err,
                )
                fetched = []
            if fetched:
                measurements.extend(fetched)
            day_cursor += timedelta(days=1)
        return measurements

    async def _async_fetch_measurements(
        self,
        fetcher,
        label: str,
        account: str,
        start: datetime,
        end: datetime,
    ) -> list[dict[str, Any]]:
        """Run a lib fetcher, mapping API failures to an empty result.

        Callers (the statistics importer) treat "no rows" as "retry next
        cycle", so a typed OctopusApiError must not propagate past here.
        """
        try:
            return await fetcher(account, start=start, end=end)
        except OctopusApiError as err:
            _LOGGER.warning(
                "%s fetch failed for account %s (%s..%s): %s",
                label,
                account,
                start,
                end,
                err,
            )
            return []

    async def _async_attach_local_pdf(self, account: str, acc: dict[str, Any]) -> None:
        """Store the invoice PDF locally and expose its durable path/URL."""
        invoice = acc.get("last_invoice") if isinstance(acc, dict) else None
        if not isinstance(invoice, dict):
            return
        local = await self.pdf_manager.async_ensure_downloaded(account, invoice)
        invoice["local_path"] = local.get("local_path") if local else None
        invoice["local_url"] = local.get("local_url") if local else None

    async def async_fetch_hourly_consumption(
        self,
        account: str,
        start: datetime,
        end: datetime,
    ) -> list[dict[str, Any]]:
        """Fetch hourly consumption for a specific range."""
        return await self._async_fetch_measurements(
            self._api.hourly_consumption, "Hourly consumption", account, start, end
        )

    async def async_fetch_daily_consumption(
        self,
        account: str,
        start: datetime,
        end: datetime,
    ) -> list[dict[str, Any]]:
        """Fetch daily consumption for a specific range."""
        return await self._async_fetch_measurements(
            self._api.daily_consumption, "Daily consumption", account, start, end
        )

    async def async_fetch_hourly_generation(
        self,
        account: str,
        start: datetime,
        end: datetime,
    ) -> list[dict[str, Any]]:
        """Fetch hourly solar generation (export) for a specific range."""
        return await self._async_fetch_measurements(
            self._api.hourly_generation, "Hourly generation", account, start, end
        )

    async def async_fetch_daily_generation(
        self,
        account: str,
        start: datetime,
        end: datetime,
    ) -> list[dict[str, Any]]:
        """Fetch daily solar generation (export) for a specific range."""
        return await self._async_fetch_measurements(
            self._api.daily_generation, "Daily generation", account, start, end
        )

    async def async_refresh_account_invoice(self, account: str) -> bool:
        """Refresh billing data for a single account without reloading consumption."""
        if account in self._invoice_refreshing_accounts:
            return False

        self._invoice_refreshing_accounts.add(account)
        try:
            current = self._data.get(account, {})
            current_invoice = current.get("last_invoice", {}) if isinstance(current, dict) else {}
            current_pdf = current_invoice.get("pdf")

            try:
                refreshed = await self._api.account(account)
                if not refreshed:
                    return False

                refreshed_invoice = (
                    refreshed.get("last_invoice", {}) if isinstance(refreshed, dict) else {}
                )
                refreshed_pdf = refreshed_invoice.get("pdf")
                refreshed_needs_retry = _invoice_pdf_needs_refresh(refreshed_invoice)
                current_needs_refresh = _invoice_pdf_needs_refresh(current_invoice)

                if refreshed_needs_retry and (
                    refreshed_pdf == current_pdf or current_needs_refresh
                ):
                    _LOGGER.debug(
                        "Invoice refresh for %s returned a stale or expiring PDF URL; retrying with fresh login",
                        account,
                    )
                    relogged = await self._api.account(account, force_login=True)
                    if relogged:
                        refreshed = relogged
                        refreshed_invoice = (
                            refreshed.get("last_invoice", {})
                            if isinstance(refreshed, dict)
                            else {}
                        )
            except Exception:
                _LOGGER.warning(
                    "Invoice refresh for account %s failed", account, exc_info=True
                )
                return False

            if refreshed_invoice.get("id") is None:
                # The API returned the empty fallback payload; keep the data
                # we already have instead of clobbering it with None values.
                _LOGGER.debug(
                    "Invoice refresh for %s returned no invoice data; keeping current data",
                    account,
                )
                return False

            merged = {**current, **refreshed}
            for preserved_key in ("hourly_consumption", "hourly_generation", "contract"):
                if preserved_key in current and preserved_key not in merged:
                    merged[preserved_key] = current[preserved_key]

            await self._async_attach_local_pdf(account, merged)

            new_data = dict(self._data)
            new_data[account] = merged
            self._data = new_data
            self.async_set_updated_data(new_data)
            return True
        finally:
            self._invoice_refreshing_accounts.discard(account)

    async def async_download_invoice(self, account: str) -> bool:
        """Force a (re-)download of the account's latest invoice PDF."""
        current = self._data.get(account)
        if not isinstance(current, dict):
            _LOGGER.warning("Cannot download invoice: unknown account %s", account)
            return False

        invoice = current.get("last_invoice") or {}
        if _invoice_pdf_needs_refresh(invoice):
            # The stored presigned URL is stale; fetch a fresh one first.
            await self.async_refresh_account_invoice(account)
            current = self._data.get(account) or {}
            invoice = current.get("last_invoice") or {}

        local = await self.pdf_manager.async_ensure_downloaded(
            account, invoice, force=True
        )
        if local is None:
            return False

        invoice["local_path"] = local["local_path"]
        invoice["local_url"] = local["local_url"]
        new_data = dict(self._data)
        new_data[account] = {**current, "last_invoice": invoice}
        self._data = new_data
        self.async_set_updated_data(new_data)
        return True


@dataclass(frozen=True, slots=True)
class CarData:
    """What is known about one car or charger. ``slots`` is None when the plan is unknown."""

    account: str
    device: ChargingDevice
    slots: tuple[ChargeSlot, ...] | None
    last_charge: ChargeSession | None


@dataclass(slots=True)
class _Remembered:
    """Answers kept between refreshes for one car."""

    slots: tuple[ChargeSlot, ...] | None = None
    slots_at: datetime | None = None
    sessions: list[ChargeSession] = field(default_factory=list)
    sessions_at: datetime | None = None
    state: str | None = None
    state_changed_at: datetime | None = None


@dataclass(frozen=True, slots=True)
class _Change:
    """A change that Octopus accepted but a refresh has not shown yet."""

    apply: Callable[[ChargingDevice], ChargingDevice]
    until: datetime


# Why Octopus refuses a boost, and the message that explains it.
_REFUSALS = {
    "BC_DEVICE_NOT_YET_LIVE": "car_not_ready",
    "BC_DEVICE_RETIRED": "car_not_ready",
    "BC_DEVICE_SUSPENDED": "smart_control_paused",
    "BC_DEVICE_DISCONNECTED": "car_not_plugged_in",
    "BC_DEVICE_NOT_AT_HOME": "car_not_plugged_in",
    "BC_BOOST_CHARGE_IN_PROGRESS": "already_boosting",
    "BC_DEVICE_FULLY_CHARGED": "car_full",
    "BC_TARGET_SOC_NOT_ABOVE_CURRENT": "target_already_reached",
}


def _explain(err: OctopusApiError) -> HomeAssistantError:
    """Turn a failed change into a message for the user."""
    if isinstance(err, OctopusUnconfirmedError):
        key = "unconfirmed"
    elif isinstance(err, OctopusRefusedError):
        key = next((_REFUSALS[item] for item in err.reasons if item in _REFUSALS), "refused")
    else:
        key = "not_sent"
    return HomeAssistantError(
        translation_domain=DOMAIN, translation_key=key, translation_placeholders={"reason": str(err)}
    )


class OctopusIntelligentCoordinator(DataUpdateCoordinator[dict[str, CarData]]):
    """Smart charging (Intelligent Octopus Go) data, by device id.

    Separate from the billing coordinator: it refreshes more often, and its
    failures must never affect billing or consumption.
    """

    def __init__(
        self,
        hass: HomeAssistant,
        entry: ConfigEntry,
        api: OctopusSpain,
        accounts: Callable[[], Iterable[str]],
    ) -> None:
        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name="Octopus Spain smart charging",
            update_interval=CAR_UPDATE_INTERVAL,
        )
        self.data = {}
        self._api = api
        self._accounts = accounts
        self._remembered: dict[str, _Remembered] = {}
        self._unknown_states: set[str] = set()
        self._cancel_slot_timer: CALLBACK_TYPE | None = None
        self._changes: dict[tuple[str, str], _Change] = {}
        self._changed_at: datetime | None = None
        # One change at a time, so that each one starts from the result of the last.
        self._write_lock = asyncio.Lock()

    async def _async_update_data(self) -> dict[str, CarData]:
        data: dict[str, CarData] = {}
        try:
            for account in list(self._accounts()):
                for device in await self._api.charging_devices(account):
                    data[device.id] = await self._async_car(account, device)
        except OctopusLoginError as err:
            raise UpdateFailed(str(err), retry_after=LOGIN_RETRY.total_seconds()) from err
        except OctopusApiError as err:
            raise UpdateFailed(str(err)) from err
        # Once a car has been seen, keep looking for it even if an answer omits it.
        if self._changed_at and dt_util.utcnow() - self._changed_at < AFTER_CHANGE_DURATION:
            self.update_interval = AFTER_CHANGE_UPDATE_INTERVAL
        else:
            self.update_interval = CAR_UPDATE_INTERVAL if self._remembered else NO_CAR_UPDATE_INTERVAL
        self._schedule_slot_timer(data)
        return data

    async def _async_car(self, account: str, device: ChargingDevice) -> CarData:
        """Read the plan and the last charge of a car, keeping recent answers on failure."""
        now = dt_util.utcnow()
        memory = self._remembered.setdefault(device.id, _Remembered())
        if device.state not in STATUS_BY_STATE and device.state not in self._unknown_states:
            self._unknown_states.add(device.state)
            _LOGGER.warning("Unknown car state %s; please report it so it can be added", device.state)

        try:
            memory.slots, memory.slots_at = await self._api.planned_charges(device.id), now
        except OctopusApiError as err:
            # Often the limit of 5 requests a minute, which the Octopus app shares.
            _LOGGER.debug("Could not read the planned charges: %s", err)
            if memory.slots_at is None or now - memory.slots_at > PLAN_MAX_AGE:
                memory.slots = None

        # A change of state can mean that a charge has just ended.
        if memory.state != device.state:
            memory.state, memory.state_changed_at = device.state, now
        if (
            memory.sessions_at is None
            or now - memory.sessions_at >= CHARGING_SESSIONS_INTERVAL
            or now - memory.state_changed_at <= CHARGING_SESSIONS_SETTLE
        ):
            try:
                memory.sessions = await self._api.charging_sessions(account, device.id)
                memory.sessions_at = now
            except OctopusApiError as err:
                _LOGGER.debug("Could not read the charging sessions: %s", err)

        last_charge = last_finished(memory.sessions, memory.slots, now)
        return CarData(account, self._with_changes(device), memory.slots, last_charge)

    def _with_changes(self, device: ChargingDevice) -> ChargingDevice:
        """Show accepted changes until a refresh confirms them, or for a few minutes.

        Without this, a control would jump back to its old value until Octopus
        returns the new one.
        """
        now = dt_util.utcnow()
        for key, change in list(self._changes.items()):
            if key[0] != device.id:
                continue
            changed = change.apply(device)
            if changed == device or now >= change.until:
                del self._changes[key]
            else:
                device = changed
        return device

    async def _async_change(
        self,
        device_id: str,
        kind: str,
        request: Awaitable[None],
        apply: Callable[[ChargingDevice], ChargingDevice],
    ) -> None:
        """Send a change, show it at once and refresh to see what it did."""
        self._changed_at = now = dt_util.utcnow()
        try:
            await request
        except OctopusApiError as err:
            # What we show may be outdated, or the change may have worked after all.
            await self.async_request_refresh()
            raise _explain(err) from err
        self._changes[device_id, kind] = _Change(apply, now + AFTER_CHANGE_DURATION)
        car = self.data[device_id]
        self.data[device_id] = replace(car, device=apply(car.device))
        self.async_update_listeners()

    async def async_set_goal(
        self, device_id: str, *, target: float | None = None, ready_by: time | None = None
    ) -> None:
        """Change the target, the ready-by time or both, keeping the rest."""
        async with self._write_lock:
            device = self.data[device_id].device
            goal, limits = device.goal, device.limits
            if goal is None or limits is None:
                raise ServiceValidationError(translation_domain=DOMAIN, translation_key="goal_not_supported")
            if target is not None:
                if not limits.lowest <= target <= limits.highest or (target - limits.lowest) % limits.step:
                    raise ServiceValidationError(
                        translation_domain=DOMAIN,
                        translation_key="target_not_allowed",
                        translation_placeholders={
                            "lowest": f"{limits.lowest:g}",
                            "highest": f"{limits.highest:g}",
                            "step": f"{limits.step:g}",
                        },
                    )
                goal = replace(goal, target=target)
            if ready_by is not None:
                if ready_by not in limits.times:
                    raise ServiceValidationError(
                        translation_domain=DOMAIN,
                        translation_key="time_not_allowed",
                        translation_placeholders={
                            "first": f"{limits.times[0]:%H:%M}",
                            "last": f"{limits.times[-1]:%H:%M}",
                        },
                    )
                goal = replace(goal, ready_by=ready_by)
            await self._async_change(
                device_id,
                "goal",
                self._api.set_charge_goal(device_id, goal),
                lambda item, goal=goal: replace(item, goal=goal),
            )
        await self.async_request_refresh()

    async def async_set_smart_control(self, device_id: str, enabled: bool) -> None:
        """Pause or resume smart charging."""
        async with self._write_lock:
            await self._async_change(
                device_id,
                "smart_control",
                self._api.set_smart_control(device_id, enabled),
                lambda item: replace(item, suspended=not enabled),
            )
        await self.async_request_refresh()

    async def async_start_boost(
        self, device_id: str, *, end_time: datetime | None = None, target: int | None = None
    ) -> None:
        """Charge now at the normal price, until a time, a battery level or the car's limit."""
        async with self._write_lock:
            await self._async_change(
                device_id,
                "boost",
                self._api.start_boost(device_id, end_time=end_time, target=target),
                lambda item: replace(item, state=STATE_BOOSTING),
            )
        await self.async_request_refresh()

    async def async_stop_boost(self, device_id: str) -> None:
        """Stop charging now and go back to the smart schedule."""
        async with self._write_lock:
            await self._async_change(
                device_id,
                "boost",
                self._api.stop_boost(device_id),
                lambda item: replace(item, state=STATE_READY) if item.state == STATE_BOOSTING else item,
            )
        await self.async_request_refresh()

    @callback
    def _schedule_slot_timer(self, data: dict[str, CarData]) -> None:
        """Update the entities at the exact time the next slot starts or ends."""
        self._stop_slot_timer()
        if self._shutdown_requested:
            return
        now = dt_util.utcnow()
        times = [
            moment
            for car in data.values()
            for slot in car.slots or ()
            for moment in (slot.start, slot.end)
            if moment > now
        ]
        if times:
            self._cancel_slot_timer = async_track_point_in_utc_time(
                self.hass, self._async_slot_changed, min(times)
            )

    @callback
    def _async_slot_changed(self, _now: datetime) -> None:
        self._cancel_slot_timer = None
        self.async_update_listeners()
        self._schedule_slot_timer(self.data)

    @callback
    def _stop_slot_timer(self) -> None:
        if self._cancel_slot_timer is not None:
            self._cancel_slot_timer()
            self._cancel_slot_timer = None

    async def async_shutdown(self) -> None:
        """Stop refreshing and cancel the slot timer."""
        self._stop_slot_timer()
        await super().async_shutdown()
