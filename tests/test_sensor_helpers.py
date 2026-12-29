"""Tests for pure sensor helpers (prices, last-day aggregation, backfill windows)."""

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
from zoneinfo import ZoneInfo

from homeassistant.util import dt as dt_util
import pytest

from custom_components.octopus_spain_fork.sensor import (
    OctopusConsumptionStatisticsImporter,
    OctopusLastDayConsumption,
    _account_device,
    _account_for_unique_id,
    _last_day_consumption,
    _tariff_period_prices,
)

MADRID = ZoneInfo("Europe/Madrid")


@pytest.fixture
def madrid_tz():
    """Run with Home Assistant's local timezone set to Europe/Madrid.

    Restores the timezone directly rather than via ``monkeypatch``: the plugin's
    ``verify_cleanup`` fixture asserts it is back to UTC, and it runs before
    monkeypatch's undo.
    """
    original = dt_util.DEFAULT_TIME_ZONE
    dt_util.DEFAULT_TIME_ZONE = MADRID
    try:
        yield MADRID
    finally:
        dt_util.DEFAULT_TIME_ZONE = original


def _importer(*, fill_missing_hours_as_zero: bool = False):
    """Build an importer wired to stubs; enough for the pure window helpers."""
    coordinator = SimpleNamespace(
        async_fetch_hourly_consumption=None,
        async_fetch_daily_consumption=None,
    )
    return OctopusConsumptionStatisticsImporter(
        hass=None,
        coordinator=coordinator,
        account="A-1234",
        single=True,
        statistic_id="octopus_spain_fork:energy_consumption_a_1234",
        state_callback=lambda *_: None,
        fill_missing_hours_as_zero=fill_missing_hours_as_zero,
    )


def _contract(with_taxes=None, without_taxes=None) -> dict:
    return {"prices": {"variable_term_with_taxes": with_taxes, "variable_term": without_taxes}}


def test_tariff_period_prices_prefers_with_taxes():
    prices = _tariff_period_prices(_contract([0.2, 0.15, 0.1], [0.18, 0.13, 0.08]))
    assert prices["effective"] == [0.2, 0.15, 0.1]
    assert prices["without_taxes"] == [0.18, 0.13, 0.08]


def test_tariff_period_prices_falls_back_to_plain():
    prices = _tariff_period_prices(_contract(None, [0.18, 0.13, 0.08]))
    assert prices["effective"] == [0.18, 0.13, 0.08]
    assert prices["with_taxes"] is None


def test_tariff_period_prices_rejects_non_three_period():
    assert _tariff_period_prices(_contract([0.2], [0.18])) is None
    assert _tariff_period_prices(_contract(None, None)) is None
    assert _tariff_period_prices(None) is None
    assert _tariff_period_prices({}) is None


def test_account_for_unique_id_prefers_longest_slug():
    """When one account's slug is a suffix of another's, the longest wins."""
    slug_by_account = {"1234": "1234", "A_1234": "a_1234"}
    # "solar_wallet_a_1234" ends with both "_1234" and "_a_1234"; the longer wins.
    assert _account_for_unique_id("solar_wallet_a_1234", slug_by_account) == "A_1234"
    # An id that only ends with the shorter slug resolves to that account.
    assert _account_for_unique_id("octopus_credit_1234", slug_by_account) == "1234"
    assert _account_for_unique_id("no_match_here", slug_by_account) is None


def _row(day: int, hour: int, value) -> dict:
    return {
        "value": value,
        "unit": "kWh",
        "startAt": f"2026-06-{day:02d}T{hour:02d}:00:00+00:00",
        "endAt": f"2026-06-{day:02d}T{hour + 1:02d}:00:00+00:00",
    }


def test_last_day_consumption_sums_only_latest_day():
    rows = [_row(27, 0, "1.0"), _row(28, 0, "2.0"), _row(28, 1, "0.5")]
    total, day = _last_day_consumption(rows)
    assert total == 2.5
    assert day.isoformat() == "2026-06-28"


def test_last_day_consumption_skips_unparseable_and_negative():
    rows = [
        _row(28, 0, "2.0"),
        {"value": "bad", "startAt": "2026-06-28T01:00:00+00:00"},
        {"value": "-1.0", "startAt": "2026-06-28T02:00:00+00:00"},
        {"value": "1.0", "startAt": None},
    ]
    total, day = _last_day_consumption(rows)
    assert total == 2.0
    assert day.isoformat() == "2026-06-28"


def test_last_day_consumption_empty_returns_none():
    assert _last_day_consumption([]) is None
    assert _last_day_consumption(None) is None
    assert _last_day_consumption([{"value": "1.0"}]) is None


def test_backfill_windows_chunks_and_covers_range():
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    end = start + timedelta(days=65)
    windows = OctopusConsumptionStatisticsImporter._backfill_windows(start, end, chunk_days=30)
    assert windows[0] == (start, start + timedelta(days=30))
    assert windows[-1][1] == end
    assert len(windows) == 3
    # Consecutive, no gaps or overlaps.
    for (_, prev_end), (next_start, _) in zip(windows, windows[1:]):
        assert prev_end == next_start


def test_backfill_windows_empty_when_start_not_before_end():
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    assert OctopusConsumptionStatisticsImporter._backfill_windows(start, start) == []


def test_import_window_reaches_into_previous_month_after_rollover(madrid_tz):
    """On the 1st the window still covers the previous month's late readings."""
    now = datetime(2026, 8, 1, 10, 0, tzinfo=MADRID).astimezone(timezone.utc)
    start, end = OctopusConsumptionStatisticsImporter._import_window(now)
    # 14 days back, local midnight: 2026-07-18 00:00 +02:00.
    assert start == datetime(2026, 7, 18, tzinfo=MADRID).astimezone(timezone.utc)
    # Through the end of today: 2026-08-02 00:00 +02:00.
    assert end == datetime(2026, 8, 2, tzinfo=MADRID).astimezone(timezone.utc)
    assert start < OctopusConsumptionStatisticsImporter._current_month_start(now)


def test_import_window_is_current_month_once_catchup_elapsed(madrid_tz):
    now = datetime(2026, 8, 20, 10, 0, tzinfo=MADRID).astimezone(timezone.utc)
    start, end = OctopusConsumptionStatisticsImporter._import_window(now)
    assert start == datetime(2026, 8, 1, tzinfo=MADRID).astimezone(timezone.utc)
    assert start == OctopusConsumptionStatisticsImporter._current_month_start(now)
    assert end == datetime(2026, 8, 21, tzinfo=MADRID).astimezone(timezone.utc)


def _hours(day: datetime, hours: range) -> dict:
    return {day + timedelta(hours=hour): 1.0 for hour in hours}


def test_truncate_keeps_current_month_when_catchup_day_incomplete(madrid_tz, monkeypatch):
    """A previous month that never completed must not block the current one."""
    monkeypatch.setattr(
        dt_util,
        "utcnow",
        lambda: datetime(2026, 8, 3, 10, 0, tzinfo=MADRID).astimezone(timezone.utc),
    )
    jul_31 = datetime(2026, 7, 31, tzinfo=MADRID).astimezone(timezone.utc)
    aug_1 = datetime(2026, 8, 1, tzinfo=MADRID).astimezone(timezone.utc)
    aug_2 = datetime(2026, 8, 2, tzinfo=MADRID).astimezone(timezone.utc)
    measurements = {
        **_hours(jul_31, range(18)),  # incomplete: only 18 of 24 hours published
        **_hours(aug_1, range(24)),
        **_hours(aug_2, range(24)),
    }

    kept, truncated_from = _importer()._truncate_incomplete_days(
        prefix="test",
        measurements_by_start=measurements,
        blocking_from_day=aug_1.astimezone(MADRID).date(),
    )

    assert truncated_from is None
    assert len(kept) == 18 + 24 + 24


def test_truncate_still_blocks_on_incomplete_current_month_day(madrid_tz, monkeypatch):
    """Inside the current month an incomplete day still truncates what follows."""
    monkeypatch.setattr(
        dt_util,
        "utcnow",
        lambda: datetime(2026, 8, 3, 10, 0, tzinfo=MADRID).astimezone(timezone.utc),
    )
    aug_1 = datetime(2026, 8, 1, tzinfo=MADRID).astimezone(timezone.utc)
    aug_2 = datetime(2026, 8, 2, tzinfo=MADRID).astimezone(timezone.utc)
    measurements = {
        **_hours(aug_1, range(18)),  # incomplete and no longer today
        **_hours(aug_2, range(24)),
    }

    kept, truncated_from = _importer()._truncate_incomplete_days(
        prefix="test",
        measurements_by_start=measurements,
        blocking_from_day=aug_1.astimezone(MADRID).date(),
    )

    assert truncated_from == aug_1.astimezone(MADRID).date()
    assert kept == {}


# On a weekday Octopus sends a day's total as one row per tariff period.
SPLIT_DAY = [{"value": value, "startAt": "2026-08-03T00:00:00+02:00"} for value in ("7.0", "4.0", "10.0")]


async def test_daily_rows_of_the_three_periods_are_added_up_for_zero_hours(madrid_tz):
    """21 hours of 1 kWh match 7 + 4 + 10, so the 3 missing hours really were 0."""
    aug_3 = datetime(2026, 8, 3, tzinfo=MADRID).astimezone(timezone.utc)
    importer = _importer(fill_missing_hours_as_zero=True)

    async def daily(*_args):
        return SPLIT_DAY

    importer._fetch_daily = daily
    measurements = _hours(aug_3, range(21))
    filled = await importer._async_fill_confirmed_zero_hours(
        prefix="test",
        measurements_by_start=measurements,
        import_start_utc=aug_3,
        today_local=datetime(2026, 8, 4).date(),
    )

    assert filled == 3
    assert sum(measurements.values()) == 21


async def test_daily_rows_of_the_three_periods_cause_no_mismatch_warning(madrid_tz, caplog):
    aug_3 = datetime(2026, 8, 3, tzinfo=MADRID).astimezone(timezone.utc)
    importer = _importer()

    async def daily(*_args):
        return SPLIT_DAY

    importer._fetch_daily = daily
    await importer._async_compare_hourly_vs_daily(
        prefix="test",
        measurements_by_start=_hours(aug_3, range(21)),
        import_end_utc=aug_3 + timedelta(days=1),
    )

    assert "mismatch" not in caplog.text


@pytest.mark.parametrize(
    ("hourly", "last_day", "expected"),
    [
        ([], "2026-06-05", (7.5, "2026-06-05")),
        # The hourly rows of the same day miss its first hours.
        ([_row(5, 10, "2.0")], "2026-06-05", (7.5, "2026-06-05")),
        ([_row(6, 10, "2.0")], "2026-06-05", (2.0, "2026-06-06")),
        ([_row(6, 10, "2.0")], None, (2.0, "2026-06-06")),
        ([], None, (None, None)),
    ],
)
def test_last_day_prefers_the_daily_totals(hourly, last_day, expected):
    usage = {"last_day": last_day, "latest": (1.5, 2.0, 4.0)} if last_day else None
    data = {"A-1234": {"hourly_consumption": hourly, "month_usage": usage}}
    sensor = OctopusLastDayConsumption("A-1234", SimpleNamespace(data=data))
    sensor._update_value()
    assert (sensor.native_value, sensor.extra_state_attributes.get("Fecha")) == expected


@pytest.mark.parametrize(
    ("address", "short"),
    [
        ("CL Mayor, 5, PS. Bajo PTA. 1, 28001, Madrid, Madrid", "CL Mayor, 5"),
        ("Calle  Falsa 1,\n 28001 Madrid", "Calle Falsa 1"),
        ("CL 8 de Marzo, 12, 28001", "CL 8 de Marzo, 12"),
        ("Camino Real, s/n, Madrid", "Camino Real, s/n"),
        ("Partida Sur, Polop", "Partida Sur"),
    ],
)
def test_account_device_is_named_after_number_and_street(address, short):
    assert _account_device("A-1234", {"address": address})["name"] == f"A-1234 · {short}"


def test_account_device_without_an_address():
    assert _account_device("A-1234", {"address": None})["name"] == _account_device("A-1234", None)["name"] == "A-1234"


DEC_22 = datetime(2026, 12, 22, tzinfo=MADRID).astimezone(timezone.utc)
DEC_23 = datetime(2026, 12, 23, tzinfo=MADRID).astimezone(timezone.utc)
DEC_24 = datetime(2026, 12, 24, tzinfo=MADRID).astimezone(timezone.utc)
DEC_29 = datetime(2026, 12, 29, 17, 0, tzinfo=MADRID).astimezone(timezone.utc)
MISSING_HOUR = DEC_23 + timedelta(hours=17)


async def _import_december(monkeypatch, measurements: dict, daily_rows: list, existing=(), now=DEC_29) -> dict:
    """Run a whole import, by default on 29 December, and return the sums it wrote."""
    monkeypatch.setattr(dt_util, "utcnow", lambda: now)
    importer = _importer()
    importer._coordinator.data = {"A-1234": {"hourly_consumption": []}}
    written: dict = {}

    async def hourly(*_args):
        return [{"startAt": start.isoformat(), "value": str(value)} for start, value in measurements.items()]

    async def daily(*_args):
        return daily_rows

    async def points(**_kwargs):
        return sorted(existing)

    async def metadata():
        return None

    async def add(_metadata, statistics):
        written.update({point["start"]: point["sum"] for point in statistics})

    importer._fetch_hourly = hourly
    importer._fetch_daily = daily
    importer._async_get_stat_points = points
    importer._async_update_statistics_metadata = metadata
    importer._async_add_statistics = add
    importer._backfill_attempted = True
    await importer._async_process_update()
    return written


def _with_gap() -> dict:
    measurements = {**_hours(DEC_22, range(24)), **_hours(DEC_23, range(24)), **_hours(DEC_24, range(24))}
    del measurements[MISSING_HOUR]
    return measurements


async def test_a_missing_hour_is_taken_from_the_daily_total(madrid_tz, monkeypatch):
    """The real case: 23 of 24 hours on the 23rd used to stop every later day."""
    # Three tariff periods that add up to 25.5: the 23 hours of 1 kWh leave 2.5.
    daily = [{"startAt": "2026-12-23T00:00:00+01:00", "value": value} for value in ("10", "8", "7.5")]
    written = await _import_december(monkeypatch, _with_gap(), daily)

    assert written[MISSING_HOUR] - written[MISSING_HOUR - timedelta(hours=1)] == pytest.approx(2.5)
    assert written[DEC_24 + timedelta(hours=23)] == pytest.approx(24 + 25.5 + 24)


async def test_a_late_reading_replaces_the_estimate(madrid_tz, monkeypatch):
    daily = [{"startAt": "2026-12-23T00:00:00+01:00", "value": "25.5"}]
    first = await _import_december(monkeypatch, _with_gap(), daily)
    complete = {**_with_gap(), MISSING_HOUR: 2.0}
    second = await _import_december(monkeypatch, complete, daily, existing=first.items())

    assert second[MISSING_HOUR] == pytest.approx(24 + 17 + 2.0)
    assert second[DEC_24 + timedelta(hours=23)] == pytest.approx(24 + 25 + 24)


async def test_a_missing_hour_without_a_daily_total_still_waits(madrid_tz, monkeypatch):
    written = await _import_december(monkeypatch, _with_gap(), [])
    assert max(written) == DEC_22 + timedelta(hours=23)


async def test_the_latest_day_is_not_estimated(madrid_tz, monkeypatch):
    """Its missing hours may just not have been published yet."""
    measurements = {**_hours(DEC_22, range(24)), **_hours(DEC_23, range(18))}
    daily = [{"startAt": "2026-12-23T00:00:00+01:00", "value": "30"}]
    written = await _import_december(monkeypatch, measurements, daily)
    assert max(written) == DEC_22 + timedelta(hours=23)


async def test_updating_two_weeks_later_still_recovers_the_skipped_days(madrid_tz, monkeypatch):
    """The old version left out the 23rd and, once January began, went on from the 24th."""
    daily = [{"startAt": "2026-12-23T00:00:00+01:00", "value": "25.5"}]
    existing = [(DEC_22 + timedelta(hours=hour), 100.0 + hour + 1) for hour in range(24)]
    existing += [(DEC_24 + timedelta(hours=hour), 124.0 + hour + 1) for hour in range(24)]
    now = datetime(2027, 1, 6, 17, 0, tzinfo=MADRID).astimezone(timezone.utc)
    written = await _import_december(monkeypatch, _with_gap(), daily, existing=existing, now=now)

    assert min(written) == DEC_23
    assert written[DEC_23 + timedelta(hours=23)] == pytest.approx(124 + 25.5)
    assert written[DEC_24 + timedelta(hours=23)] == pytest.approx(124 + 25.5 + 24)
