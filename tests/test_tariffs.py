"""Tests for the tariff comparison: response shapes from a real account, invented usage."""

from datetime import date, timedelta
from types import SimpleNamespace

import pytest

from custom_components.octopus_spain_fork.coordinator import OctopusCoordinator
from custom_components.octopus_spain_fork.lib import tariffs
from custom_components.octopus_spain_fork.lib.octopus_spain_fork import OctopusApiError
from custom_components.octopus_spain_fork.lib.billing import Details
from custom_components.octopus_spain_fork.sensor import _insight_sensors, _tariff_comparison_sensors

ACCOUNT = "A-1234ABCD"


def _product(code, energy, power=(0.15, 0.12), **changes) -> dict:
    return {
        "marketName": "ESP_ELECTRICITY",
        "code": code,
        "displayName": code.split("-")[0].title(),
        "isHidden": False,
        "params": {"productType": "FIXED"},
        "prices": {
            "variableTermWithTaxes": list(energy),
            "fixedTermWithTaxes": list(power),
            "dailyFeeWithTaxes": None,
            "surplusRate": 0.0,
        },
        **changes,
    }


RELAX = _product("OCTORELAX-2026-W52", (0.19, 0.19, 0.19))
THREE = _product("OCTO3-2026-W52", (0.30, 0.20, 0.10))
CONTRACT = {
    "product_code": "OCTORELAX-2026-W10",
    "product_display_name": "Octopus Relax",
    "product_type": "FIXED",
    "self_consumption": None,
    "prices": {
        "variable_term_with_taxes": [0.15, 0.15, 0.15],
        "fixed_term_with_taxes": [0.12, 0.12],
        "daily_fee_with_taxes": None,
        "surplus_rate": 0.0,
    },
    "contracted_power": [5.0, 5.0, 0.0, 0.0, 0.0, 0.0],
}
USAGE = tariffs.Usage((100.0, 100.0, 200.0), 40, date(2026, 1, 1), date(2026, 2, 9))


def _account(days: int, registers=("1", "2", "3")) -> dict:
    """Every day: 1 kWh in punta, 2 in llano and 3 in valle."""
    edges = [
        {
            "node": {
                "value": f"{index + 1}.000",
                "startAt": f"{date(2026, 1, 1) + timedelta(days=day)}T00:00:00+01:00",
                "metaData": {"utilityFilters": {"registerId": register}},
            }
        }
        for day in range(days)
        for index, register in enumerate(registers)
    ]
    return {"properties": [{"measurements": {"edges": edges}}]}


def test_usage_is_split_by_register():
    daily = tariffs.parse_daily_usage(_account(40))
    assert daily.between() == tariffs.Usage((40.0, 80.0, 120.0), 40, date(2026, 1, 1), date(2026, 2, 9))
    assert daily.between(date(2026, 1, 3), date(2026, 1, 4)).kwh == (2.0, 4.0, 6.0)
    assert daily.between(date(2027, 1, 1)) is None


def test_days_without_the_split_are_kept_apart():
    """A new contract's first weeks come as one row a day without a register."""
    account = _account(40)
    edges = account["properties"][0]["measurements"]["edges"]
    # Days 1 to 5 as a single row without a register; day 6 with one bad row among good ones.
    edges[0:15] = [
        {"node": {"value": "6", "startAt": f"2026-01-0{day}T00:00:00+01:00", "metaData": {"utilityFilters": {"registerId": None}}}}
        for day in range(1, 6)
    ]
    edges[5]["node"]["metaData"] = None
    daily = tariffs.parse_daily_usage(account)
    assert daily.between() == tariffs.Usage((34.0, 68.0, 102.0), 34, date(2026, 1, 7), date(2026, 2, 9))
    assert daily.unsplit == {date(2026, 1, day) for day in range(1, 7)}


@pytest.mark.parametrize("account", [None, {"properties": []}, {"properties": [{"measurements": None}]}])
def test_no_usage(account):
    assert tariffs.parse_daily_usage(account) == tariffs.DailyUsage({})


def test_catalogue_keeps_only_tariffs_that_can_be_chosen_and_compared():
    found = tariffs.parse_catalogue(
        [
            RELAX,
            _product("OCTORELAX-2026-W52-2YEARS", (0.16, 0.16, 0.16)),
            _product("OCTORELAX-2026-W52-UNICAJA", (0.1, 0.1, 0.1)),
            _product("B2B-OCTO3-2026-W52-20TD", (0.1, 0.1, 0.1)),
            _product("OCTOFLEXI-2026-W9", (0.1, 0.1, 0.1), params={"productType": "INDEXED"}),
            _product("OCTOGAS1-2026-W50", (0.1, 0.1, 0.1), marketName="ESP_GAS"),
            _product("OCTO9-2026-W52", (0.1, 0.1, 0.1), isHidden=True),
            _product("OCTO6-2026-W52", (0.1,) * 6),
            _product("OCTO8-2026-W52", (0.1, 0.1, 0.1), prices=None),
            _product(
                "OCTO3SOLAR-2026-W52",
                (0.1, 0.1, 0.1),
                prices={**RELAX["prices"], "surplusRate": 0.035},
            ),
        ]
    )
    assert [tariff.code for tariff in found] == ["OCTORELAX-2026-W52", "OCTORELAX-2026-W52-2YEARS"]
    assert tariffs.parse_catalogue(None) == []


def test_cost_adds_energy_power_and_daily_fee():
    tariff = tariffs.Tariff("X", "X", (0.3, 0.2, 0.1), (0.15, 0.05), daily_fee=0.5)
    # Energy 30 + 20 + 20, power (4 x 0.15 + 6 x 0.05) x 40 days, fee 0.5 x 40 days.
    assert tariffs.cost(tariff, USAGE, (4.0, 6.0)) == pytest.approx(70 + 36 + 20)


def test_current_tariff_wins():
    result = tariffs.compare(
        tariffs.current_tariff(CONTRACT), tariffs.parse_catalogue([RELAX, THREE]), USAGE, (5.0, 5.0)
    )
    # Own 60 + 48, Octo3 70 + 54, Relax 76 + 54.
    assert [(row["name"], row["cost"], row["difference"]) for row in result["tariffs"]] == [
        ("Octopus Relax", 108.0, 0.0),
        ("Octo3", 124.0, 16.0),
        ("Octorelax", 130.0, 22.0),
    ]
    assert result["cheapest"]["current"] and result["saving"] == -16.0


def test_another_tariff_wins():
    cheap = _product("OCTO3-2026-W52", (0.10, 0.10, 0.10), (0.12, 0.12))
    result = tariffs.compare(tariffs.current_tariff(CONTRACT), tariffs.parse_catalogue([cheap]), USAGE, (5.0, 5.0))
    assert result["cheapest"]["code"] == "OCTO3-2026-W52" and result["saving"] == 20.0


def test_too_few_days_are_not_compared():
    few = tariffs.Usage((1.0, 1.0, 1.0), 29, date(2026, 1, 1), date(2026, 1, 29))
    assert tariffs.compare(tariffs.current_tariff(CONTRACT), tariffs.parse_catalogue([THREE]), few, (5, 5)) is None


def test_nothing_to_compare_with():
    same = _product(CONTRACT["product_code"], (0.15, 0.15, 0.15))
    assert tariffs.compare(tariffs.current_tariff(CONTRACT), tariffs.parse_catalogue([same]), USAGE, (5, 5)) is None


@pytest.mark.parametrize(
    "change",
    [
        {"product_type": "INDEXED"},
        {"product_type": None},
        {"self_consumption": "Con excedentes"},
        {"prices": {**CONTRACT["prices"], "surplus_rate": 0.035}},
        {"prices": {**CONTRACT["prices"], "variable_term_with_taxes": [0.1] * 6}},
        {"prices": None},
        {"contracted_power": [20.0] * 6},
        {"contracted_power": []},
    ],
)
def test_contracts_that_cannot_be_compared_get_no_sensors(change):
    assert _tariff_comparison_sensors(ACCOUNT, SimpleNamespace(), {**CONTRACT, **change}) == []
    assert _tariff_comparison_sensors(ACCOUNT, SimpleNamespace(), None) == []


def test_product_params():
    assert tariffs.product_params('{"product_type": "FIXED"}') == {"product_type": "FIXED"}
    assert tariffs.product_params(None) == tariffs.product_params("no json") == tariffs.product_params("[]") == {}


DAILY = tariffs.parse_daily_usage(_account(40))
NO_DETAILS = Details((), (), 0.0, None, None)


class _Api:
    def __init__(self) -> None:
        self.catalogue, self.usage, self.details = tariffs.parse_catalogue([RELAX]), DAILY, NO_DETAILS
        self.calls = []

    def _answer(self, call, value):
        self.calls.append(call)
        if isinstance(value, Exception):
            raise value
        return value

    async def tariff_catalogue(self):
        return self._answer("catalogue", self.catalogue)

    async def billing_details(self, account):
        return self._answer("details", self.details)

    async def daily_usage(self, account, start, end):
        return self._answer((account, start.isoformat(), end.isoformat()), self.usage)


@pytest.fixture
def coordinator(hass, freezer):
    freezer.move_to("2026-03-10T09:00:00+00:00")
    result = OctopusCoordinator(hass, None, None, "key")
    result._api = _Api()
    return result


async def test_each_answer_is_read_only_as_often_as_needed(coordinator, freezer):
    first = await coordinator._async_insights(ACCOUNT, CONTRACT)
    assert first["tariff_comparison"]["saving"] == -15.6
    usage = (ACCOUNT, "2025-03-10T00:00:00+01:00", "2026-03-10T00:00:00+01:00")
    assert coordinator.api.calls == ["details", usage, "catalogue"]
    # Two hours later only the invoices are read. Another account shares the catalogue.
    freezer.tick(timedelta(hours=2))
    assert await coordinator._async_insights(ACCOUNT, CONTRACT) == first
    assert coordinator.api.calls[3:] == ["details"]
    await coordinator._async_insights("A-2", CONTRACT)
    assert [call[0] for call in coordinator.api.calls[4:]] == ["d", "A-2"]
    freezer.tick(timedelta(hours=4))
    await coordinator._async_insights(ACCOUNT, CONTRACT)
    assert coordinator.api.calls[6:] == ["details", usage]
    freezer.tick(timedelta(days=1))
    await coordinator._async_insights(ACCOUNT, CONTRACT)
    assert coordinator.api.calls[-1] == "catalogue"


@pytest.mark.parametrize("error", [OctopusApiError("no answer"), KeyError("node")])
async def test_a_failure_keeps_the_last_answers_and_is_tried_again(coordinator, freezer, error):
    first = await coordinator._async_insights(ACCOUNT, CONTRACT)
    freezer.tick(timedelta(hours=7))
    api = coordinator.api
    api.usage = api.details = api.catalogue = error
    assert await coordinator._async_insights(ACCOUNT, CONTRACT) == first
    api.usage = tariffs.parse_daily_usage(_account(35))
    assert (await coordinator._async_insights(ACCOUNT, CONTRACT))["tariff_comparison"]["days"] == 35


async def test_nothing_is_shown_when_nothing_was_ever_read(coordinator):
    api = coordinator.api
    api.usage = api.details = api.catalogue = OctopusApiError("no answer")
    assert await coordinator._async_insights(ACCOUNT, CONTRACT) == {}


async def test_an_account_without_a_contract_only_reads_invoices(coordinator):
    await coordinator._async_insights(ACCOUNT, None)
    assert coordinator.api.calls == ["details"]
    assert len(_insight_sensors(ACCOUNT, coordinator, None)) == 3


async def test_sensors_show_the_comparison(coordinator):
    comparison = (await coordinator._async_insights(ACCOUNT, CONTRACT))["tariff_comparison"]
    cheapest, saving = _tariff_comparison_sensors(ACCOUNT, coordinator, CONTRACT)
    assert cheapest._value_fn(comparison) == "Actual (Octopus Relax)"
    assert cheapest._attrs_fn(comparison)["is_current"] is True
    assert saving._value_fn(comparison) == -15.6
    assert saving._attrs_fn(comparison)["days"] == 40
    assert cheapest.unique_id == "cheapest_tariff_a_1234abcd"
