"""Invoices, the bill that is building up and usage by period.

Pure functions: the query, parsing and arithmetic. Amounts are euros with taxes.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, timedelta
import logging
from typing import Any

from .tariffs import SPAIN, DailyUsage, Tariff, Usage

_LOGGER = logging.getLogger(__name__)

LEDGER = "SPAIN_ELECTRICITY_LEDGER"
# With fewer days than this, a weekend or one busy day would decide the whole estimate.
MIN_ESTIMATE_DAYS = 5

DETAILS_QUERY = """
query getBillingDetails($account: String!) {
  account(accountNumber: $account) {
    maximumRefund { amountDetails { amountAsMinorUnits } }
    requestRefundEligibility { canRequestRefund reason }
    payments(first: 5) { edges { node { amount paymentDate status } } }
    ledgers {
      ledgerType
      invoices(last: 13) { edges { node {
        firstIssued invoicedAmount scheduledPaymentDate earliestChargeAt latestChargeAt annulledBy { id }
      } } }
      latest: invoices(last: 1) { edges { node {
        transactions(first: 20) { edges { node { title amounts { grossDetails { amountAsMinorUnits } } } } }
      } } }
    }
    properties { electricitySupplyPoints { networkOperator { description emergencyNumber } } }
  }
}"""


@dataclass(frozen=True)
class Invoice:
    """An invoice. It covers the days from ``start`` up to, but not including, ``end``."""

    issued: date
    start: date
    end: date
    amount: float
    charge_date: date | None


@dataclass(frozen=True)
class Details:
    """The account's billing details. Invoices go from oldest to newest."""

    invoices: tuple[Invoice, ...]
    payments: tuple[tuple[date, float, str], ...]
    meter_rental: float
    refund: dict[str, Any] | None
    network_operator: dict[str, Any] | None


def _nodes(connection: dict | None) -> list[dict]:
    edges = (connection or {}).get("edges") or []
    return [edge["node"] for edge in edges if edge and edge.get("node")]


def _day(value: str) -> date:
    """Return the day in Spain of a date or a timestamp."""
    if len(value) == 10:
        return date.fromisoformat(value)
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(SPAIN).date()


def _invoice(node: dict) -> Invoice | None:
    """Return an invoice, or None if it was cancelled or lacks something we need."""
    try:
        if node.get("annulledBy"):
            return None
        charge = node.get("scheduledPaymentDate")
        return Invoice(
            issued=_day(node["firstIssued"]),
            start=_day(node["earliestChargeAt"]),
            end=_day(node["latestChargeAt"]),
            # The API counts what the customer owes as negative.
            amount=-node["invoicedAmount"] / 100,
            charge_date=_day(charge) if charge else None,
        )
    except (AttributeError, KeyError, TypeError, ValueError):
        _LOGGER.debug("Skipping an invoice without the expected data")
        return None


def parse_details(account: dict) -> Details:
    """Read the answer of DETAILS_QUERY, any part of which may be missing."""
    ledgers = account.get("ledgers") or []
    ledger = next((item for item in ledgers if item.get("ledgerType") == LEDGER), {})
    invoices = [invoice for node in _nodes(ledger.get("invoices")) if (invoice := _invoice(node))]
    lines = [line for node in _nodes(ledger.get("latest")) for line in _nodes(node.get("transactions"))]
    rental = sum(
        line["amounts"]["grossDetails"]["amountAsMinorUnits"] / 100
        for line in lines
        if line.get("title") == "Meter rental" and (line.get("amounts") or {}).get("grossDetails")
    )
    refund = (account.get("maximumRefund") or {}).get("amountDetails")
    eligibility = account.get("requestRefundEligibility") or {}
    points = [point for item in account.get("properties") or [] for point in item.get("electricitySupplyPoints") or []]
    operator = next((point["networkOperator"] for point in points if point.get("networkOperator")), None)
    return Details(
        invoices=tuple(sorted(invoices, key=lambda invoice: (invoice.issued, invoice.end))),
        payments=tuple(
            (_day(node["paymentDate"]), int(node["amount"]) / 100, node.get("status") or "")
            for node in _nodes(account.get("payments"))
        ),
        meter_rental=rental,
        refund=refund
        and {
            "amount": refund["amountAsMinorUnits"] / 100,
            "can_request": eligibility.get("canRequestRefund"),
            "reason": eligibility.get("reason"),
        },
        network_operator=operator
        and {"name": operator.get("description"), "phone": operator.get("emergencyNumber")},
    )


def invoice_history(details: Details, today: date) -> dict[str, Any] | None:
    """Return the invoices of the last year, newest first, and what they add up to."""
    recent = [invoice for invoice in details.invoices if invoice.issued > today - timedelta(days=365)]
    if not recent:
        return None
    return {
        "total": round(sum(invoice.amount for invoice in recent), 2),
        "invoices": [
            {
                "issued": invoice.issued.isoformat(),
                "from": invoice.start.isoformat(),
                "to": (invoice.end - timedelta(days=1)).isoformat(),
                "amount": round(invoice.amount, 2),
            }
            for invoice in reversed(recent)
        ],
    }


def latest_charge(details: Details) -> dict[str, Any] | None:
    """Return when the latest invoice is charged to the bank, and whether it was paid."""
    if not details.invoices:
        return None
    invoice = details.invoices[-1]
    paid = any(
        status == "CLEARED" and day >= invoice.issued and abs(amount - invoice.amount) < 0.005
        for day, amount, status in details.payments
    )
    return {
        "date": invoice.charge_date,
        "amount": round(invoice.amount, 2),
        "issued": invoice.issued.isoformat(),
        "paid": paid,
    }


def _next_month(day: date) -> date:
    """Return the same day of the next month, or its last day if it is shorter."""
    year, month = (day.year + 1, 1) if day.month == 12 else (day.year, day.month + 1)
    after = date(year + month // 12, month % 12 + 1, 1)
    return min(date(year, month, 1) + timedelta(days=day.day - 1), after - timedelta(days=1))


def running_bill(
    details: Details, tariff: Tariff, power_kw: tuple[float, float], daily: DailyUsage
) -> dict[str, Any] | None:
    """Return the cost since the last invoice, and what the next one could be.

    The estimate assumes that the rest of the month is like the days we know. Invoices
    cover about one month, but Octopus does not say when the next one ends.
    """
    if not details.invoices:
        return None
    start = details.invoices[-1].end
    usage = daily.between(start)
    # A day without the split by period cannot be priced, so the total would be too low.
    if usage is None or any(day >= start for day in daily.unsplit):
        return None
    energy = sum(price * kwh for price, kwh in zip(tariff.energy, usage.kwh, strict=True))
    fixed = sum(price * kw for price, kw in zip(tariff.power, power_kw, strict=True)) + tariff.daily_fee
    end = max(_next_month(start), usage.last_day + timedelta(days=1))
    days = (end - start).days
    estimate = energy / usage.days * days + fixed * days + details.meter_rental
    return {
        "cost": round(energy + fixed * usage.days, 2),
        "energy_cost": round(energy, 2),
        "power_cost": round(fixed * usage.days, 2),
        "kwh": round(sum(usage.kwh), 1),
        "days": usage.days,
        "first_day": start.isoformat(),
        "last_day": usage.last_day.isoformat(),
        "estimate": round(estimate, 2) if usage.days >= MIN_ESTIMATE_DAYS else None,
        "estimate_last_day": (end - timedelta(days=1)).isoformat(),
    }


def month_usage(daily: DailyUsage, today: date) -> dict[str, Any] | None:
    """Return this month's usage by period, next to last month's and the last day's."""
    if not daily.split:
        return None
    first = today.replace(day=1)
    before = first - timedelta(days=1)
    last_day = max(daily.split)

    def kwh(usage: Usage | None) -> tuple[float | None, ...]:
        return tuple(round(value, 2) for value in usage.kwh) if usage else (None, None, None)

    return {
        "month": kwh(daily.between(first)),
        "previous_month": kwh(daily.between(before.replace(day=1), before)),
        "latest": kwh(daily.between(last_day, last_day)),
        "last_day": last_day.isoformat(),
    }
