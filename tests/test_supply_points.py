"""Tests for the contract and tariff query."""

from custom_components.octopus_spain_fork.lib import octopus_spain_fork as mod


async def test_supply_points_asks_for_precise_prices(monkeypatch):
    """Without decimalPlaces, Kraken rounds prices to 3 decimals."""
    queries = []

    class Client:
        async def execute_async(self, query, variables=None):
            queries.append(query)
            return {"data": None}

    monkeypatch.setattr(mod, "GraphqlClient", lambda *a, **k: Client())
    api = mod.OctopusSpain("a@example.invalid", "x", None)
    api._token = "token"
    await api.supply_points("A-1")
    assert "prices(decimalPlaces: 6)" in queries[0]
