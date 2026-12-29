"""Constants for Octopus Energy Spain."""
from datetime import timedelta
from typing import Final

DOMAIN = "octopus_spain_fork"
CONF_EMAIL = "email"
CONF_PASSWORD = "password"
CONF_APIKEY = "apikey"
CONF_AUTH_TYPE: Final = "auth_type"
# List of Octopus account numbers the user chose to load entities for. When
# missing or empty, every discovered account is loaded (backward compatible).
CONF_ACCOUNTS: Final = "accounts"
# The car whose charge is estimated with its real amps, and how to work out its power.
CONF_CAR: Final = "car"
CONF_CAR_ID: Final = "car_id"
CONF_CAR_AMPS_ENTITY: Final = "amps_entity"
CONF_CAR_VOLTAGE: Final = "voltage"
CONF_CAR_PHASES: Final = "phases"
CONF_CAR_MAX_AMPS: Final = "max_amps"
CONF_CAR_TARGET: Final = "target"
UPDATE_INTERVAL = 2
# Smart charging (Intelligent Octopus Go) is refreshed on its own schedule.
# Accounts without a car are only checked now and then, in case one is added.
CAR_UPDATE_INTERVAL: Final = timedelta(minutes=3)
NO_CAR_UPDATE_INTERVAL: Final = timedelta(hours=UPDATE_INTERVAL)
CHARGING_SESSIONS_INTERVAL: Final = timedelta(minutes=30)
# Octopus publishes a session some minutes after it ends, so read them at every
# refresh for a while after the car changes state.
CHARGING_SESSIONS_SETTLE: Final = timedelta(minutes=20)
# How long the last known plan is trusted while Octopus does not return a new one.
PLAN_MAX_AGE: Final = timedelta(minutes=30)
# After a change, refresh faster for a while: Octopus needs a minute or two to plan
# again. Kraken allows 5 plan requests a minute, shared with the Octopus app.
AFTER_CHANGE_UPDATE_INTERVAL: Final = timedelta(seconds=45)
AFTER_CHANGE_DURATION: Final = timedelta(minutes=3)
# Kraken blocks users who log in too often, so wait after a refused login.
LOGIN_RETRY: Final = timedelta(minutes=30)
CONSUMPTION_IMPORT_DELAY_DAYS = 0
# How much past usage the tariff comparison is based on.
TARIFF_COMPARISON_DAYS: Final = 365
# How often to read daily usage again. New days are published once a day, at no fixed time.
DAILY_USAGE_INTERVAL: Final = timedelta(hours=6)
# The statistics importer reconstructs a rolling window that normally starts at
# the first of the current month. Distributor readings land 1-3 days late, so on
# the 1st the tail of the previous month is still unpublished; without a
# catch-up the window would move on and those days would never be imported
# again. During the first CONSUMPTION_CATCHUP_DAYS days of a month the window is
# extended back into the previous month so late data still gets picked up.
# Two weeks also give users time to install a fix before the days it repairs
# fall out of the window.
CONSUMPTION_CATCHUP_DAYS: Final = 14
# How much hourly history to import when the statistic series is empty
# (fresh install). Existing series are never backfilled: inserting rows
# below an existing cumulative-sum series would corrupt the sums.
STATISTICS_BACKFILL_DAYS = 365
STATISTICS_BACKFILL_CHUNK_DAYS = 30
AUTH_OPTIONS: Final = ["username/password", "apikey"]

SERVICE_DOWNLOAD_INVOICE: Final = "download_invoice"
SERVICE_SET_CHARGE_PREFERENCES: Final = "set_charge_preferences"
SERVICE_START_BOOST_CHARGE: Final = "start_boost_charge"
ATTR_ACCOUNT: Final = "account"
# Invoice PDFs are stored under config/www so they get a durable URL that,
# unlike the presigned S3 links from the API, never expires.
PDF_WWW_SUBDIR: Final = DOMAIN
LOCAL_URL_PREFIX: Final = f"/local/{DOMAIN}"
STAT_PREFIX_EXPORT: Final = "energy_export"
