"""Compare the customer's tariff with the ones Octopus sells today.

Pure functions: queries, parsing and arithmetic. Prices include taxes. Each tariff is
charged for the same past usage, by 2.0TD period: P1 punta, P2 llano, P3 valle.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
import json
import re
from typing import Any
from zoneinfo import ZoneInfo

SPAIN = ZoneInfo("Europe/Madrid")
# Fewer days than this say little about a year.
MIN_DAYS = 30
# Meter registers of punta, llano and valle.
REGISTERS = ("1", "2", "3")
MARKET = "ESP_ELECTRICITY"
# Codes anyone can sign up for, such as OCTO3-2026-W52 or OCTORELAX-2026-W52-2YEARS.
# Partner offers (-UNICAJA) and business tariffs (B2B-) have other prefixes and endings.
PUBLIC_CODE = re.compile(r"[A-Z0-9]+-\d{4}-W\d{1,2}(-\d+YEARS?)?")

CATALOGUE_QUERY = """
query getTariffCatalogue {
  productsWithoutEstimates {
    marketName code displayName isHidden
    params { productType }
    prices { variableTermWithTaxes fixedTermWithTaxes dailyFeeWithTaxes surplusRate }
  }
}"""

# A year is at most 366 days of three rows, so it always fits in one page.
USAGE_QUERY = """
query getUsageByPeriod($account: String!, $start: DateTime!, $end: DateTime!) {
  account(accountNumber: $account) {
    properties {
      measurements(
        first: 1500, startAt: $start, endAt: $end, timezone: "Europe/Madrid"
        utilityFilters: [{electricityFilters: {readingFrequencyType: DAY_INTERVAL, readingDirection: CONSUMPTION}}]
      ) {
        edges { node {
          value
          ... on IntervalMeasurementType { startAt }
          metaData { utilityFilters { ... on ElectricityFiltersOutput { registerId } } }
        } }
      }
    }
  }
}"""


@dataclass(frozen=True)
class Tariff:
    """The prices of a tariff, with taxes."""

    code: str
    name: str
    energy: tuple[float, float, float]
    power: tuple[float, float]
    daily_fee: float = 0.0


@dataclass(frozen=True)
class Usage:
    """Energy taken from the grid in each period."""

    kwh: tuple[float, float, float]
    days: int
    first_day: date
    last_day: date


@dataclass(frozen=True)
class DailyUsage:
    """Usage by period of each day, and the days that came without that split."""

    split: dict[date, tuple[float, float, float]]
    unsplit: frozenset[date] = frozenset()

    def between(self, first: date = date.min, last: date = date.max) -> Usage | None:
        """Add up the days from ``first`` to ``last``, both included. None if there are none."""
        days = [day for day in self.split if first <= day <= last]
        if not days:
            return None
        punta, llano, valle = (sum(self.split[day][period] for day in days) for period in range(3))
        return Usage((punta, llano, valle), len(days), min(days), max(days))


def _prices(values: Any, count: int) -> tuple[float, ...] | None:
    """Return exactly ``count`` positive prices, or None."""
    try:
        prices = tuple(float(value) for value in values or ())
    except (TypeError, ValueError):
        return None
    return prices if len(prices) == count and all(price > 0 for price in prices) else None


def _tariff(code: Any, name: Any, energy: Any, power: Any, daily_fee: Any) -> Tariff | None:
    energy, power = _prices(energy, 3), _prices(power, 2)
    if not code or energy is None or power is None:
        return None
    return Tariff(code, name or code, energy, power, float(daily_fee or 0))


def parse_catalogue(products: list[dict] | None) -> list[Tariff]:
    """Return the home tariffs that anyone can choose and whose price is known.

    Left out: indexed tariffs (the price changes every hour), and those that pay for
    surplus energy, because they need solar panels or a battery.
    """
    tariffs = []
    for product in products or []:
        code, prices = product.get("code") or "", product.get("prices") or {}
        if (
            product.get("marketName") != MARKET
            or product.get("isHidden")
            or (product.get("params") or {}).get("productType") != "FIXED"
            or not PUBLIC_CODE.fullmatch(code)
            or float(prices.get("surplusRate") or 0) > 0
        ):
            continue
        tariff = _tariff(
            code,
            product.get("displayName"),
            prices.get("variableTermWithTaxes"),
            prices.get("fixedTermWithTaxes"),
            prices.get("dailyFeeWithTaxes"),
        )
        if tariff:
            tariffs.append(tariff)
    return tariffs


def contracted_power(contract: Mapping[str, Any]) -> tuple[float, float] | None:
    """Return the kW contracted for punta and valle, or None if it is not a 2.0TD contract."""
    kw = contract.get("contracted_power") or []
    if len(kw) < 2 or min(kw[:2]) <= 0 or any(kw[2:]):
        return None
    return (kw[0], kw[1])


def product_params(params: Any) -> dict[str, Any]:
    """Return a product's parameters, which come as JSON text."""
    try:
        result = json.loads(params)
    except (TypeError, ValueError):
        return {}
    return result if isinstance(result, dict) else {}


def current_tariff(contract: Mapping[str, Any] | None) -> Tariff | None:
    """Return the customer's own tariff, or None if it cannot be compared.

    That is the case for indexed tariffs, solar customers and access tariffs other than 2.0TD.
    """
    prices = (contract or {}).get("prices") or {}
    if (
        not contract
        or contract.get("product_type") != "FIXED"
        or contract.get("self_consumption")
        or (prices.get("surplus_rate") or 0) > 0
    ):
        return None
    return _tariff(
        contract.get("product_code"),
        contract.get("product_display_name"),
        prices.get("variable_term_with_taxes"),
        prices.get("fixed_term_with_taxes"),
        prices.get("daily_fee_with_taxes"),
    )


def parse_daily_usage(account: dict | None) -> DailyUsage:
    """Return each day's usage by period.

    Meter registers 1, 2 and 3 are the periods. Octopus sends some days, such as the
    first weeks of a contract, without that split: those are listed apart.
    """
    properties = (account or {}).get("properties") or []
    edges = ((properties[0] or {}).get("measurements") or {}).get("edges") if properties else None
    split: dict[date, list[float]] = {}
    unsplit = set()
    for edge in edges or []:
        node = edge["node"]
        day = date.fromisoformat(node["startAt"][:10])
        register = ((node.get("metaData") or {}).get("utilityFilters") or {}).get("registerId")
        if register in REGISTERS:
            split.setdefault(day, [0.0, 0.0, 0.0])[REGISTERS.index(register)] += float(node["value"])
        else:
            unsplit.add(day)
    return DailyUsage(
        {day: (kwh[0], kwh[1], kwh[2]) for day, kwh in split.items() if day not in unsplit}, frozenset(unsplit)
    )


def cost(tariff: Tariff, usage: Usage, power_kw: tuple[float, float]) -> float:
    """Return what a tariff costs for that usage, in euros with taxes."""
    energy = sum(price * kwh for price, kwh in zip(tariff.energy, usage.kwh, strict=True))
    power = sum(price * kw for price, kw in zip(tariff.power, power_kw, strict=True))
    return energy + (power + tariff.daily_fee) * usage.days


def compare(
    current: Tariff, others: list[Tariff], usage: Usage, power_kw: tuple[float, float]
) -> dict[str, Any] | None:
    """Rank the tariffs from cheapest to dearest for the customer's usage."""
    if usage.days < MIN_DAYS:
        return None
    others = [tariff for tariff in others if tariff.code != current.code]
    if not others:
        return None
    own_cost = cost(current, usage, power_kw)
    rows = [
        {
            "name": tariff.name,
            "code": tariff.code,
            "cost": round(cost(tariff, usage, power_kw), 2),
            "difference": round(cost(tariff, usage, power_kw) - own_cost, 2),
            "current": tariff is current,
        }
        for tariff in (current, *others)
    ]
    rows.sort(key=lambda row: (row["cost"], not row["current"]))
    return {
        # Positive: the best alternative would have cost less. Negative: the current one wins.
        "saving": 0.0 - min(row["difference"] for row in rows if not row["current"]),
        "cheapest": rows[0],
        "tariffs": rows,
        "first_day": usage.first_day.isoformat(),
        "last_day": usage.last_day.isoformat(),
        "days": usage.days,
        "punta_kwh": round(usage.kwh[0], 1),
        "llano_kwh": round(usage.kwh[1], 1),
        "valle_kwh": round(usage.kwh[2], 1),
    }
