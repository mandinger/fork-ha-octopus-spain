import asyncio
import base64
from datetime import datetime, timedelta, time, timezone
import json
import logging
from typing import Any, Optional
from urllib.parse import parse_qs, urlparse

import aiohttp
from python_graphql_client import GraphqlClient
from homeassistant.util import dt as dt_util

from .billing import DETAILS_QUERY, Details, parse_details
from .charging import (
    BOOST_MUTATION,
    DEVICES_QUERY,
    PLANNED_QUERY,
    SESSIONS_QUERY,
    SET_GOAL_MUTATION,
    SMART_CONTROL_MUTATION,
    ChargeGoal,
    ChargeSession,
    ChargeSlot,
    ChargingDevice,
    goal_input,
    parse_devices,
    parse_sessions,
    parse_slots,
)
from .tariffs import (
    CATALOGUE_QUERY,
    USAGE_QUERY,
    DailyUsage,
    Tariff,
    parse_catalogue,
    parse_daily_usage,
    product_params,
)

GRAPH_QL_ENDPOINT = "https://api.oees-kraken.energy/v1/graphql/"
SOLAR_WALLET_LEDGER = "SOLAR_WALLET_LEDGER"
ELECTRICITY_LEDGER = "SPAIN_ELECTRICITY_LEDGER"
# Page size for the paginated measurements query. Large windows paginate via
# pageInfo.endCursor instead of silently truncating at the first page.
MEASUREMENTS_PAGE = 1500
# Tokens last about an hour. Renew them this long before they expire.
TOKEN_RENEW_BEFORE = timedelta(minutes=5)
READ_TIMEOUT_SECONDS = 30
EXPIRED_TOKEN_CODES = {"KT-CT-1120", "KT-CT-1124"}
NO_DEVICE_CODE = "KT-CT-4301"

_LOGGER = logging.getLogger(__name__)


class OctopusApiError(Exception):
    """Error returned by the Octopus GraphQL API (a response with no usable data)."""

    def __init__(self, message: str = "", codes: set[str] | None = None) -> None:
        super().__init__(message)
        self.codes = codes or set()


class OctopusLoginError(OctopusApiError):
    """Octopus did not accept the login."""


class OctopusRefusedError(OctopusApiError):
    """Octopus refused a change. ``reasons`` holds its reason codes, if it gave any."""

    def __init__(self, message: str, codes: set[str], reasons: list[str]) -> None:
        super().__init__(message, codes)
        self.reasons = reasons


class OctopusUnconfirmedError(OctopusApiError):
    """A change was sent but Octopus did not answer: it may or may not have worked."""


def _refusal_reasons(response: Any) -> list[str]:
    """Return the BC_... reasons that come with a refused boost charge."""
    errors = (response.get("errors") if isinstance(response, dict) else None) or []
    extensions = [error.get("extensions") or {} for error in errors if isinstance(error, dict)]
    return [reason for item in extensions for reason in item.get("boostChargeRefusalReasons") or []]


def _error_codes(response: Any) -> set[str]:
    """Return the Kraken error codes (KT-CT-...) of a GraphQL response."""
    errors = (response.get("errors") if isinstance(response, dict) else None) or []
    codes = {(error.get("extensions") or {}).get("errorCode") for error in errors if isinstance(error, dict)}
    return codes - {None}


def _expires_soon(token: str) -> bool:
    """Tell whether a Kraken token (a JWT) is about to expire.

    A token that cannot be read is kept until Kraken rejects it.
    """
    try:
        payload = token.split(".")[1]
        expiry = json.loads(base64.urlsafe_b64decode(payload + "=" * (-len(payload) % 4)))["exp"]
        return expiry - datetime.now(timezone.utc).timestamp() <= TOKEN_RENEW_BEFORE.total_seconds()
    except (IndexError, KeyError, TypeError, ValueError):
        return False


def _error_message(response: Any) -> str:
    """Summarize the errors of a GraphQL response for exceptions/logs."""
    if not isinstance(response, dict):
        return "Octopus API returned no response"
    errors = response.get("errors") or []
    if errors:
        return "; ".join(
            error.get("message", "") for error in errors if isinstance(error, dict)
        )
    return "Octopus API returned no data"


def _empty_account_payload(
    solar_wallet: Optional[float] = None,
    octopus_credit: Optional[float] = None,
) -> dict:
    """Fallback account payload used when billing data cannot be fetched."""
    return {
        'solar_wallet': solar_wallet,
        'octopus_credit': octopus_credit,
        'has_solar_wallet': False,
        'billing': None,
        'payment_forecast': None,
        'last_invoice': {
            # Primary value and mirrors
            'amount': None,
            'invoiced_amount': None,
            # Totals
            'gross_total': None,
            'net_total': None,
            'tax_total': None,
            # Dates and identifiers
            'issued': None,
            'earliest_charge_at': None,
            'pdf': None,
            'pdf_expires_at': None,
            'id': None,
            # Legacy fields kept for compatibility
            'start': None,
            'end': None,
        }
    }


def cents_to_eur(value) -> Optional[float]:
    """Convert an API monetary value in cents to euros."""
    try:
        return float(value) / 100 if value is not None else None
    except (TypeError, ValueError):
        return None


def _to_local_date_str(iso_str: Optional[str]) -> Optional[str]:
    """Parse an ISO8601 datetime string and return local date (YYYY-MM-DD).

    - Accepts timezone-aware or naive inputs; naive treated as UTC.
    - Returns a string for JSON-serializable HA attributes.
    """
    if not iso_str:
        return None
    try:
        dt: Optional[datetime] = dt_util.parse_datetime(iso_str)
        if dt is None:
            # Fallback for strict fromisoformat and trailing Z
            iso_norm = iso_str.replace("Z", "+00:00")
            dt = datetime.fromisoformat(iso_norm)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        dt_local = dt_util.as_local(dt)
        return dt_local.date().isoformat()
    except Exception:  # pragma: no cover - robust to any parse edge
        _LOGGER.debug("Failed to parse datetime '%s' for local date", iso_str, exc_info=True)
        try:
            # Last ditch: return the first 10 chars if it looks like a date
            return iso_str[:10]
        except Exception:
            return None


def _parse_presigned_url_expiry(url: Optional[str]) -> Optional[str]:
    """Return the UTC expiration timestamp for a presigned URL."""
    if not url:
        return None

    try:
        parsed = urlparse(url)
        query = parse_qs(parsed.query)
        issued_raw = query.get("X-Amz-Date", [None])[0]
        expires_raw = query.get("X-Amz-Expires", [None])[0]
        if not issued_raw or not expires_raw:
            return None

        issued_at = datetime.strptime(issued_raw, "%Y%m%dT%H%M%SZ").replace(
            tzinfo=timezone.utc
        )
        expires_at = issued_at + timedelta(seconds=int(expires_raw))
        return expires_at.isoformat()
    except (TypeError, ValueError):
        _LOGGER.debug("Unable to parse presigned URL expiry from %s", url, exc_info=True)
        return None


class OctopusSpain:
    def __init__(self, email, password, apikey):
        self._email = email
        self._password = password
        self._apikey = apikey
        self._token = None
        self._login_lock = asyncio.Lock()

    async def ensure_token(self, rejected: str | None = None) -> bool:
        """Log in unless there is a token that stays valid for a few more minutes.

        ``rejected`` is a token Kraken no longer accepts. One login runs at a time,
        because Kraken allows few of them and blocks users who exceed the limit.
        """
        async with self._login_lock:
            token = self._token
            if token is not None and token != rejected and not _expires_soon(token):
                return True
            return await self.login()

    async def _read(self, query: str, variables: dict, field: str) -> Any:
        """Run a query and return one field of its data.

        Raises OctopusApiError when the field is missing. An expired token is renewed
        and the query sent once more, which is only safe because queries change nothing.
        """
        rejected = None
        try:
            async with asyncio.timeout(READ_TIMEOUT_SECONDS):
                while True:
                    if not await self.ensure_token(rejected):
                        raise OctopusLoginError("Octopus did not accept the login")
                    token = self._token
                    client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers={"authorization": token})
                    response = await client.execute_async(query, variables)
                    if rejected is not None or not _error_codes(response) & EXPIRED_TOKEN_CODES:
                        break
                    rejected = token
        except (aiohttp.ClientError, TimeoutError, ValueError) as err:
            raise OctopusApiError(f"Octopus did not answer ({type(err).__name__})") from err

        value = ((response if isinstance(response, dict) else {}).get("data") or {}).get(field)
        if value is None:
            raise OctopusApiError(_error_message(response), _error_codes(response))
        return value

    async def charging_devices(self, account: str) -> list[ChargingDevice]:
        """Return the account's cars and chargers; an empty list when it has none."""
        try:
            return parse_devices(await self._read(DEVICES_QUERY, {"account": account}, "devices"))
        except OctopusApiError as err:
            if NO_DEVICE_CODE in err.codes:
                return []
            raise

    async def planned_charges(self, device_id: str) -> tuple[ChargeSlot, ...]:
        """Return a device's planned charges. Kraken allows 5 of these a minute."""
        return parse_slots(await self._read(PLANNED_QUERY, {"device": device_id}, "flexPlannedDispatches"))

    async def charging_sessions(self, account: str, device_id: str) -> list[ChargeSession]:
        """Return a device's latest charging sessions."""
        variables = {"account": account, "device": device_id}
        return parse_sessions(await self._read(SESSIONS_QUERY, variables, "devices"))

    async def tariff_catalogue(self) -> list[Tariff]:
        """Return the home tariffs that Octopus sells today."""
        return parse_catalogue(await self._read(CATALOGUE_QUERY, {}, "productsWithoutEstimates"))

    async def billing_details(self, account: str) -> Details:
        """Return the account's invoices, payments and grid company."""
        return parse_details(await self._read(DETAILS_QUERY, {"account": account}, "account"))

    async def daily_usage(self, account: str, start: datetime, end: datetime) -> DailyUsage:
        """Return each day's usage in punta, llano and valle."""
        variables = {"account": account, "start": start.isoformat(), "end": end.isoformat()}
        return parse_daily_usage(await self._read(USAGE_QUERY, variables, "account"))

    async def _write(self, mutation: str, change: dict, field: str) -> None:
        """Send a change to Octopus, once.

        It is never repeated, not even after a timeout or an expired token, because the
        first one may have worked. Raises unless Octopus confirms the change.
        """
        try:
            async with asyncio.timeout(READ_TIMEOUT_SECONDS):
                if not await self.ensure_token():
                    raise OctopusLoginError("Octopus did not accept the login")
        except (aiohttp.ClientError, TimeoutError, ValueError) as err:
            raise OctopusApiError(f"Octopus did not answer ({type(err).__name__})") from err

        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers={"authorization": self._token})
        try:
            async with asyncio.timeout(READ_TIMEOUT_SECONDS):
                response = await client.execute_async(mutation, {"input": change})
        except (aiohttp.ClientError, TimeoutError, ValueError) as err:
            raise OctopusUnconfirmedError(f"Octopus did not answer ({type(err).__name__})") from err

        result = ((response if isinstance(response, dict) else {}).get("data") or {}).get(field)
        if not result:
            raise OctopusRefusedError(
                _error_message(response), _error_codes(response), _refusal_reasons(response)
            )

    async def set_charge_goal(self, device_id: str, goal: ChargeGoal) -> None:
        """Change the target and the ready-by time, for every day of the week."""
        await self._write(SET_GOAL_MUTATION, goal_input(device_id, goal), "setDevicePreferences")

    async def set_smart_control(self, device_id: str, enabled: bool) -> None:
        """Pause or resume smart charging."""
        change = {"deviceId": device_id, "action": "UNSUSPEND" if enabled else "SUSPEND"}
        await self._write(SMART_CONTROL_MUTATION, change, "updateDeviceSmartControl")

    async def start_boost(
        self, device_id: str, *, end_time: datetime | None = None, target: int | None = None
    ) -> None:
        """Charge now, until a time, a battery level or the car's own limit."""
        change: dict[str, Any] = {"deviceId": device_id, "action": "BOOST"}
        if end_time is not None:
            change["endTime"] = end_time.replace(second=0, microsecond=0).isoformat()
        elif target is not None:
            change["targetSocPercentage"] = target
        await self._write(BOOST_MUTATION, change, "updateBoostCharge")

    async def stop_boost(self, device_id: str) -> None:
        """Stop charging now and go back to the smart schedule."""
        change = {"deviceId": device_id, "action": "CANCEL"}
        await self._write(BOOST_MUTATION, change, "updateBoostCharge")

    async def login(self):
        mutation = """
           mutation obtainKrakenToken($input: ObtainJSONWebTokenInput!) {
              obtainKrakenToken(input: $input) {
                token
              }
            }
        """
        if self._apikey is None:
            variables = {"input": {"email": self._email, "password": self._password}}
        else:
            variables = {"input": {"APIKey": self._apikey}}

        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT)
        response = await client.execute_async(mutation, variables)

        if "errors" in response:
            return False

        self._token = response["data"]["obtainKrakenToken"]["token"]
        return True

    async def regenerate_api_key(self) -> str | None:
        """Generate a new API key for the authenticated user.

        Returns the generated key when successful, otherwise None.
        """
        if self._token is None:
            if not await self.login():
                return None

        mutation = """
            mutation regenerateSecretKey {
              regenerateSecretKey {
                key
              }
            }
        """
        headers = {"authorization": self._token}
        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers=headers)
        response = await client.execute_async(mutation)
        if "errors" in response:
            _LOGGER.error("GraphQL errors while regenerating API key: %s", response["errors"])
            return None

        return (
            response.get("data", {})
            .get("regenerateSecretKey", {})
            .get("key")
        )

    async def accounts(self):
        query = """
             query getAccountNames{
                viewer {
                    accounts {
                        ... on Account {
                            number
                        }
                    }
                }
            }
            """

        headers = {"authorization": self._token}
        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers=headers)
        response = await client.execute_async(query)

        return list(map(lambda a: a["number"], response["data"]["viewer"]["accounts"]))

    async def account_choices(self) -> list[dict[str, Optional[str]]]:
        """Return the user's accounts enriched with address/CUPS for the setup picker.

        One round-trip fetches every account's first property address and first
        electricity supply point (CUPS + tariff name), mirroring the
        single-supply-point handling in ``supply_points``. Each entry has a
        ``number`` (used as the selection value) and a human-readable ``label``.
        Falls back to bare account numbers if the enriched query returns nulls
        or errors, so the config flow never breaks on a partial API response.
        """
        if self._token is None and not await self.login():
            _LOGGER.error("Unable to fetch account choices due to login failure")
            return []

        query = """
            query getAccountChoices {
              viewer {
                accounts {
                  ... on Account {
                    number
                    properties {
                      address
                      electricitySupplyPoints {
                        cups
                        activeAgreement {
                          product {
                            displayName
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
        """

        try:
            headers = {"authorization": self._token}
            client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers=headers)
            response = await client.execute_async(query)
            accounts = (
                ((response or {}).get("data") or {}).get("viewer") or {}
            ).get("accounts")
            if not accounts:
                raise OctopusApiError(_error_message(response))

            choices: list[dict[str, Optional[str]]] = []
            for account in accounts:
                if not isinstance(account, dict):
                    continue
                number = account.get("number")
                if not number:
                    continue
                choices.append(self._build_account_choice(number, account))
            if not choices:
                raise OctopusApiError("No accounts returned")
            return choices
        except Exception:  # noqa: BLE001 - degrade to numbers-only on any failure
            _LOGGER.warning(
                "Falling back to account numbers for the setup picker; "
                "enriched account query failed",
                exc_info=True,
            )
            return [{"number": number, "label": number} for number in await self.accounts()]

    @staticmethod
    def _build_account_choice(number: str, account: dict) -> dict[str, Optional[str]]:
        """Build a picker entry from an account's first property/supply point."""
        address: Optional[str] = None
        cups: Optional[str] = None
        product: Optional[str] = None
        for prop in account.get("properties") or []:
            if not isinstance(prop, dict):
                continue
            if address is None:
                address = prop.get("address")
            points = [p for p in (prop.get("electricitySupplyPoints") or []) if isinstance(p, dict)]
            if points:
                supply_point = points[0]
                cups = supply_point.get("cups")
                agreement = supply_point.get("activeAgreement") or {}
                product = (agreement.get("product") or {}).get("displayName")
                address = prop.get("address") or address
                break

        label_parts = [number]
        if address:
            label_parts.append(address)
        if cups:
            label_parts.append(f"CUPS {cups}")
        label = " · ".join(label_parts)
        if product:
            label = f"{label} ({product})"

        return {
            "number": number,
            "label": label,
            "address": address,
            "cups": cups,
            "product": product,
        }

    async def hourly_consumption(
        self,
        account: str,
        start: Optional[datetime] = None,
        end: Optional[datetime] = None,
    ):
        return await self._consumption(
            account=account,
            reading_frequency_type="HOUR_INTERVAL",
            start=start,
            end=end,
        )

    async def daily_consumption(
        self,
        account: str,
        start: Optional[datetime] = None,
        end: Optional[datetime] = None,
    ):
        return await self._consumption(
            account=account,
            reading_frequency_type="DAY_INTERVAL",
            start=start,
            end=end,
        )

    async def hourly_generation(
        self,
        account: str,
        start: Optional[datetime] = None,
        end: Optional[datetime] = None,
    ):
        return await self._consumption(
            account=account,
            reading_frequency_type="HOUR_INTERVAL",
            start=start,
            end=end,
            reading_direction="GENERATION",
        )

    async def daily_generation(
        self,
        account: str,
        start: Optional[datetime] = None,
        end: Optional[datetime] = None,
    ):
        return await self._consumption(
            account=account,
            reading_frequency_type="DAY_INTERVAL",
            start=start,
            end=end,
            reading_direction="GENERATION",
        )

    async def _consumption(
        self,
        account: str,
        reading_frequency_type: str,
        start: Optional[datetime] = None,
        end: Optional[datetime] = None,
        reading_direction: str = "CONSUMPTION",
    ):
        api_timezone = self._api_timezone_name()
        query = """
            query getMeasurements(
                $account: String!,
                $startAt: DateTime!,
                $endAt: DateTime!,
                $first: Int!,
                $after: String,
                $utilityFilters: [UtilityFiltersInput!],
                $timezone: String
                ) {
                account(accountNumber: $account) {
                    properties {
                    id
                    measurements(
                        first: $first,
                        after: $after,
                        utilityFilters: $utilityFilters,
                        startAt: $startAt,
                        endAt: $endAt,
                        timezone: $timezone
                    ) {
                        pageInfo {
                        hasNextPage
                        endCursor
                        }
                        edges {
                        node {
                            value
                            unit
                            ... on IntervalMeasurementType {
                            startAt
                            endAt
                            }
                        }
                        }
                    }
                    }
                }
            }
        """

        if self._token is None:
            if not await self.login():
                _LOGGER.error(
                    "Unable to fetch %s consumption for account %s due to login failure",
                    reading_frequency_type.lower(),
                    account,
                )
                return []

        tz = timezone.utc
        now_utc = datetime.now(tz)

        if end is None:
            end_local = datetime.combine(now_utc.date() + timedelta(days=1), time.min, tzinfo=tz)
        else:
            end_local = end if end.tzinfo else end.replace(tzinfo=tz)
            end_local = end_local.astimezone(tz)

        if start is None:
            default_start = now_utc.date() - timedelta(days=1)
            start_local = datetime.combine(default_start, time.min, tzinfo=tz)
        else:
            start_local = start if start.tzinfo else start.replace(tzinfo=tz)
            start_local = start_local.astimezone(tz)

        if start_local >= end_local:
            _LOGGER.debug(
                "Skipping %s consumption request for account %s because start %s >= end %s",
                reading_frequency_type.lower(),
                account,
                start_local,
                end_local,
            )
            return []

        start_utc = start_local.astimezone(timezone.utc)
        end_utc = end_local.astimezone(timezone.utc)

        def to_utc_iso_z(dt: datetime) -> str:
            return dt.isoformat(timespec="milliseconds").replace("+00:00", "Z")

        variables = {
            "account": account,
            "startAt": to_utc_iso_z(start_utc),
            "endAt": to_utc_iso_z(end_utc),
            "first": MEASUREMENTS_PAGE,
            "after": None,
            "timezone": api_timezone,
            "utilityFilters": [
                {
                    "electricityFilters": {
                        "readingDirection": reading_direction,
                        "readingFrequencyType": reading_frequency_type,
                    }
                }
            ],
        }
        headers = {"authorization": self._token}
        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers=headers)

        results: list[dict] = []
        while True:
            response = await client.execute_async(query, variables)
            if not isinstance(response, dict):
                raise OctopusApiError(
                    f"No response fetching {reading_frequency_type.lower()} "
                    f"{reading_direction.lower()} for account {account}"
                )

            # Field-level errors can come alongside usable partial data; only
            # fail when there is no account payload at all. The API can also
            # return {"data": null} without an "errors" key (issue #29).
            errors = response.get("errors")
            account_data = (response.get("data") or {}).get("account") or {}
            if not account_data:
                raise OctopusApiError(_error_message(response))
            if errors:
                _LOGGER.debug(
                    "Partial GraphQL errors fetching %s %s for account %s (continuing with partial data): %s",
                    reading_frequency_type.lower(),
                    reading_direction.lower(),
                    account,
                    errors,
                )

            props = account_data.get("properties") or []
            if not props:
                _LOGGER.warning(
                    "No properties returned in %s consumption response for account %s",
                    reading_frequency_type.lower(),
                    account,
                )
                return results
            try:
                connection = props[0]["measurements"]
                edges = connection["edges"]
            except (KeyError, IndexError, TypeError) as err:
                _LOGGER.error(
                    "Unexpected %s consumption response format for account %s: %s",
                    reading_frequency_type.lower(),
                    account,
                    err,
                )
                _LOGGER.debug(
                    "%s consumption raw response for account %s: %s",
                    reading_frequency_type,
                    account,
                    response,
                )
                return results

            results.extend(
                {
                    "value": edge["node"]["value"],
                    "unit": edge["node"]["unit"],
                    "startAt": edge["node"].get("startAt"),
                    "endAt": edge["node"].get("endAt"),
                }
                for edge in edges
            )

            page_info = connection.get("pageInfo") or {}
            if not page_info.get("hasNextPage"):
                break
            variables["after"] = page_info.get("endCursor")
            if not variables["after"]:
                break

        _LOGGER.debug(
            "%s %s query for account %s executed. Start=%s End=%s Timezone=%s Rows=%s",
            reading_frequency_type,
            reading_direction,
            account,
            variables["startAt"],
            variables["endAt"],
            api_timezone,
            len(results),
        )

        if not results:
            _LOGGER.debug(
                "%s consumption response returned 0 measurements for account %s",
                reading_frequency_type,
                account,
            )
        return results

    @staticmethod
    def _api_timezone_name() -> str:
        """Return the IANA timezone name to request measurements in."""
        default_tz = getattr(dt_util, "DEFAULT_TIME_ZONE", None)
        timezone_name = getattr(default_tz, "key", None)
        if not timezone_name and default_tz is not None:
            timezone_name = str(default_tz)
        if not timezone_name:
            return "Etc/GMT"
        return timezone_name.replace('"', "")

    async def account(self, account: str, *, force_login: bool = False):
        # Ensure we're authenticated (mirror logic from hourly_consumption)
        if force_login:
            self._token = None
        if self._token is None:
            if not await self.login():
                _LOGGER.error(
                    "Unable to fetch billing info for account %s due to login failure",
                    account,
                )
                return _empty_account_payload()

        query = """
            query ($account: String!) {
              account(accountNumber: $account) {
                billingOptions {
                  currentBillingPeriodStartDate
                  currentBillingPeriodEndDate
                  nextBillingDate
                  isFixed
                  periodStartDay
                }
                ledgers {
                  ledgerType
                  balance
                  invoices(last: 1) {
                    edges {
                      node {
                        id
                        invoicedAmount
                        earliestChargeAt
                        firstIssued
                        pdfUrl
                        totalCharges {
                          grossTotal
                          netTotal
                          taxTotal
                        }
                      }
                    }
                  }
                }
              }
            }
        """
        headers = {"authorization": self._token}
        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers=headers)
        response = await client.execute_async(query, {"account": account})
        if not isinstance(response, dict):
            _LOGGER.error(
                "Failed to fetch billing info for account %s: no response from API",
                account,
            )
            return _empty_account_payload()

        # Field-level GraphQL errors come with partial data alongside them;
        # only give up when there is no usable account payload at all. The
        # API can also return {"data": null} or {"data": {"account": null}}
        # without an "errors" key; chained .get(..., {}) does not protect
        # against explicit nulls (see issue #29).
        errors = response.get("errors")
        account_data = (response.get("data") or {}).get("account") or {}
        if not account_data:
            _LOGGER.error(
                "Failed to fetch billing info for account %s: %s",
                account,
                errors or "null data",
            )
            return _empty_account_payload()
        if errors:
            _LOGGER.debug(
                "Partial GraphQL errors fetching billing info for account %s (continuing with partial data): %s",
                account,
                errors,
            )

        billing_options = account_data.get("billingOptions") or {}
        billing = {
            "period_start": billing_options.get("currentBillingPeriodStartDate"),
            "period_end": billing_options.get("currentBillingPeriodEndDate"),
            "next_billing_date": billing_options.get("nextBillingDate"),
            "is_fixed": billing_options.get("isFixed"),
            "period_start_day": billing_options.get("periodStartDay"),
        } if billing_options else None

        # Fetched separately: the field errors (KT-CT-3949) on accounts
        # without forecastable payments and must not poison billing data.
        payment_forecast = await self.payment_forecast(account)

        ledgers = account_data.get("ledgers") or []
        if not isinstance(ledgers, list):
            _LOGGER.error(
                "Billing info ledgers payload unexpected for account %s: %s",
                account,
                type(ledgers).__name__,
            )
            ledgers = []
        ledgers = [ledger for ledger in ledgers if isinstance(ledger, dict)]
        electricity = next(filter(lambda x: x.get('ledgerType') == ELECTRICITY_LEDGER, ledgers), None)
        solar_wallet = next(filter(lambda x: x.get('ledgerType') == SOLAR_WALLET_LEDGER, ledgers), None)
        has_solar_wallet = solar_wallet is not None
        if solar_wallet is None:
            solar_wallet = {'balance': 0}

        if not electricity:
            _LOGGER.warning(
                "Electricity ledger not found in billing info for account %s (ledgers: %s)",
                account,
                [ledger.get('ledgerType') for ledger in ledgers],
            )
            return _empty_account_payload()

        invs = electricity.get("invoices") or {}
        invoices = invs.get("edges") or []

        try:
            bal_preview = float(electricity.get("balance")) / 100.0
        except Exception:
            bal_preview = None
        _LOGGER.debug(
            "Billing ledger for %s: ledgerType=%s balance_eur=%s invoices_edges=%s keys=%s",
            account,
            electricity.get('ledgerType'),
            bal_preview,
            len(invoices) if isinstance(invoices, list) else 'n/a',
            list(electricity.keys()),
        )

        if len(invoices) == 0:
            # Ledgers are valid even without invoices: keep the balances.
            payload = _empty_account_payload(
                solar_wallet=(float(solar_wallet.get("balance", 0)) / 100),
                octopus_credit=(float(electricity.get("balance", 0)) / 100),
            )
            payload["has_solar_wallet"] = has_solar_wallet
            payload["billing"] = billing
            payload["payment_forecast"] = payment_forecast
            return payload

        invoice = invoices[0].get("node", {}) if isinstance(invoices[0], dict) else {}

        # Los timedelta son bastante chapuzas, habrá que arreglarlo
        # Parse monetary values (API returns cents) and dates
        invoiced_amount_cents = invoice.get("invoicedAmount")
        charges = invoice.get("totalCharges") or {}
        gross_cents = charges.get("grossTotal")
        net_cents = charges.get("netTotal")
        tax_cents = charges.get("taxTotal")

        def parse_iso_date(value: Optional[str]) -> Optional[str]:
            # Keep name for compatibility but use timezone-aware local conversion
            return _to_local_date_str(value)

        return {
            "solar_wallet": (float(solar_wallet.get("balance", 0)) / 100),
            "octopus_credit": (float(electricity.get("balance", 0)) / 100),
            "has_solar_wallet": has_solar_wallet,
            "billing": billing,
            "payment_forecast": payment_forecast,
            "last_invoice": {
                # State (euros): prefer invoicedAmount as the main amount
                "amount": cents_to_eur(gross_cents),
                # New fields from invoices API (euros)
                "invoiced_amount": cents_to_eur(invoiced_amount_cents),
                "gross_total": cents_to_eur(gross_cents),
                "net_total": cents_to_eur(net_cents),
                "tax_total": cents_to_eur(tax_cents),
                # Dates (parsed to date)
                "issued": parse_iso_date(invoice.get("firstIssued")),
                "earliest_charge_at": parse_iso_date(invoice.get("earliestChargeAt")),
                "pdf": invoice.get("pdfUrl"),
                "pdf_expires_at": _parse_presigned_url_expiry(invoice.get("pdfUrl")),
                "id": invoice.get("id"),
            },
        }

    async def payment_forecast(self, account: str) -> Optional[dict]:
        """Fetch the next forecasted payment for the account.

        Kept out of the main billing query on purpose: Kraken raises
        KT-CT-3949 for accounts without forecastable payments, and a
        field-level error here must never affect billing data.
        Returns {"amount": eur, "date": str} or None.
        """
        if self._token is None:
            if not await self.login():
                _LOGGER.warning(
                    "Unable to fetch payment forecast for account %s due to login failure",
                    account,
                )
                return None

        query = """
            query getPaymentForecast($account: String!) {
              account(accountNumber: $account) {
                paginatedPaymentForecast(first: 1) {
                  edges {
                    node {
                      amount
                      date
                    }
                  }
                }
              }
            }
        """
        headers = {"authorization": self._token}
        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers=headers)
        response = await client.execute_async(query, {"account": account})
        if not isinstance(response, dict):
            _LOGGER.warning(
                "Failed to fetch payment forecast for account %s: no response from API",
                account,
            )
            return None

        errors = response.get("errors") or []
        if errors:
            error_codes = {
                (error.get("extensions") or {}).get("errorCode")
                for error in errors
                if isinstance(error, dict)
            }
            if error_codes == {"KT-CT-3949"}:
                # Expected for accounts where forecasts are unavailable.
                _LOGGER.debug(
                    "Payment forecast unavailable for account %s (KT-CT-3949)",
                    account,
                )
            else:
                _LOGGER.warning(
                    "Failed to fetch payment forecast for account %s: %s",
                    account,
                    errors,
                )
            return None

        account_data = (response.get("data") or {}).get("account") or {}
        forecast_edges = (account_data.get("paginatedPaymentForecast") or {}).get("edges") or []
        forecast_node = (forecast_edges[0] or {}).get("node") if forecast_edges else None
        if not isinstance(forecast_node, dict):
            return None
        return {
            "amount": cents_to_eur(forecast_node.get("amount")),
            "date": forecast_node.get("date"),
        }

    async def supply_points(self, account: str) -> Optional[dict]:
        """Fetch contract/tariff details for the account's electricity supply point.

        Returns a normalized dict for the first supply point of the first
        property (multi-CUPS accounts are not yet supported), or None when the
        data cannot be fetched.
        """
        if self._token is None:
            if not await self.login():
                _LOGGER.error(
                    "Unable to fetch supply points for account %s due to login failure",
                    account,
                )
                return None

        query = """
            query getSupplyPoints($account: String!) {
              account(accountNumber: $account) {
                properties {
                  address
                  electricitySupplyPoints {
                    cups
                    status
                    selfConsumption
                    supplierChangeInProgress
                    activeAgreement {
                      validFrom
                      validTo
                      product {
                        code
                        displayName
                        fullName
                        params
                        prices {
                          variableTerm
                          variableTermWithTaxes
                          variableTermUnits
                          fixedTerm
                          fixedTermWithTaxes
                          fixedTermUnits
                          dailyFee
                          dailyFeeWithTaxes
                          surplusRate
                          surplusRateUnits
                          marginTerm
                        }
                      }
                      details {
                        contractualMaxPower
                      }
                    }
                  }
                }
              }
            }
        """
        headers = {"authorization": self._token}
        client = GraphqlClient(endpoint=GRAPH_QL_ENDPOINT, headers=headers)
        response = await client.execute_async(query, {"account": account})
        if not isinstance(response, dict):
            _LOGGER.warning(
                "Failed to fetch supply points for account %s: no response from API",
                account,
            )
            return None

        errors = response.get("errors")
        account_data = (response.get("data") or {}).get("account") or {}
        if not account_data:
            _LOGGER.warning(
                "Failed to fetch supply points for account %s: %s",
                account,
                errors or "null data",
            )
            return None
        if errors:
            _LOGGER.debug(
                "Partial GraphQL errors fetching supply points for account %s (continuing with partial data): %s",
                account,
                errors,
            )

        properties = account_data.get("properties") or []
        supply_point = None
        address = None
        for prop in properties:
            points = (prop or {}).get("electricitySupplyPoints") or []
            points = [point for point in points if isinstance(point, dict)]
            if points:
                supply_point = points[0]
                address = prop.get("address")
                if len(points) > 1 or len(properties) > 1:
                    _LOGGER.debug(
                        "Account %s has multiple properties/supply points; using the first one",
                        account,
                    )
                break
        if supply_point is None:
            _LOGGER.debug("No electricity supply points returned for account %s", account)
            return None

        agreement = supply_point.get("activeAgreement") or {}
        product = agreement.get("product") or {}
        prices = product.get("prices") or {}
        details = agreement.get("details") or {}

        def to_float_list(values) -> list[float]:
            result = []
            for value in values or []:
                try:
                    result.append(float(value))
                except (TypeError, ValueError):
                    continue
            return result

        def to_float(value) -> Optional[float]:
            try:
                return float(value) if value is not None else None
            except (TypeError, ValueError):
                return None

        return {
            "address": address,
            "cups": supply_point.get("cups"),
            "status": supply_point.get("status"),
            "self_consumption": supply_point.get("selfConsumption"),
            "supplier_change_in_progress": supply_point.get("supplierChangeInProgress"),
            "valid_from": _to_local_date_str(agreement.get("validFrom")),
            "valid_to": _to_local_date_str(agreement.get("validTo")),
            "product_code": product.get("code"),
            "product_display_name": product.get("displayName"),
            "product_full_name": product.get("fullName"),
            "product_type": product_params(product.get("params")).get("product_type"),
            "next_product_code": product_params(product.get("params")).get("rollover_product_code"),
            "prices": {
                "variable_term": to_float_list(prices.get("variableTerm")),
                "variable_term_with_taxes": to_float_list(prices.get("variableTermWithTaxes")),
                "variable_term_units": prices.get("variableTermUnits"),
                "fixed_term": to_float_list(prices.get("fixedTerm")),
                "fixed_term_with_taxes": to_float_list(prices.get("fixedTermWithTaxes")),
                "fixed_term_units": prices.get("fixedTermUnits"),
                "daily_fee": to_float(prices.get("dailyFee")),
                "daily_fee_with_taxes": to_float(prices.get("dailyFeeWithTaxes")),
                "surplus_rate": to_float(prices.get("surplusRate")),
                "surplus_rate_units": prices.get("surplusRateUnits"),
                "margin_term": to_float(prices.get("marginTerm")),
            },
            "contracted_power": to_float_list(details.get("contractualMaxPower")),
        }
