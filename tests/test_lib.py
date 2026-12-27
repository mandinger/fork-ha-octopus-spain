"""Tests for the API client (lib/octopus_spain_fork.py)."""

import asyncio
import base64
from datetime import datetime, time, timedelta, timezone
import json
from pathlib import Path

import aiohttp
import pytest

import custom_components.octopus_spain_fork.lib.octopus_spain_fork as mod
from custom_components.octopus_spain_fork.lib.charging import ChargeGoal
from custom_components.octopus_spain_fork.lib.octopus_spain_fork import (
    OctopusApiError,
    OctopusLoginError,
    OctopusRefusedError,
    OctopusSpain,
    OctopusUnconfirmedError,
)

FIXTURES = Path(__file__).parent / "fixtures" / "intelligent"

_START = datetime(2026, 6, 28, tzinfo=timezone.utc)
_END = datetime(2026, 6, 29, tzinfo=timezone.utc)


class _FakeClient:  # pylint: disable=too-few-public-methods
    """Fake GraphQL client returning a fixed response."""

    def __init__(self, response):
        self._response = response

    async def execute_async(self, query, variables=None):  # pylint: disable=unused-argument
        """Return the canned response, ignoring the query."""
        return self._response


class _SeqClient:  # pylint: disable=too-few-public-methods
    """Fake client returning a sequence of responses (one per call)."""

    def __init__(self, responses):
        self._responses = list(responses)
        self.calls: list[dict] = []

    async def execute_async(self, query, variables=None):  # pylint: disable=unused-argument
        """Return the next response, recording the variables used."""
        self.calls.append(dict(variables or {}))
        return self._responses.pop(0)


def _patch(monkeypatch, client):
    """Patch GraphqlClient with a factory returning the given fake."""
    monkeypatch.setattr(mod, "GraphqlClient", lambda *a, **k: client)


def _api() -> OctopusSpain:
    api = OctopusSpain("e", "p", None)
    api._token = "t"  # pylint: disable=protected-access
    return api


def _node(hour: int, value: str) -> dict:
    """Build a single hourly measurement node."""
    return {
        "value": value,
        "unit": "kWh",
        "startAt": f"2026-06-28T{hour:02d}:00:00+00:00",
        "endAt": f"2026-06-28T{hour + 1:02d}:00:00+00:00",
    }


def _meas_page(nodes, has_next: bool, cursor: str | None = None, errors=None) -> dict:
    """Build one page of a measurements connection response."""
    response = {
        "data": {
            "account": {
                "properties": [
                    {
                        "id": "prop-1",
                        "measurements": {
                            "pageInfo": {"hasNextPage": has_next, "endCursor": cursor},
                            "edges": [{"node": n} for n in nodes],
                        },
                    }
                ]
            }
        }
    }
    if errors is not None:
        response["errors"] = errors
    return response


async def test_consumption_paginates_and_concatenates(monkeypatch):
    """_consumption() follows pageInfo.endCursor and concatenates every page."""
    client = _SeqClient(
        [
            _meas_page([_node(0, "1.0")], True, "c1"),
            _meas_page([_node(1, "2.0")], False),
        ]
    )
    _patch(monkeypatch, client)
    rows = await _api().hourly_consumption("A-1", start=_START, end=_END)
    assert [r["value"] for r in rows] == ["1.0", "2.0"]
    assert client.calls[0]["after"] is None
    assert client.calls[1]["after"] == "c1"


async def test_consumption_single_page(monkeypatch):
    """A single page without hasNextPage triggers exactly one request."""
    client = _SeqClient([_meas_page([_node(0, "1.5")], False)])
    _patch(monkeypatch, client)
    rows = await _api().hourly_consumption("A-1", start=_START, end=_END)
    assert len(rows) == 1
    assert len(client.calls) == 1


async def test_consumption_raises_on_errors_without_data(monkeypatch):
    """Errors with no usable account payload raise OctopusApiError."""
    _patch(
        monkeypatch,
        _FakeClient({"errors": [{"message": "Query exceeds maximum allowed node count."}]}),
    )
    with pytest.raises(OctopusApiError) as exc:
        await _api().hourly_consumption("A-1", start=_START, end=_END)
    assert "node count" in str(exc.value)


async def test_consumption_raises_on_null_data(monkeypatch):
    """{"data": null} without an errors key raises OctopusApiError (issue #29)."""
    _patch(monkeypatch, _FakeClient({"data": None}))
    with pytest.raises(OctopusApiError):
        await _api().hourly_consumption("A-1", start=_START, end=_END)


async def test_consumption_keeps_partial_data_with_field_errors(monkeypatch):
    """Field-level errors alongside usable data must not discard the rows."""
    page = _meas_page([_node(0, "3.0")], False, errors=[{"message": "partial"}])
    _patch(monkeypatch, _FakeClient(page))
    rows = await _api().hourly_consumption("A-1", start=_START, end=_END)
    assert [r["value"] for r in rows] == ["3.0"]


async def test_account_null_data_returns_empty_payload(monkeypatch):
    """account() must return the fallback payload on {"data": null} (issue #29)."""
    _patch(monkeypatch, _FakeClient({"data": None}))
    payload = await _api().account("A-1")
    assert payload["last_invoice"]["id"] is None
    assert payload["solar_wallet"] is None


async def test_payment_forecast_kt_ct_3949_returns_none(monkeypatch):
    """KT-CT-3949 (no forecastable payments) is expected and maps to None."""
    _patch(
        monkeypatch,
        _FakeClient(
            {
                "data": {"account": None},
                "errors": [
                    {
                        "message": "Received an error from the payment forecast service.",
                        "extensions": {"errorCode": "KT-CT-3949"},
                    }
                ],
            }
        ),
    )
    assert await _api().payment_forecast("A-1") is None


def _choices_response(accounts: list[dict]) -> dict:
    """Build a getAccountChoices response from raw account nodes."""
    return {"data": {"viewer": {"accounts": accounts}}}


async def test_account_choices_builds_rich_labels(monkeypatch):
    """account_choices() labels an account with its number, address and CUPS."""
    response = _choices_response(
        [
            {
                "number": "A-1234ABCD",
                "properties": [
                    {
                        "address": "Calle Falsa 123",
                        "electricitySupplyPoints": [
                            {
                                "cups": "ES0031000000000000AB",
                                "activeAgreement": {"product": {"displayName": "Octopus Relax"}},
                            }
                        ],
                    }
                ],
            }
        ]
    )
    _patch(monkeypatch, _FakeClient(response))
    choices = await _api().account_choices()
    assert choices[0]["number"] == "A-1234ABCD"
    assert choices[0]["label"] == (
        "A-1234ABCD · Calle Falsa 123 · CUPS ES0031000000000000AB (Octopus Relax)"
    )


async def test_account_choices_falls_back_to_number_when_no_details(monkeypatch):
    """An account with no property details is labelled with just its number."""
    _patch(monkeypatch, _FakeClient(_choices_response([{"number": "B-99", "properties": []}])))
    choices = await _api().account_choices()
    assert choices == [
        {"number": "B-99", "label": "B-99", "address": None, "cups": None, "product": None}
    ]


async def test_account_choices_falls_back_to_numbers_on_error(monkeypatch):
    """A null/error enriched response degrades to bare account numbers (issue #29)."""
    client = _SeqClient(
        [
            {"errors": [{"message": "boom"}]},
            {"data": {"viewer": {"accounts": [{"number": "A-1"}, {"number": "A-2"}]}}},
        ]
    )
    _patch(monkeypatch, client)
    choices = await _api().account_choices()
    assert [c["number"] for c in choices] == ["A-1", "A-2"]
    assert [c["label"] for c in choices] == ["A-1", "A-2"]


def _fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def _jwt(expires_in: timedelta) -> str:
    """Build an unsigned token that expires after the given time."""
    claims = {"exp": int((datetime.now(timezone.utc) + expires_in).timestamp())}
    payload = base64.urlsafe_b64encode(json.dumps(claims).encode()).decode().rstrip("=")
    return f"header.{payload}.signature"


def _count_logins(monkeypatch, api: OctopusSpain, result: bool = True) -> list[int]:
    """Replace the login with one that hands out a fresh token."""
    logins: list[int] = []

    async def login():
        logins.append(1)
        await asyncio.sleep(0)
        if result:
            api._token = _jwt(timedelta(hours=1))  # pylint: disable=protected-access
        return result

    monkeypatch.setattr(api, "login", login)
    return logins


def _expired_answer() -> dict:
    return {"data": None, "errors": [{"message": "expired", "extensions": {"errorCode": "KT-CT-1124"}}]}


async def test_ensure_token_renews_only_when_it_expires_soon(monkeypatch):
    api = _api()
    logins = _count_logins(monkeypatch, api)
    # "t" is not a JWT: without an expiry to read, the token is kept.
    assert await api.ensure_token()
    api._token = _jwt(timedelta(minutes=30))  # pylint: disable=protected-access
    assert await api.ensure_token()
    assert not logins
    api._token = _jwt(timedelta(minutes=2))  # pylint: disable=protected-access
    assert await api.ensure_token()
    assert len(logins) == 1


async def test_ensure_token_logs_in_once_for_simultaneous_calls(monkeypatch):
    api = OctopusSpain(None, None, "key")
    logins = _count_logins(monkeypatch, api)
    assert all(await asyncio.gather(*(api.ensure_token() for _ in range(5))))
    assert len(logins) == 1


def _record_tokens(monkeypatch, answer: dict) -> list[str]:
    """Give every request the same answer and return the tokens that were sent."""
    sent: list[str] = []

    def client(*_args, headers, **_kwargs):
        sent.append(headers["authorization"])
        return _FakeClient(answer)

    monkeypatch.setattr(mod, "GraphqlClient", client)
    return sent


@pytest.mark.parametrize(("minutes_left", "logins_needed"), [(-5, 1), (30, 0)])
async def test_account_never_sends_an_expired_token(monkeypatch, minutes_left, logins_needed):
    """The invoice refresh can run long after the last login (issue #40)."""
    sent = _record_tokens(monkeypatch, {"data": {"account": {"ledgers": []}}})
    api = _api()
    api._token = _jwt(timedelta(minutes=minutes_left))  # pylint: disable=protected-access
    logins = _count_logins(monkeypatch, api)
    await api.account("A-1")
    assert len(logins) == logins_needed
    assert set(sent) == {api._token}  # pylint: disable=protected-access


async def test_account_asks_nothing_when_the_token_cannot_be_renewed(monkeypatch):
    sent = _record_tokens(monkeypatch, {"data": {"account": {"ledgers": []}}})
    api = _api()
    api._token = _jwt(timedelta(minutes=-5))  # pylint: disable=protected-access
    _count_logins(monkeypatch, api, result=False)
    payload = await api.account("A-1")
    assert payload["last_invoice"]["id"] is None
    assert not sent


async def test_charging_devices_with_and_without_a_car(monkeypatch):
    _patch(monkeypatch, _FakeClient(_fixture("car_boosting.json")["devices"]))
    assert [car.state for car in await _api().charging_devices("A-1")] == ["BOOSTING"]
    _patch(monkeypatch, _FakeClient(_fixture("no_car.json")["devices"]))
    assert await _api().charging_devices("A-1") == []


async def test_charging_devices_treats_the_no_device_error_as_no_car(monkeypatch):
    error = {"message": "Unable to find device", "extensions": {"errorCode": "KT-CT-4301"}}
    _patch(monkeypatch, _FakeClient({"data": {"devices": None}, "errors": [error]}))
    assert await _api().charging_devices("A-1") == []


@pytest.mark.parametrize("answer", [{"data": None}, {"data": {"devices": None}}, None, []])
async def test_charging_devices_never_reads_a_bad_answer_as_no_car(monkeypatch, answer):
    _patch(monkeypatch, _FakeClient(answer))
    with pytest.raises(OctopusApiError):
        await _api().charging_devices("A-1")


async def test_charging_devices_keeps_partial_data(monkeypatch):
    answer = {**_fixture("car_boosting.json")["devices"], "errors": [{"message": "one field failed"}]}
    _patch(monkeypatch, _FakeClient(answer))
    assert len(await _api().charging_devices("A-1")) == 1


async def test_planned_charges_and_sessions(monkeypatch):
    car = _fixture("car_boosting.json")
    _patch(monkeypatch, _SeqClient([car["planned"], car["sessions"]]))
    api = _api()
    slots = await api.planned_charges("device")
    assert [(slot.kind, round(slot.energy_kwh, 2)) for slot in slots] == [("BOOST", 14.1)]
    assert len(await api.charging_sessions("A-1", "device")) == 2


async def test_read_renews_an_expired_token_and_asks_again(monkeypatch):
    client = _SeqClient([_expired_answer(), _fixture("car_boosting.json")["planned"]])
    _patch(monkeypatch, client)
    api = _api()
    logins = _count_logins(monkeypatch, api)
    assert len(await api.planned_charges("device")) == 1
    assert (len(logins), len(client.calls)) == (1, 2)


async def test_read_gives_up_after_one_renewal(monkeypatch):
    client = _SeqClient([_expired_answer(), _expired_answer(), _expired_answer()])
    _patch(monkeypatch, client)
    api = _api()
    logins = _count_logins(monkeypatch, api)
    with pytest.raises(OctopusApiError):
        await api.planned_charges("device")
    assert (len(logins), len(client.calls)) == (1, 2)


async def test_read_reports_a_refused_login(monkeypatch):
    api = OctopusSpain(None, None, "key")
    _count_logins(monkeypatch, api, result=False)
    with pytest.raises(OctopusLoginError):
        await api.charging_devices("A-1")


@pytest.mark.parametrize("error", [aiohttp.ClientConnectionError(), TimeoutError(), ValueError("not JSON")])
async def test_read_turns_connection_problems_into_api_errors(monkeypatch, error):
    class _Broken:  # pylint: disable=too-few-public-methods
        async def execute_async(self, query, variables=None):
            raise error

    _patch(monkeypatch, _Broken())
    with pytest.raises(OctopusApiError):
        await _api().planned_charges("device")


_GOAL = ChargeGoal(85.0, time(9, 30), None, added=False)
_CHANGES = {
    "setDevicePreferences": lambda api: api.set_charge_goal("car", _GOAL),
    "updateDeviceSmartControl": lambda api: api.set_smart_control("car", False),
    "updateBoostCharge": lambda api: api.start_boost("car"),
}


@pytest.mark.parametrize("field", _CHANGES)
async def test_a_confirmed_change_is_sent_once(monkeypatch, field):
    client = _SeqClient([{"data": {field: {"id": "car"}}}])
    _patch(monkeypatch, client)
    await _CHANGES[field](_api())
    assert len(client.calls) == 1


@pytest.mark.parametrize("field", _CHANGES)
@pytest.mark.parametrize("answer", [{"data": None}, {"data": {}}, None, _expired_answer()])
async def test_an_unclear_answer_is_a_refusal_and_is_never_sent_again(monkeypatch, field, answer):
    client = _SeqClient([answer, {"data": {field: {"id": "car"}}}])
    _patch(monkeypatch, client)
    api = _api()
    logins = _count_logins(monkeypatch, api)
    with pytest.raises(OctopusRefusedError):
        await _CHANGES[field](api)
    # Not even an expired token is a reason to send a change twice.
    assert (len(client.calls), len(logins)) == (1, 0)


@pytest.mark.parametrize("error", [aiohttp.ClientConnectionError(), TimeoutError(), ValueError("not JSON")])
async def test_no_answer_to_a_change_is_reported_as_unconfirmed(monkeypatch, error):
    sent = []

    class _Broken:  # pylint: disable=too-few-public-methods
        async def execute_async(self, query, variables=None):
            sent.append(variables)
            raise error

    _patch(monkeypatch, _Broken())
    with pytest.raises(OctopusUnconfirmedError):
        await _api().start_boost("car")
    assert len(sent) == 1


async def test_a_change_waits_for_a_fresh_token(monkeypatch):
    client = _SeqClient([{"data": {"updateBoostCharge": {"id": "car"}}}])
    _patch(monkeypatch, client)
    api = _api()
    api._token = _jwt(timedelta(minutes=1))  # pylint: disable=protected-access
    logins = _count_logins(monkeypatch, api)
    await api.stop_boost("car")
    assert (len(logins), len(client.calls)) == (1, 1)


async def test_a_change_is_not_sent_without_a_login(monkeypatch):
    client = _SeqClient([])
    _patch(monkeypatch, client)
    api = OctopusSpain(None, None, "key")
    _count_logins(monkeypatch, api, result=False)
    with pytest.raises(OctopusLoginError):
        await api.set_smart_control("car", True)
    assert not client.calls


async def test_a_refused_boost_carries_its_reasons(monkeypatch):
    error = {
        "message": "Unable to trigger boost charge.",
        "extensions": {"errorCode": "KT-CT-4357", "boostChargeRefusalReasons": ["BC_DEVICE_NOT_AT_HOME"]},
    }
    _patch(monkeypatch, _FakeClient({"data": {"updateBoostCharge": None}, "errors": [error]}))
    with pytest.raises(OctopusRefusedError) as refused:
        await _api().start_boost("car")
    assert (refused.value.reasons, refused.value.codes) == (["BC_DEVICE_NOT_AT_HOME"], {"KT-CT-4357"})
    assert str(refused.value) == "Unable to trigger boost charge."


async def test_what_each_control_sends(monkeypatch):
    done = {"data": {"updateBoostCharge": {"id": "car"}, "updateDeviceSmartControl": {"id": "car"}}}
    client = _SeqClient([done] * 6)
    _patch(monkeypatch, client)
    api = _api()
    await api.set_smart_control("car", False)
    await api.set_smart_control("car", True)
    await api.start_boost("car")
    await api.start_boost("car", target=90)
    await api.start_boost("car", end_time=datetime(2026, 1, 15, 18, 30, 25, 99, tzinfo=timezone.utc))
    await api.stop_boost("car")
    assert [call["input"] for call in client.calls] == [
        {"deviceId": "car", "action": "SUSPEND"},
        {"deviceId": "car", "action": "UNSUSPEND"},
        {"deviceId": "car", "action": "BOOST"},
        {"deviceId": "car", "action": "BOOST", "targetSocPercentage": 90},
        {"deviceId": "car", "action": "BOOST", "endTime": "2026-01-15T18:30:00+00:00"},
        {"deviceId": "car", "action": "CANCEL"},
    ]
