"""Tests for invoices, the running bill and usage by period, with invented amounts."""

from datetime import date, datetime, timedelta
from pathlib import Path
import shutil

from homeassistant.setup import async_setup_component
from homeassistant.util import dt as dt_util
import pytest
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from custom_components.octopus_spain_fork.lib import billing
from custom_components.octopus_spain_fork.lib.tariffs import DailyUsage, Tariff

TARIFF = Tariff("X", "X", (0.3, 0.2, 0.1), (0.1, 0.1))
POWER = (5.0, 5.0)


def _invoice_node(issued: str, start: str, end: str, cents: int, charge: str | None = None, **changes) -> dict:
    return {
        "node": {
            "firstIssued": f"{issued}T23:30:00+00:00",
            "invoicedAmount": -cents,
            "scheduledPaymentDate": charge,
            "earliestChargeAt": f"{start}T23:00:00+00:00",
            "latestChargeAt": f"{end}T23:00:00Z",
            "annulledBy": None,
            **changes,
        }
    }


ACCOUNT = {
    "maximumRefund": {"amountDetails": {"amountAsMinorUnits": 1250}},
    "requestRefundEligibility": {"canRequestRefund": True, "reason": None},
    "payments": {"edges": [{"node": {"amount": "5000", "paymentDate": "2026-01-20", "status": "CLEARED"}}]},
    "ledgers": [
        {"ledgerType": "OTHER", "invoices": {"edges": []}},
        {
            "ledgerType": billing.LEDGER,
            "invoices": {
                "edges": [
                    _invoice_node("2025-01-05", "2024-11-30", "2024-12-31", 9900),
                    _invoice_node("2025-12-11", "2025-11-09", "2025-12-09", 4000, "2025-12-20"),
                    _invoice_node("2026-01-11", "2025-12-09", "2026-01-09", 5000, "2026-01-20"),
                    _invoice_node("2026-01-11", "2025-12-09", "2026-01-09", 7000, annulledBy={"id": 1}),
                    _invoice_node("2026-01-12", "2025-12-09", "2026-01-09", 0, invoicedAmount=None),
                ]
            },
            "latest": {
                "edges": [
                    {
                        "node": {
                            "transactions": {
                                "edges": [
                                    {"node": {"title": title, "amounts": {"grossDetails": {"amountAsMinorUnits": cents}}}}
                                    for title, cents in (("Electricity", 4900), ("Meter rental", 100))
                                ]
                            }
                        }
                    }
                ]
            },
        },
    ],
    "properties": [{"electricitySupplyPoints": [{"networkOperator": {"description": "Grid", "emergencyNumber": "900"}}]}],
}
DETAILS = billing.parse_details(ACCOUNT)


def _daily(first: date, days: int, unsplit: frozenset = frozenset()) -> DailyUsage:
    """1 kWh in punta, 2 in llano and 3 in valle each day: 1 euro of energy."""
    return DailyUsage({first + timedelta(days=day): (1.0, 2.0, 3.0) for day in range(days)}, unsplit)


def test_details():
    # 23:00 UTC is already the next day in Spain.
    assert DETAILS.invoices[-1] == billing.Invoice(
        date(2026, 1, 12), date(2025, 12, 10), date(2026, 1, 10), 50.0, date(2026, 1, 20)
    )
    assert len(DETAILS.invoices) == 3
    assert DETAILS.meter_rental == 1.0
    assert DETAILS.refund == {"amount": 12.5, "can_request": True, "reason": None}
    assert DETAILS.network_operator == {"name": "Grid", "phone": "900"}


@pytest.mark.parametrize("account", [{}, {"ledgers": None, "payments": None, "properties": [{}]}])
def test_missing_details(account):
    details = billing.parse_details(account)
    assert details == billing.Details((), (), 0, None, None)
    assert billing.invoice_history(details, date(2026, 1, 20)) is None
    assert billing.latest_charge(details) is None
    assert billing.running_bill(details, TARIFF, POWER, _daily(date(2026, 1, 1), 9)) is None


def test_history_is_the_last_year_newest_first():
    history = billing.invoice_history(DETAILS, date(2026, 1, 20))
    assert history["total"] == 90.0
    assert history["invoices"][0] == {"issued": "2026-01-12", "from": "2025-12-10", "to": "2026-01-09", "amount": 50.0}
    assert len(history["invoices"]) == 2


def test_charge_is_paid_only_by_a_cleared_payment_of_that_amount():
    assert billing.latest_charge(DETAILS) == {
        "date": date(2026, 1, 20), "amount": 50.0, "issued": "2026-01-12", "paid": True
    }
    for payment in ((date(2026, 1, 20), 50.0, "PENDING"), (date(2026, 1, 20), 40.0, "CLEARED"), (date(2025, 12, 20), 50.0, "CLEARED")):
        details = billing.Details(DETAILS.invoices, (payment,), 0, None, None)
        assert billing.latest_charge(details)["paid"] is False


def test_running_bill():
    """Ten days at 1 euro of energy and 1 of power, then 31 days and the meter."""
    bill = billing.running_bill(DETAILS, TARIFF, POWER, _daily(date(2026, 1, 1), 19))
    assert (bill["cost"], bill["energy_cost"], bill["power_cost"], bill["kwh"], bill["days"]) == (20.0, 10.0, 10.0, 60.0, 10)
    assert (bill["first_day"], bill["last_day"], bill["estimate_last_day"]) == ("2026-01-10", "2026-01-19", "2026-02-09")
    assert bill["estimate"] == 63.0


def test_running_bill_waits_for_enough_days():
    assert billing.running_bill(DETAILS, TARIFF, POWER, _daily(date(2026, 1, 1), 13))["estimate"] is None
    assert billing.running_bill(DETAILS, TARIFF, POWER, _daily(date(2026, 1, 1), 9)) is None


def test_running_bill_grows_with_a_long_period():
    bill = billing.running_bill(DETAILS, TARIFF, POWER, _daily(date(2026, 1, 10), 40))
    assert bill["estimate"] == 81.0 and bill["estimate_last_day"] == "2026-02-18"


def test_running_bill_is_not_guessed_with_days_that_cannot_be_priced():
    assert billing.running_bill(DETAILS, TARIFF, POWER, _daily(date(2026, 1, 10), 9, frozenset({date(2026, 1, 19)}))) is None


@pytest.mark.parametrize(
    ("day", "expected"),
    [
        (date(2026, 1, 10), date(2026, 2, 10)),
        (date(2026, 1, 31), date(2026, 2, 28)),
        (date(2026, 11, 15), date(2026, 12, 15)),
        (date(2026, 12, 31), date(2027, 1, 31)),
    ],
)
def test_next_month(day, expected):
    assert billing._next_month(day) == expected


def test_month_usage():
    usage = billing.month_usage(_daily(date(2025, 12, 30), 12), date(2026, 1, 12))
    assert usage == {
        "month": (10.0, 20.0, 30.0), "previous_month": (2.0, 4.0, 6.0), "latest": (1.0, 2.0, 3.0), "last_day": "2026-01-10"
    }
    # On the first days of a month its readings are not published yet.
    assert billing.month_usage(_daily(date(2025, 12, 30), 2), date(2026, 1, 2))["month"] == (None, None, None)
    assert billing.month_usage(DailyUsage({}), date(2026, 1, 2)) is None


@pytest.fixture
async def automation(hass, tmp_path, freezer):
    """Start one of the notice blueprints and collect what it says."""
    hass.config.config_dir = str(tmp_path)
    await hass.config.async_set_time_zone("Europe/Madrid")
    said: list[str] = []

    async def start(name: str, **inputs) -> list[str]:
        path = f"octopus_spain_fork/{name}.yaml"
        copy = tmp_path / "blueprints" / "automation" / path
        copy.parent.mkdir(parents=True)
        shutil.copy(Path(__file__).parents[1] / "blueprints" / "automation" / path, copy)
        assert await async_setup_component(hass, "persistent_notification", {})
        config = {"use_blueprint": {"path": path, "input": inputs}}
        assert await async_setup_component(hass, "automation", {"automation": config})
        await hass.async_block_till_done()
        return said

    hass.bus.async_listen("call_service", lambda event: said.append(event.data["service_data"]["message"]) if event.data["service"] == "create" else None)
    yield start
    entities = hass.states.async_entity_ids("automation")
    await hass.services.async_call("automation", "turn_off", {"entity_id": entities}, blocking=True)


async def test_new_invoice_is_announced_once(hass, automation):
    entity = "sensor.charge"

    async def show(state: str, **attributes) -> None:
        hass.states.async_set(entity, state, attributes)
        await hass.async_block_till_done()

    await show("2026-01-20", issued="2026-01-12", amount=50.0)
    said = await automation("new_invoice", charge_entity=entity)
    await show("unavailable")
    await show("2026-01-20", issued="2026-01-12", amount=50.0)
    assert said == []
    await show("2026-02-20", issued="2026-02-12", amount=61.5)
    assert said == ["Importe: 61.50 €. Se cobrará el 20/02/2026."]
    await show("unknown", issued="2026-03-12", amount=10.0)
    assert said[1:] == ["Importe: 10.00 €."]


@pytest.mark.parametrize(("renewal", "count"), [("2026-03-01", 1), ("2026-03-02", 0), ("unknown", 0)])
async def test_contract_renewal_notice(hass, automation, freezer, renewal, count):
    freezer.move_to(datetime(2026, 1, 30, 9, 59, tzinfo=dt_util.get_time_zone("Europe/Madrid")))
    hass.states.async_set("sensor.renewal", renewal)
    said = await automation("contract_renewal", renewal_entity="sensor.renewal")
    freezer.tick(61)
    async_fire_time_changed(hass)
    await hass.async_block_till_done()
    assert len(said) == count
    if count:
        assert said[0].startswith("Se renueva el 01/03/2026, dentro de 30 días.")
