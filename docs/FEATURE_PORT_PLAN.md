# Feature port plan: Intelligent Go first

What this fork can take over from the UK `HomeAssistant-OctopusEnergy` integration, starting with
**Intelligent Octopus Go** (smart EV charging). First written in July 2026 without an enrolled account;
the EV part was rewritten on 2026-12-25 against the current API.

**Status:** the sensors of Phase 1 and the controls of Phase 2 are built. The sensors were checked against a
real account. Every control was tried on it on 2026-12-26 (see "Live results of the controls"). The energy statistics are not built. Phase 0 is mostly done. A real enrolled account was read on 2026-12-25 and confirmed the
data and every planned control, during a boost, during a smart charge and unplugged. Still to see: the
half-hour energy of a smart charge. During those reads the owner made every change in the Octopus app.

"Reported" marks something another project saw on a real account that we have not confirmed ourselves.

## How Intelligent Go works in Spain

From [Octopus's FAQ](https://octopusenergy.es/intelligent-octopus-go) and
[product page](https://octopusenergy.es/tarifa-intelligent-go), read on 2026-12-25:

- It is an add-on to the home tariff. Only the energy the car takes while Octopus controls the charge
  is cheap. The rest of the house pays its normal price, also during a smart charge.
- The invoice shows the normal price. The difference comes back the next month as credit.
- "Cargar ahora" (a boost charge) is billed at the normal home price.
- The customer sets a target percentage and a ready-by time between 04:00 and 11:00. Octopus picks the hours.
- One car per home, and no other service should be controlling the car or charger.
- The price depends on the hour: **0.068 €/kWh from 12:00 to 17:00** (the solar hours) and **0.13 €/kWh
  the rest of the day**, confirmed by a customer's contract. No public page says whether taxes are
  included. The site lists home prices with taxes, so these probably include them too.

What that means here:
- "Smart charging now" is **not** a cheap-rate signal for the house, unlike in the UK. Names and docs must not suggest it is.
- Anything that starts a boost must say that it costs the normal price.
- "Setting the schedule" means setting the target and the ready-by time.
- Almost all of the saving is in the solar hours. The car must be plugged in at home then, and still need charge.
- Prices must be compared on the same tax basis. The API gives home prices both ways (`variableTerm`,
  `variableTermWithTaxes`).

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

**Limits**, read from `rateLimitInfo`: `flexPlannedDispatches` 5 a minute, `obtainKrakenToken` 3 a
minute, `completedDispatches` and each control 300 an hour. Points are not a concern: 200,000 an hour on
the account we read (50,000 is [the default](https://docs.oees-kraken.energy/graphql/guides/basics/)), and
one run of every query used under 300. Limits are counted per user, so the integration shares them with
the Octopus app. A single request may not exceed a complexity of 200.

## Phase 0: what the real account shows

Read with `scripts/probe_intelligent.py`, which sends queries only and prints redacted answers. It stays
uncommitted. Checked on an account with a car connected directly (no smart charger), during a boost and
during a smart charge, and on a second account without a car.

| Question | Answer | What it means |
|---|---|---|
| Battery level and charging power? | Both, each with its own time. Power only updates when it changes | Both sensors can exist |
| What is the target? | A battery level (`ABSOLUTE_STATE_OF_CHARGE`) | "Charge to 80%". Reported: chargers use added percentage points instead |
| Allowed values? | 10 to 100% in steps of 1, and 04:00 to 11:00 every 30 minutes | A number and a select |
| Which controls? | Preferences, pause, boost and cancel boost, all `FLEX_SERVICE` | Every planned control is possible. There is no charging duration cap |
| Planned charges? | A boost is listed too, as type `BOOST`. Energy is negative | Check the type, and use absolute values |
| After a change? | When the owner stopped a boost, the plan was empty for about two minutes. Then `SMART` slots appeared and the state went from `SMART_CONTROL_CAPABLE` to `SMART_CONTROL_IN_PROGRESS` | An empty plan with the state "ready" can just mean Octopus is still planning |
| When the target is lowered? | Below the battery level, every slot disappeared and the charge stopped within a minute | A target change is enough to stop charging. See "solar hours" below |
| Does the target affect the car? | Yes. Octopus also set the car's **own charge limit** to it (`stateOfChargeLimit.upperSocLimit`) | A low target also limits charging away from home |
| Unplugged? | `SMART_CONTROL_NOT_AVAILABLE` and an empty plan. The power went to 0 about a minute later | Show 0 kW when unplugged, whatever the last reading says |
| How long will it take? | The plan follows the registered charger power (`chargePointPowerOutput`), not the real one. The car drew about 40% more than planned | Do not work out the finish time from the plan alone |
| Past charges? | A session in progress is listed with its **planned** end and energy. In the two sessions we saw, `cost` was empty, and `dispatches` was empty once finished. When Octopus re-plans, it closes the session (`CHARGING_OPTIMISATION_CREATED`) and joins the pieces a few minutes after the charge ends | Only trust finished sessions, join the pieces, and calculate the cost ourselves |
| Are the kWh right? | For the smart charge, yes: they match the battery's gain plus normal losses. The last part of a boost was counted too low | Fine for smart charges, which are the ones refunded |
| Energy already charged? | `completedDispatches`: kWh per half hour, 12 hours back. The boost appeared within about 15 minutes, but nothing from the smart charge after 45. `source` is `unknown` | Not reliable enough for statistics until a smart charge shows up |
| Longer history for the car? | No: `measurements` with the car's id fails (`KT-CT-7899`) | Keep our own history |
| The EV price? | Not in the API: `agreementRates` answers `KT-CT-1111` | It has to be a setting |
| The monthly credit? | It has its own ledger, `FLEXIBILITY_TARIFFS_CREDIT_STORAGE_LEDGER`, still empty | Read that ledger. Its labels can be checked after the first credit |
| No car? | `devices` is an empty list, `completedDispatches` answers `KT-CT-4301` | Create no entities |

Test fixtures copy these shapes with invented values, because this repository is public.

### Live results of the controls

One car connected directly, on 2026-12-26 at night, with the battery at its target:

- **Target, ready-by time, pause and resume:** Octopus recorded each one within half a minute and left the other settings alone.
- **Boost:** the car started 15 seconds later, after the solar hours automation raised the target (which is also the car's limit).
- **Stopping a boost:** Octopus closed the session at once, but the car kept charging for three more minutes. The target sent one second after the stop was accepted and then lost: Octopus went back to the old one within about a minute, and planned a smart charge up to it. Sending it again worked. The blueprint now reacts to that.
- Still unknown: whether a paused car with room in the battery starts charging by itself.

### Can charging stay inside the solar hours?

Octopus picks the hours, and the ready-by time cannot be later than 11:00, so there is no direct way to ask.
But it does use those hours: with the car plugged in early in the afternoon and below its target, the new
plan started at once. About 60% of the energy fell before 17:00, and the rest in the early evening and early
morning (one observation).

So **"solar hours only"** is possible with the Phase 2 controls, and the owner has tested the key step in the
Octopus app: lowering the target removes the remaining slots. The rule would be:

- Plugged in from 12:00 to 17:00: the high target.
- Plugged in at any other time: a target no higher than the current battery level.
- Unplugged: the high target again, because the target is also the car's own limit. Otherwise a trip would
  start with a car that refuses to charge.

The alternative, pausing at 17:00 and resuming at 12:00, is riskier: a paused car may start charging by
itself at the home price.

## Phase 1: sensors

Built on 2026-12-25, except for the energy dashboard: `lib/charging.py` (queries and rules),
`coordinator.py`, `intelligent.py` (entities) and `binary_sensor.py`.

### Changes to the existing code

1. **Token renewal.** `ensure_token()` reads the token's expiry, renews it five minutes early and lets only
   one login run at a time. After a refused login the coordinator waits 30 minutes, because Kraken blocks
   users who log in too often (reported: `KT-CT-1136`).
2. **First refresh.** It moved from the sensor platform to `async_setup_entry` in `__init__.py`, as Home
   Assistant requires with more than one platform.
3. **Cleanup.** Deselecting an account now removes entities of every platform. It finds the account by
   suffix, so every new `unique_id` must end in `_<account slug>`.

### Second coordinator

`OctopusIntelligentCoordinator`, next to the billing one, so an EV failure never affects billing.

- Only runs for accounts with a device. The two-hour cycle checks whether one has appeared, so accounts
  without an EV cost one extra request every two hours and get **no entities**. `KT-CT-4301` means "no device", not an error.
- Reads the device and its planned charges every 3 minutes, and charging sessions every 30 minutes.
- Keeps the last plan for up to 30 minutes when a request fails or hits a limit (`KT-CT-1199`), then shows
  it as unknown. A failed read must never look like "nothing planned".
- "Smart charging now" also updates exactly when a slot starts or ends, not at the next refresh.

### Entities

Grouped under one Home Assistant device per car or charger, with translated names (Spanish and English).

| Entity | Type | Source | Created |
|---|---|---|---|
| Status | sensor (enum) | `currentState`, `isSuspended` | always |
| Smart charging now | binary sensor | inside a planned slot of type `SMART` (a boost does not count) | always |
| Next charge start, next charge end | sensor (timestamp) | first slot not finished | always |
| Planned energy | sensor (kWh) | sum of the slots left; attributes: kWh in solar hours, in other hours and by boost, and the list of slots | always |
| Battery | sensor (%) | `stateOfCharge` | if the car reports it |
| Charging power | sensor (kW) | `activePower` | if the car reports it |
| Last charge | sensor (kWh) | newest **finished** session; attributes: start, end, type, battery added, problem | always |

Status values, from the API's own descriptions:

| API state | Status |
|---|---|
| `SMART_CONTROL_CAPABLE` | ready |
| `SMART_CONTROL_IN_PROGRESS` | smart charging during a `SMART` slot, otherwise scheduled. The API uses one state for both |
| `BOOSTING` | charging now at the normal price |
| `SMART_CONTROL_OFF`, or `isSuspended` | paused |
| `SMART_CONTROL_NOT_AVAILABLE` | unplugged or away |
| `LOST_CONNECTION` | connection lost |
| `AUTHENTICATION_PENDING`, `AUTHENTICATION_COMPLETE`, `TEST_CHARGE_IN_PROGRESS`, `TEST_CHARGE_NOT_AVAILABLE`, `SETUP_COMPLETE` | setting up |
| `AUTHENTICATION_FAILED`, `TEST_CHARGE_FAILED`, `PENDING_RETIREMENT` | needs attention |
| `RETIRED` | the car is not shown |
| anything new | unknown, logged once |

### Energy dashboard (not built yet)

Two hourly statistics per account, smart and boost kWh. Hourly data is enough to separate solar hours from
the rest. They are keyed by account, not by device, because re-registering a car gives it a new device id
and would start a new series.

The source is still open, and statistics are hard to correct afterwards. `completedDispatches` has real half
hours but did not show the smart charge. `chargingSessions` has the right total, but not when the energy
flowed inside a long night session. Decide after seeing a smart charge the next day.

## Phase 2: controls

Built on 2026-12-25: `number.py`, `select.py`, `switch.py`, `actions.py`, the write rules in
`coordinator.py`, and a blueprint for the solar hours. Tested with a fake Octopus only.

| Control | Home Assistant form | Mutation | Needs capability |
|---|---|---|---|
| Charge target | number | `setDevicePreferences` | `FlexUpdatePreferencesCapability` |
| Ready by | select, listing only allowed times | `setDevicePreferences` | same |
| Both in one step | action `set_charge_preferences` | `setDevicePreferences` | same |
| Smart charging on or off | switch | `updateDeviceSmartControl` | `FlexSuspendDeviceCapability` |
| Charge now (normal price) | switch | `updateBoostCharge` | `FlexTriggerBoostChargeCapability`, `FlexCancelBoostChargeCapability` |
| Charge now until a time or battery level | action `start_boost_charge` | `updateBoostCharge` | same |
| Solar hours only | blueprint, on top of the charge target | none of its own | same as the target |

A control is created only if the capability's support type is `FLEX_SERVICE`. `THIRD_PARTY_SERVICE`
means it can only be used in another company's app.

Rules for every write:
1. **Send once, one at a time.** Renew the token beforehand and never repeat a write, not even after a
   timeout. Then read the device again to see what happened, every 45 seconds for three minutes. Until
   Octopus returns the new value, the control shows the requested one, so it does not jump back.
2. **Report refusals** as a translated error with Octopus's reason (`boostChargeRefusalReasons`, for
   example not at home or already full). An empty answer counts as a failure.
3. **Send all seven days with the same target and time.** Reported: Spain refuses different days with
   `KT-CT-4321`, and refuses `min: null`, so leave `min` out when it is empty. If the account already
   has different days, refuse the change instead of flattening them.
4. **Take limits from `preferenceSetting`**, never from constants.
5. **Use `EntityCategory.CONFIG`**, so turning off everything in a room does not stop a charge.
6. For a boost, send an end time or a battery level, never both. The schema accepts any whole minute.
   Reported from Italy: end times must fall on :00 or :30.

Each control still has to be tested once on the real car, **by the account owner**:

| Order | Test | Effect |
|---|---|---|
| 1 | Save the target and time that are already set | None, but it proves the format is right |
| 2 | Change the target by one step and put it back | Octopus recalculates the plan twice |
| 3 | Pause and resume with no charge planned soon | Smart charging is off for a moment |
| 4 | Start a boost and stop it after two minutes | A few cents at the normal price |

Things Home Assistant adds that the app does not have, as documented examples: solar hours only (see
Phase 0), a different target on weekdays and weekends, 100% before a trip in the calendar, a reminder when the car is still unplugged at
night, and an alert when a charge ends early.

## Phase 3: cost and savings

Needs two settings, the solar price and the price for other hours, entered with taxes. Defaults: 0.068 and
0.13 €/kWh.

- **Cost of the planned charge** and **of the last charge**, by hour. A boost uses the home price.
- **Estimated credit this month**: for each hour, smart kWh × (home price − EV price). Whether an hour
  where the home price is lower counts as zero or is charged is not documented, so assume zero and check
  it against the first real credit.
- **Monthly EV credit** from the flexibility ledger.

## Left out on purpose

Registering, re-authenticating or removing a car, grid export (V2G), test charges (deprecated) and the
charging duration cap (it does not apply in Spain).

## Work order

Each step is one or more commits on `feature/intelligent-go`, with tests.

1. ✅ Refresh the schema snapshot and this plan.
2. ✅ Phase 0, and fixtures with invented values. Still to see: a smart charge by half hours.
3. ✅ Client: token renewal, devices, planned charges and charging sessions.
4. ✅ Setup changes: first refresh and cleanup.
5. ✅ Second coordinator, entities and translations.
6. Energy dashboard statistics.
7. `docs/FEATURES.md`, README and version. **First release, read-only.**
8. ✅ Controls and the solar hours blueprint. Still to do: the live tests. **Second release.**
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
