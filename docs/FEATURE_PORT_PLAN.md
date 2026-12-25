# Feature port plan: Intelligent Go first

What this fork can take over from the UK `HomeAssistant-OctopusEnergy` integration, starting with
**Intelligent Octopus Go** (smart EV charging). First written in July 2026 without an enrolled account;
the EV part was rewritten on 2026-12-25 against the current API.

**Status:** a real enrolled account is now available. The live schema and Octopus's public pages have
been checked. Nothing has been read from the account yet, so Phase 0 comes first and no EV code is
written before it.

How sure we are is marked where it matters:
- **Schema**: seen in the live schema on 2026-12-25 (the copy in `docs/InstrospectionQuery.json`).
- **Reported**: another project saw it on a real account. Confirm it before relying on it.

## How Intelligent Go works in Spain

From [Octopus's FAQ](https://octopusenergy.es/intelligent-octopus-go) and
[product page](https://octopusenergy.es/tarifa-intelligent-go), read on 2026-12-25:

- It is an add-on to the home tariff. Only the energy the car takes while Octopus controls the charge
  is cheap. The rest of the house pays its normal price, also during a smart charge.
- The invoice shows the normal price. The difference comes back the next month as credit.
- "Cargar ahora" (a boost charge) is billed at the normal home price.
- The customer sets a target percentage and a ready-by time between 04:00 and 11:00. Octopus picks the hours.
- One car per home, and no other service should be controlling the car or charger.
- The price is unclear: the FAQ says 0.068 €/kWh, while the product page also lists 0.07 €/kWh from
  12:00 to 17:00 and 0.13 €/kWh for the rest of the day.

What that means here:
- "Smart charging now" is **not** a cheap-rate signal for the house, unlike in the UK. Names and docs must not suggest it is.
- Anything that starts a boost must say that it costs the normal price.
- "Setting the schedule" means setting the target and the ready-by time.

## What the API offers

| Need | Use | Not this (removal date) |
|---|---|---|
| Car, status, settings | `devices(accountNumber)` | `registeredKrakenflexDevice`, `vehicleChargingPreferences` (2026-03-01) |
| Status | `status.currentState`, `isSuspended` | `status.current` (2027-05-17) |
| What the device supports | `capabilities` | guessing from `provider` (2027-04-15) |
| Planned charges | `flexPlannedDispatches(deviceId)` | `plannedDispatches` (2026-01-16) |
| Past charges, energy, cost | `chargingSessions` on the device | `costOfCharge` (already removed) |
| Target and ready-by time | `setDevicePreferences` | `setVehicleChargePreferences` (2026-01-26) |
| Charge now, stop | `updateBoostCharge` | `triggerBoostCharge`, `deleteBoostCharge` (2026-01-26) |
| Pause, resume | `updateDeviceSmartControl` | `suspendControl`, `resumeControl` (2025-12-11) |

New since the March snapshot: live charging power (`activePower`), battery size, the `capabilities`
list, and a boost that ends at a time or at a battery level.

**Limits.** 50,000 points an hour and a complexity of 200 per request
([API basics](https://docs.oees-kraken.energy/graphql/guides/basics/)). Reported per-field limits:
`flexPlannedDispatches` 5 a minute and `obtainKrakenToken` 3 a minute. They are counted per user, so
the integration shares them with the Octopus app.

## Phase 0: confirm with the real account (read-only)

`scripts/probe_intelligent.py` sends queries only and prints redacted answers. It stays uncommitted. Its
answers, with every identifier replaced, become the test fixtures (this repository is public).

| Question | What it decides |
|---|---|
| Does the car report battery level and charging power? | Whether those two sensors exist |
| Is the target a battery level or an added amount (`targetType`)? | Name and meaning of the target. Reported: chargers use added percentage points |
| Which target range, steps and ready-by times are allowed (`preferenceSetting`)? | Limits of the controls |
| Which `capabilities` are listed, and with which support type? | Which controls exist |
| Do planned charges include `energyAddedKwh`? | The planned energy sensor |
| Is `cost` filled in on charging sessions? | Phase 3. Reported: always empty in Italy |
| How do the add-on and its monthly credit appear (campaign, agreement, `reasonCode`)? | Phase 3 |
| How many points does one refresh use? | The refresh interval |

Run it three times: car unplugged, plugged in with a charge planned, and during a smart charge.

## Phase 1: sensors

### Changes to the current code

1. **Token renewal.** `login()` only runs in the two-hour cycle, but tokens last an hour (reported). Add one shared
   renewal that reads the token's expiry, renews five minutes early and lets only one login run at a time.
2. **First refresh.** `async_config_entry_first_refresh()` runs inside the sensor platform. Move it to
   `async_setup_entry` in `__init__.py`, before the platforms load.
3. **Cleanup.** `_remove_deselected_account_entities` only removes `sensor` entities. Extend it to the new
   platforms. It finds the account by suffix, so every new `unique_id` must end in `_<account slug>`.

### Second coordinator

`OctopusIntelligentCoordinator`, next to the billing one, so an EV failure never affects billing.

- Only runs for accounts with a device. The two-hour cycle checks whether one has appeared, so accounts
  without an EV cost one extra request every two hours and get **no entities**. `KT-CT-4301` means "no device", not an error.
- Reads the device and its planned charges every 3 minutes, and charging sessions every 30 minutes.
- Keeps the last plan when a request fails or hits a limit (`KT-CT-1199`). A failed read must never look
  like "nothing planned".
- "Smart charging now" also updates exactly when a slot starts or ends, not at the next refresh.

### Entities

Grouped under one Home Assistant device per car or charger, with translated names (Spanish and English).

| Entity | Type | Source | Created |
|---|---|---|---|
| Status | sensor (enum) | `currentState`, `isSuspended` | always |
| Smart charging now | binary sensor | inside a `SMART` slot | always |
| Next charge start, next charge end | sensor (timestamp) | first slot not finished | always |
| Planned energy | sensor (kWh) | sum of the slots left | if the API fills it in |
| Battery | sensor (%) | `stateOfCharge` | if the car reports it |
| Charging power | sensor (kW) | `activePower` | if the car reports it |
| Last charge | sensor (kWh) | newest session; attributes: start, end, type, battery added, cost, problem | always |

The target and ready-by time arrive in Phase 2 as controls, so nobody has to move from a sensor to a control later.

Status values, from the API's own descriptions:

| API state | Status |
|---|---|
| `SMART_CONTROL_CAPABLE` | ready |
| `SMART_CONTROL_IN_PROGRESS` | scheduled (planned **or** charging, so not proof of charging) |
| `BOOSTING` | charging now |
| `SMART_CONTROL_OFF`, or `isSuspended` | paused |
| `SMART_CONTROL_NOT_AVAILABLE` | unplugged or away |
| `LOST_CONNECTION` | connection lost |
| `AUTHENTICATION_PENDING`, `AUTHENTICATION_COMPLETE`, `TEST_CHARGE_IN_PROGRESS`, `TEST_CHARGE_NOT_AVAILABLE`, `SETUP_COMPLETE` | setting up |
| `AUTHENTICATION_FAILED`, `TEST_CHARGE_FAILED`, `PENDING_RETIREMENT`, `RETIRED` | needs attention |
| anything new | unknown, logged once |

### Energy dashboard

Two hourly statistics per account, smart and boost kWh, built from finished sessions with each session
spread over its hours. They are keyed by account, not by device, because re-registering a car gives it
a new device id and would start a new series.

## Phase 2: controls

| Control | Home Assistant form | Mutation | Needs capability |
|---|---|---|---|
| Charge target | number | `setDevicePreferences` | `FlexUpdatePreferencesCapability` |
| Ready by | select, listing only allowed times | `setDevicePreferences` | same |
| Both in one step | action `set_charge_preferences` | `setDevicePreferences` | same |
| Smart charging on or off | switch | `updateDeviceSmartControl` | `FlexSuspendDeviceCapability` |
| Charge now (normal price) | switch | `updateBoostCharge` | `FlexTriggerBoostChargeCapability`, `FlexCancelBoostChargeCapability` |
| Charge now until a time or battery level | action `start_boost_charge` | `updateBoostCharge` | same |

A control is created only if the capability's support type is `FLEX_SERVICE`. `THIRD_PARTY_SERVICE`
means it can only be used in another company's app.

Rules for every write:
1. **Send once.** Renew the token beforehand and never repeat a write, not even after a timeout. Then read
   the device again to see what happened.
2. **Report refusals** as a translated error with Octopus's reason (`boostChargeRefusalReasons`, for
   example not at home or already full). An empty answer counts as a failure.
3. **Send all seven days with the same target and time.** Reported: Spain refuses different days with
   `KT-CT-4321`, and refuses `min: null`, so leave `min` out when it is empty. If the account already
   has different days, refuse the change instead of flattening them.
4. **Take limits from `preferenceSetting`**, never from constants.
5. **Use `EntityCategory.CONFIG`**, so turning off everything in a room does not stop a charge.
6. For a boost, send an end time or a battery level, never both. Reported: end times must fall on :00 or :30.

Each control is tested once on the real car, and **the account owner approves each test beforehand**:

| Order | Test | Effect |
|---|---|---|
| 1 | Save the target and time that are already set | None, but it proves the format is right |
| 2 | Change the target by one step and put it back | Octopus recalculates the plan twice |
| 3 | Pause and resume with no charge planned soon | Smart charging is off for a moment |
| 4 | Start a boost and stop it after two minutes | A few cents at the normal price |

Things Home Assistant adds that the app does not have, as documented examples: a different target on
weekdays and weekends, 100% before a trip in the calendar, a reminder when the car is still unplugged at
night, and an alert when a charge ends early.

## Phase 3: cost and savings

- **Monthly EV credit**, once Phase 0 shows how it is labelled on the account.
- **Estimated saving this month**: smart kWh × (home price at that hour − EV price). It needs the EV price
  from the contract, as a setting if the API does not give it.

## Left out on purpose

Registering, re-authenticating or removing a car, grid export (V2G), test charges (deprecated) and the
charging duration cap, unless Phase 0 shows that the cap applies in Spain.

## Work order

Each step is one or more commits on `feature/intelligent-go`, with tests.

1. Refresh the schema snapshot and this plan.
2. Phase 0, and its redacted fixtures.
3. Client: token renewal, `devices()`, `planned_dispatches()`, `charging_sessions()`.
4. Setup changes: first refresh and cleanup.
5. Second coordinator, entities and translations.
6. Energy dashboard statistics.
7. `docs/FEATURES.md`, README and version. **First release, read-only.**
8. Controls, one at a time, each with its approved live test. **Second release.**
9. Cost and savings.

Tests cover at least: no device creates no entities, `{"data": null}`, a failed plan request keeps the
last plan, slot start and end to the second, daylight saving changes, every status value, and that a
write is never sent twice.

## Other UK features

| UK feature | Spain | Decision |
|---|---|---|
| Cost tracker (cost of a power sensor by day, week, month) | Needs no API | **Next after the EV work** |
| Cheapest hours, target rates | Useful with 2.0TD prices and solar surplus | Optional, designed for Spain |
| Tariff comparison | Spanish product model differs | Optional, lower confidence |
| "Data last retrieved" sensors | Generic | Optional |
| Consumption, cost, rates | Already covered in Spanish form | Done |
| Gas | In the schema, not connected | Wait for a user with gas |
| Octoplus, Wheel of Fortune, Greener Nights, heat pump, Home Mini and Pro | UK only | Skip |

The cost tracker and the tariff comparison also need a place in the options flow, which today only
handles sign-in and account selection.

## References

- [octopus-kia](https://github.com/zako-devops/octopus-kia): Spain. Boost, stop and target changes tested on a real car in November 2026.
- [HomeAssistant-OctopusEnergyIT](https://github.com/samuelebistoletti/HomeAssistant-OctopusEnergyIT): Italy. Same API; source of most reported limits.
- [octopus_germany](https://github.com/thecem/octopus_germany): Germany. Same API.
- [HomeAssistant-OctopusEnergy](https://github.com/BottlecapDave/HomeAssistant-OctopusEnergy): UK. The original feature set.
