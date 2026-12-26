from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.selector import (
    EntitySelector,
    EntitySelectorConfig,
    NumberSelector,
    NumberSelectorConfig,
    NumberSelectorMode,
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TextSelector,
    TextSelectorConfig,
    TextSelectorType,
)

from .const import (
    AUTH_OPTIONS,
    CONF_ACCOUNTS,
    CONF_APIKEY,
    CONF_AUTH_TYPE,
    CONF_CAR,
    CONF_CAR_AMPS_ENTITY,
    CONF_CAR_ID,
    CONF_CAR_MAX_AMPS,
    CONF_CAR_PHASES,
    CONF_CAR_TARGET,
    CONF_CAR_VOLTAGE,
    CONF_EMAIL,
    CONF_PASSWORD,
    DOMAIN,
)
from .lib.octopus_spain_fork import OctopusSpain

_LOGGER = logging.getLogger(__name__)

AUTH_SELECTOR = SelectSelector(
    SelectSelectorConfig(options=AUTH_OPTIONS, mode=SelectSelectorMode.DROPDOWN, multiple=False)
)
API_KEY_SELECTOR = TextSelector(TextSelectorConfig(multiline=False, type=TextSelectorType.PASSWORD))
EMAIL_SELECTOR = TextSelector(TextSelectorConfig(multiline=False, type=TextSelectorType.EMAIL))
PASSWORD_SELECTOR = TextSelector(TextSelectorConfig(multiline=False, type=TextSelectorType.PASSWORD))
AUTH_TYPE_CREDENTIALS = AUTH_OPTIONS[0]
AUTH_TYPE_APIKEY = AUTH_OPTIONS[1]
CONF_HAS_APIKEY = "has_apikey"
CONF_GENERATE_APIKEY = "generate_apikey"


def _auth_schema(default: bool | None = None) -> vol.Schema:
    value = True if default is None else default
    return vol.Schema({vol.Required(CONF_HAS_APIKEY, default=value): bool})


def _auth_type_schema(default: str | None = None) -> vol.Schema:
    value = default or AUTH_OPTIONS[0]
    return vol.Schema({vol.Required(CONF_AUTH_TYPE, default=value): AUTH_SELECTOR})


def _api_key_schema(default: str | None = None) -> vol.Schema:
    key = vol.Required(CONF_APIKEY, default=default) if default is not None else vol.Required(CONF_APIKEY)
    return vol.Schema({key: API_KEY_SELECTOR})


def _credentials_schema(
    email_default: str | None = None,
    password_default: str | None = None,
    generate_apikey_default: bool = False,
) -> vol.Schema:
    email_key = (
        vol.Required(CONF_EMAIL, default=email_default)
        if email_default is not None
        else vol.Required(CONF_EMAIL)
    )
    password_key = (
        vol.Required(CONF_PASSWORD, default=password_default)
        if password_default is not None
        else vol.Required(CONF_PASSWORD)
    )
    generate_key = vol.Required(CONF_GENERATE_APIKEY, default=generate_apikey_default)
    return vol.Schema(
        {
            email_key: EMAIL_SELECTOR,
            password_key: PASSWORD_SELECTOR,
            generate_key: bool,
        }
    )


def _credentials_schema_basic(
    email_default: str | None = None, password_default: str | None = None
) -> vol.Schema:
    email_key = (
        vol.Required(CONF_EMAIL, default=email_default)
        if email_default is not None
        else vol.Required(CONF_EMAIL)
    )
    password_key = (
        vol.Required(CONF_PASSWORD, default=password_default)
        if password_default is not None
        else vol.Required(CONF_PASSWORD)
    )
    return vol.Schema({email_key: EMAIL_SELECTOR, password_key: PASSWORD_SELECTOR})


def _generated_api_key_schema(default: str | None = None) -> vol.Schema:
    key = vol.Required(CONF_APIKEY, default=default) if default is not None else vol.Required(CONF_APIKEY)
    return vol.Schema({key: API_KEY_SELECTOR})


def _accounts_schema(
    choices: list[dict[str, Any]], selected: list[str] | None
) -> vol.Schema:
    """Build a checkbox list of accounts, defaulting to the selected set (or all)."""
    options = {choice["number"]: choice.get("label") or choice["number"] for choice in choices}
    default = [number for number in (selected or list(options)) if number in options]
    if not default:
        default = list(options)
    return vol.Schema(
        {vol.Required(CONF_ACCOUNTS, default=default): cv.multi_select(options)}
    )


def _number_selector(lowest: float, highest: float, unit: str) -> NumberSelector:
    return NumberSelector(
        NumberSelectorConfig(
            min=lowest, max=highest, step=1, unit_of_measurement=unit, mode=NumberSelectorMode.BOX
        )
    )


def _car_schema(cars: dict[str, str], current: dict[str, Any]) -> vol.Schema:
    """Build the form of the charge estimate. Leaving the amps sensor empty turns it off."""
    chosen = current.get(CONF_CAR_ID)
    options = [SelectOptionDict(value=device_id, label=name) for device_id, name in cars.items()]
    return vol.Schema(
        {
            vol.Required(CONF_CAR_ID, default=chosen if chosen in cars else next(iter(cars))): SelectSelector(
                SelectSelectorConfig(options=options, mode=SelectSelectorMode.DROPDOWN)
            ),
            vol.Optional(
                CONF_CAR_AMPS_ENTITY,
                description={"suggested_value": current.get(CONF_CAR_AMPS_ENTITY)},
            ): EntitySelector(EntitySelectorConfig(domain=["sensor", "number"], device_class="current")),
            vol.Required(CONF_CAR_MAX_AMPS, default=current.get(CONF_CAR_MAX_AMPS, 16)): _number_selector(5, 32, "A"),
            vol.Required(CONF_CAR_TARGET, default=current.get(CONF_CAR_TARGET, 80)): _number_selector(10, 100, "%"),
            vol.Required(CONF_CAR_VOLTAGE, default=current.get(CONF_CAR_VOLTAGE, 230)): _number_selector(200, 250, "V"),
            vol.Required(CONF_CAR_PHASES, default=current.get(CONF_CAR_PHASES, "1")): SelectSelector(
                SelectSelectorConfig(options=["1", "3"], mode=SelectSelectorMode.DROPDOWN)
            ),
        }
    )


class PlaceholderHub:
    def __init__(self, email: str, password: str) -> None:
        """Initialize."""
        self.email = email
        self.password = password


class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    def __init__(self) -> None:
        self._auth_type: str | None = None
        self._cached_data: dict[str, Any] = {}
        self._account_choices: list[dict[str, Any]] = []
        self._auth_data: dict[str, Any] = {}

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return OptionFlowHandler(config_entry)

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is None:
            auth_default = self._cached_data.get(CONF_HAS_APIKEY)
            return self.async_show_form(step_id="user", data_schema=_auth_schema(auth_default))

        has_apikey = user_input[CONF_HAS_APIKEY]
        self._cached_data[CONF_HAS_APIKEY] = has_apikey

        if has_apikey:
            self._auth_type = AUTH_TYPE_APIKEY
            self._cached_data[CONF_AUTH_TYPE] = self._auth_type
            return await self.async_step_apikey()
        self._auth_type = AUTH_TYPE_CREDENTIALS
        self._cached_data[CONF_AUTH_TYPE] = self._auth_type
        return await self.async_step_credentials()

    async def async_step_apikey(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        default_key = self._cached_data.get(CONF_APIKEY)
        schema = _api_key_schema(default_key)

        if user_input is None:
            return self.async_show_form(step_id="apikey", data_schema=schema)

        apikey = user_input[CONF_APIKEY]
        self._cached_data[CONF_APIKEY] = apikey
        self._cached_data.setdefault(CONF_EMAIL, None)
        self._cached_data.setdefault(CONF_PASSWORD, None)
        return await self._validate_and_discover(schema, "apikey")

    async def async_step_credentials(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        email_default = self._cached_data.get(CONF_EMAIL)
        password_default = self._cached_data.get(CONF_PASSWORD)
        generate_default = self._cached_data.get(CONF_GENERATE_APIKEY, False)
        schema = _credentials_schema(email_default, password_default, generate_default)

        if user_input is None:
            return self.async_show_form(step_id="credentials", data_schema=schema)

        self._cached_data[CONF_EMAIL] = user_input[CONF_EMAIL]
        self._cached_data[CONF_PASSWORD] = user_input[CONF_PASSWORD]
        self._cached_data[CONF_GENERATE_APIKEY] = user_input[CONF_GENERATE_APIKEY]
        self._cached_data[CONF_APIKEY] = None

        if user_input[CONF_GENERATE_APIKEY]:
            api = OctopusSpain(user_input[CONF_EMAIL], user_input[CONF_PASSWORD], None)
            if not await api.login():
                return self.async_show_form(
                    step_id="credentials",
                    data_schema=schema,
                    errors={"base": "invalid_auth"},
                )
            generated_api_key = await api.regenerate_api_key()
            if not generated_api_key:
                return self.async_show_form(
                    step_id="credentials",
                    data_schema=schema,
                    errors={"base": "cannot_generate_apikey"},
                )

            self._cached_data[CONF_APIKEY] = generated_api_key
            self._cached_data[CONF_AUTH_TYPE] = AUTH_TYPE_APIKEY
            return await self.async_step_generated_apikey()

        return await self._validate_and_discover(schema, "credentials")

    async def async_step_generated_apikey(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        default_key = self._cached_data.get(CONF_APIKEY)
        schema = _generated_api_key_schema(default_key)
        if user_input is None:
            return self.async_show_form(step_id="generated_apikey", data_schema=schema)

        apikey = user_input[CONF_APIKEY]
        self._cached_data[CONF_APIKEY] = apikey
        self._cached_data[CONF_AUTH_TYPE] = AUTH_TYPE_APIKEY
        self._cached_data[CONF_EMAIL] = None
        self._cached_data[CONF_PASSWORD] = None
        return await self._validate_and_discover(schema, "generated_apikey")

    async def _validate_and_discover(self, schema: vol.Schema, step_id: str) -> FlowResult:
        auth_type = self._cached_data.get(CONF_AUTH_TYPE, AUTH_TYPE_CREDENTIALS)
        email = self._cached_data.get(CONF_EMAIL)
        password = self._cached_data.get(CONF_PASSWORD)
        apikey = self._cached_data.get(CONF_APIKEY)

        api = OctopusSpain(email, password, apikey)
        if not await api.login():
            return self.async_show_form(
                step_id=step_id,
                data_schema=schema,
                errors={"base": "invalid_auth"},
            )

        self._auth_data = {
            CONF_AUTH_TYPE: auth_type,
            CONF_EMAIL: email,
            CONF_PASSWORD: password,
            CONF_APIKEY: apikey,
        }
        # Discover the account(s) so the user can choose which ones to load.
        self._account_choices = await api.account_choices()
        if len(self._account_choices) <= 1:
            # Nothing to choose: load the single account (or all, if none).
            selected = [choice["number"] for choice in self._account_choices]
            return self.async_create_entry(
                data={**self._auth_data, CONF_ACCOUNTS: selected},
                title="Octopus Spain",
            )
        return await self.async_step_accounts()

    async def async_step_accounts(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        schema = _accounts_schema(self._account_choices, None)
        if user_input is None:
            return self.async_show_form(step_id="accounts", data_schema=schema)

        selected = user_input[CONF_ACCOUNTS]
        if not selected:
            return self.async_show_form(
                step_id="accounts",
                data_schema=schema,
                errors={"base": "no_accounts_selected"},
            )
        return self.async_create_entry(
            data={**self._auth_data, CONF_ACCOUNTS: selected},
            title="Octopus Spain",
        )


class OptionFlowHandler(config_entries.OptionsFlow):
    def __init__(self, config_entry):
        base = {**config_entry.data, **dict(config_entry.options)}
        self._cached_data: dict[str, Any] = {
            CONF_AUTH_TYPE: base.get(CONF_AUTH_TYPE, AUTH_TYPE_CREDENTIALS),
            CONF_EMAIL: base.get(CONF_EMAIL),
            CONF_PASSWORD: base.get(CONF_PASSWORD),
            CONF_APIKEY: base.get(CONF_APIKEY),
            CONF_ACCOUNTS: base.get(CONF_ACCOUNTS),
        }
        self._account_choices: list[dict[str, Any]] = []
        self._auth_data: dict[str, Any] = {}

    def _cars(self) -> dict[str, str]:
        """Return the names of the cars Octopus knows, by id. None if it is not loaded."""
        runtime = getattr(self.config_entry, "runtime_data", None)
        if runtime is None:
            return {}
        return {device_id: car.device.name for device_id, car in runtime.intelligent.data.items()}

    async def async_step_init(self, user_input=None):
        """Ask what to change, or go straight to the login when there is no car."""
        if self._cars():
            return self.async_show_menu(step_id="init", menu_options=["car", "login"])
        return await self.async_step_login()

    async def async_step_car(self, user_input=None):
        """Choose where the car's amps come from."""
        options = self.config_entry.options
        saved = {**self.config_entry.data, **options}.get(CONF_CAR) or {}
        if user_input is None:
            return self.async_show_form(step_id="car", data_schema=_car_schema(self._cars(), saved))
        return self.async_create_entry(title="", data={**options, CONF_CAR: user_input})

    async def async_step_login(self, user_input=None):
        auth_default = self._cached_data.get(CONF_AUTH_TYPE)
        schema = _auth_type_schema(auth_default)
        if user_input is None:
            return self.async_show_form(step_id="login", data_schema=schema)

        auth_type = user_input[CONF_AUTH_TYPE]
        self._cached_data[CONF_AUTH_TYPE] = auth_type

        if auth_type == AUTH_TYPE_APIKEY:
            return await self.async_step_apikey()
        return await self.async_step_credentials()

    async def async_step_apikey(self, user_input=None):
        default_key = self._cached_data.get(CONF_APIKEY)
        schema = _api_key_schema(default_key)
        if user_input is None:
            return self.async_show_form(step_id="apikey", data_schema=schema)

        self._cached_data[CONF_APIKEY] = user_input[CONF_APIKEY]
        self._cached_data[CONF_EMAIL] = None
        self._cached_data[CONF_PASSWORD] = None
        return await self._validate_and_discover(schema, "apikey")

    async def async_step_credentials(self, user_input=None):
        email_default = self._cached_data.get(CONF_EMAIL)
        password_default = self._cached_data.get(CONF_PASSWORD)
        schema = _credentials_schema_basic(email_default, password_default)
        if user_input is None:
            return self.async_show_form(step_id="credentials", data_schema=schema)

        self._cached_data[CONF_EMAIL] = user_input[CONF_EMAIL]
        self._cached_data[CONF_PASSWORD] = user_input[CONF_PASSWORD]
        self._cached_data[CONF_APIKEY] = None
        return await self._validate_and_discover(schema, "credentials")

    async def _validate_and_discover(self, schema: vol.Schema, step_id: str) -> FlowResult:
        auth_type = self._cached_data.get(CONF_AUTH_TYPE, AUTH_TYPE_CREDENTIALS)
        email = self._cached_data.get(CONF_EMAIL)
        password = self._cached_data.get(CONF_PASSWORD)
        apikey = self._cached_data.get(CONF_APIKEY)

        api = OctopusSpain(email, password, apikey)
        if not await api.login():
            return self.async_show_form(
                step_id=step_id,
                data_schema=schema,
                errors={"base": "invalid_auth"},
            )

        self._auth_data = {
            CONF_AUTH_TYPE: auth_type,
            CONF_EMAIL: email,
            CONF_PASSWORD: password,
            CONF_APIKEY: apikey,
        }
        self._account_choices = await api.account_choices()
        if len(self._account_choices) <= 1:
            selected = [choice["number"] for choice in self._account_choices]
            return self.async_create_entry(
                title="", data={**self.config_entry.options, **self._auth_data, CONF_ACCOUNTS: selected}
            )
        return await self.async_step_accounts()

    async def async_step_accounts(self, user_input=None):
        schema = _accounts_schema(self._account_choices, self._cached_data.get(CONF_ACCOUNTS))
        if user_input is None:
            return self.async_show_form(step_id="accounts", data_schema=schema)

        selected = user_input[CONF_ACCOUNTS]
        if not selected:
            return self.async_show_form(
                step_id="accounts",
                data_schema=schema,
                errors={"base": "no_accounts_selected"},
            )
        return self.async_create_entry(
            title="", data={**self.config_entry.options, **self._auth_data, CONF_ACCOUNTS: selected}
        )

