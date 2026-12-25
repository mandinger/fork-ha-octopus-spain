# Queries

Total `Query` operations: **247**

## `a629Details(cups: String!, nif: String)`

- Return type: `A629Details`
- Description: Retrieve A629 supply point information including acceptance, rejection or error details. The possible errors that can be raised are: - KT-ES-4504: A529 requests are currently not implemented for the provided DNO. - KT-ES-4505: A529 requests are currently not configured for the provided DNO. - KT-ES-4506: Unauthorized A529 call. - KT-ES-4507: Unexpected error retrieving A529 details. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `cups` | `String!` |  | Universal Supply Point code. |
| `nif` | `String` |  | Spanish tax identification number. |

## `account(accountNumber: String!)`

- Return type: `Account`
- Description: Get details about an account. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |

## `accountBillingInfo(accountNumber: String!)`

- Return type: `AccountBillingInfo`
- Description: Get details about an account's billing info. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number to retrieve the billing info. |

## `accountByReferralCode(referralCode: String!)`

- Return type: `Account`
- Description: Get the account that is linked to the given referral code. Returns null if the referral code is not linked to an account.

| Arg | Type | Default | Description |
|---|---|---|---|
| `referralCode` | `String!` |  | The referral code linked to an account. |

## `accountByWorkflowId(workflowId: ID!)`

- Return type: `Account`
- Description: Get the account associated with a workflow. Looks for an account number in the workflow context model, then workflow context, then in step states. Returns null if no account number is found anywhere in the workflow. The possible errors that can be raised are: - KT-CT-10360: Workflow not found. - KT-CT-4177: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `workflowId` | `ID!` |  | The ID of the workflow to look up the associated account for. |

## `accountChargeReasons`

- Return type: `[ChargeReasonType]`
- Description: Available reasons for use in account charge mutations.

## `accountCollectionProcessDetails(accountNumber: String!)`

- Return type: `[CollectionProcessDetailsType]`
- Description: A list of all collection process record details for an account. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11219: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |

## `accountContract(identifier: String, accountNumber: String, version: Int)`

- Return type: `Contract`
- Description: Get details about an account contract. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10005: Missing required parameter: either identifier or accountNumber must be provided. - KT-CT-10006: Account not found. - KT-CT-10076: Invalid contract identifier. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String` |  | The identifier of the contract. |
| `accountNumber` | `String` |  | The account number to find the contract for. |
| `version` | `Int` |  | The version of the contract. |

## `accountCreditReasons`

- Return type: `[CreditReasonType]`
- Description: Available reasons for use in account credit mutations.

## `accountDebtPosition(accountNumber: String!, asOn: Date)`

- Return type: `AccountDebtPositionType`
- Description: The delinquent debt position for an account and its ledgers. The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-11613: Delinquent debt tracking is not configured for this client. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to retrieve debt position for. |
| `asOn` | `Date` |  | The date to retrieve the debt position for. If not provided, defaults to today. Allows querying historical debt positions. If a future date is provided, it is clamped to today. |

## `accountDebtPositionsByCustomerIdentifier(identifier: String!, asOn: Date)`

- Return type: `[CustomerAccountDebtPositionType!]!`
- Description: The delinquent debt position for each account owned by a customer identifier. What the identifier is depends on the territory. An identifier that owns no accounts returns an empty list. Positions do not include account or ledger numbers. The possible errors that can be raised are: - KT-CT-11613: Delinquent debt tracking is not configured for this client. - KT-CT-11618: Looking up accounts by customer identifier is not supported for this client. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String!` |  | The customer identifier to retrieve debt positions for. What the identifier is depends on the territory. |
| `asOn` | `Date` |  | The date to retrieve the debt positions for. If not provided, defaults to today. Allows querying historical debt positions. If a future date is provided, it is clamped to today. |

## `accountIoEligibility(accountNumber: String!, propertyId: Int)`

- Return type: `AccountIoEligibility`
- Description: Determines whether an account is eligible to register devices with SmartFlex. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4323: Unauthorized. - KT-CT-4393: Unable to check account eligibility. - KT-CT-6622: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `propertyId` | `Int` |  | The property's id where the device will be registered to. Note: in future, eligibility checks will be dependent on the property id and it will be a required input. |

## `accountNumberByLedgerNumber(ledgerNumber: String!)`

- Return type: `String`
- Description: Get the number of the account that owns the given ledger. The possible errors that can be raised are: - KT-CT-3822: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `ledgerNumber` | `String!` |  | Kraken ledger number. |

## `accountPaymentInfo(accountNumber: String!)`

- Return type: `AccountPaymentInfo`
- Description: Get details about an account's payments info. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number to retrieve the payment info. |

## `accountReference(value: String)`

- Return type: `[AccountReferenceType]`
- Description: List of matching account references. The possible errors that can be raised are: - KT-CT-8310: Invalid data. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `value` | `String` |  | Filter account references by this value. |

## `accountUser(email: String, number: ID, externalId: ID, detail: AccountUserDetailInput)`

- Return type: `EspAccountUserType`
- Description: Retrieve an account user. The possible errors that can be raised are: - KT-CT-5418: Account user not found. - KT-CT-5415: Account user not found. - KT-CT-5423: Account user not found. - KT-CT-5424: Invalid data. - KT-CT-5421: Account user not found. - KT-CT-5425: Account user not found. - KT-CT-5427: Account user not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `email` | `String` |  | Email associated with an account user. |
| `number` | `ID` |  | Kraken number associated with an account user. |
| `externalId` | `ID` |  | External ID associated with an account user. |
| `detail` | `AccountUserDetailInput` |  | Account user detail namespace/value pair which uniquely identifies a user. |

## `accounts(phoneNumber: String, portfolioNumber: String)`

- Return type: `[Account]`
- Description: Get details about multiple accounts. The possible errors that can be raised are: - KT-CT-4184: Exactly one of phoneNumber or portfolioNumber must be provided. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `phoneNumber` | `String` |  | A phone number to find accounts associated with. |
| `portfolioNumber` | `String` |  | A portfolio number to find accounts associated with. |

## `accountsSearch(searchTerms: AccountSearchInputType, maxResults: Int = 20)`

- Return type: `[AccountSearchItemType]`
- Description: Search for account that are already in Kraken and match the search terms. The possible errors that can be raised are: - KT-CT-4183: One of more search terms failed validations. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `searchTerms` | `AccountSearchInputType` |  | Search operators. |
| `maxResults` | `Int` | `20` | The maximum number of results to return. |

## `activeAffiliateReferralScheme(subdomain: String!, accountType: ReferralSchemeAccountTypeOptions)`

- Return type: `ReferralSchemeType`
- Description: Return the current active referral reward scheme of a given affiliate organisation, if any exists.

| Arg | Type | Default | Description |
|---|---|---|---|
| `subdomain` | `String!` |  | The affiliate link subdomain. |
| `accountType` | `ReferralSchemeAccountTypeOptions` |  | The account type for which to get the referral scheme. |

## `activeDomesticSignupRewardScheme`

- Return type: `ReferralSchemeType`
- Description: Return the current active signup referral reward scheme with the given code, if any exists.

## `activeProductSwitchOffers(accountNumber: String!, before: String, after: String, first: Int, last: Int)`

- Return type: `ActiveProductSwitchOfferConnectionTypeConnection`
- Description: Get the offers sent to the account for a product switch that can still be accepted, newest first. Each one can be accepted with initiateProductSwitch, using its offer identifier and switch date. An empty list means there are none. Offers that were not sent to the customer are not included. This is a best-effort list: initiateProductSwitch still validates the switch and may reject an offer returned here.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `activeSalesChannels(activeFrom: DateTime, activeTo: DateTime)`

- Return type: `[SalesChannelType]`
- Description: A list of active sales channels. The possible errors that can be raised are: - KT-CT-12702: Invalid datetime range. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `activeFrom` | `DateTime` |  | The datetime from which to filter active sales channels. |
| `activeTo` | `DateTime` |  | The datetime up to which to filter active sales channels. |

## `addressAutocomplete(query: NonEmptyString!)`

- Return type: `[PartialAddressMatch!]`
- Description: Autocomplete an entire address, based on user-supplied unstructured input. The possible errors that can be raised are: - KT-CT-4417: Address lookup is not enabled. - KT-CT-4418: Address lookup is temporarily unavailable. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `query` | `NonEmptyString!` |  | Raw user input. |

## `addressFields(addressFieldDescriptorId: String!)`

- Return type: `AddressFieldDescriptorType`
- Description: Get the address field descriptor for a given identifier.

| Arg | Type | Default | Description |
|---|---|---|---|
| `addressFieldDescriptorId` | `String!` |  | Address field descriptor identifier. Typically an ISO 3166-1 alpha-2 country code, but may also be a custom descriptor key. |

## `addressSearch(address: String!, postcode: String)`

- Return type: `[CadastreRichAddressType!]`
- Description: Search for addresses in the cadastre that match the search term. The possible errors that can be raised are: - KT-ES-4403: Address search service not enabled. - KT-ES-4404: Address search service unavailable. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `address` | `String!` |  | The partial address, which will be fuzzy-matched against the cadastre. |
| `postcode` | `String` |  | The postcode to filter the search results by. |

## `addressesMatch(addressA: RichAddressInput!, addressB: RichAddressInput!)`

- Return type: `Boolean!`
- Description: Check whether two postal addresses refer to the same address. Addresses are compared ignoring letter case and leading or trailing whitespace. Internal whitespace, country, and geographical ID must match exactly. The possible errors that can be raised are: - KT-CT-4412: The supplied address is not valid. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `addressA` | `RichAddressInput!` |  | The first address to compare. |
| `addressB` | `RichAddressInput!` |  | The second address to compare. |

## `affiliateLink(subdomain: String!)`

- Return type: `AffiliateLinkType!`
- Description: Link object for an affiliate organization. The possible errors that can be raised are: - KT-CT-7713: Invalid data. - KT-CT-7718: Affiliate link is expired. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `subdomain` | `String!` |  | The affiliate link subdomain. |

## `affiliateLinks(agentContactEmail: String!)`

- Return type: `[AffiliateLinkType!]!`
- Description: Links (urls) for the affiliate organizations.

| Arg | Type | Default | Description |
|---|---|---|---|
| `agentContactEmail` | `String!` |  | Email address of the affiliate agent. |

## `affiliateOrganisation(id: Int, number: String)`

- Return type: `AffiliateOrganisationType`
- Description: Return the details of a given affiliate organization, if any exists. A partner user viewer may only query the organisation they belong to. The possible errors that can be raised are: - KT-CT-7701: The affiliate organisation was not found. - KT-CT-7702: Either id or number must be provided. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `Int` |  | The affiliate organisation ID. |
| `number` | `String` |  | The affiliate organisation number. |

## `affiliateOrganisations(input: AffiliateOrganisationsInput, before: String, after: String, first: Int, last: Int)`

- Return type: `AffiliateOrganisationConnectionTypeConnection`
- Description: Partner organisations within the viewer's authorised scope. Affiliate organisations are included, including those that also have API access and legacy organisations with no domain type. API-only organisations are excluded. A partner user receives only the organisation they belong to.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AffiliateOrganisationsInput` |  | Filters for partner organisations. Omit to return every organisation in scope. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `affiliateProducts(organizationName: String!)`

- Return type: `[AffiliateProductType]`
- Description: Information on products for affiliate organizations. The possible errors that can be raised are: - KT-ES-7813: Affiliate product information not available. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `organizationName` | `String!` |  | Organization name. |

## `agentAuxiliaryStatus(supportUserName: String!)`

- Return type: `AgentAuxiliaryStatusType!`
- Description: Get the auxiliary status for a given agent. The possible errors that can be raised are: - KT-CT-7813: Support user not found with that username. - KT-CT-11823: No auxiliary status found for that agent. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `supportUserName` | `String!` |  | The support user name. |

## `agentCallCenterStatus(supportUserName: String!)`

- Return type: `AgentCallCenterStatusType!`
- Description: Get the call center status for a given agent. The possible errors that can be raised are: - KT-CT-7813: Support user not found with that username. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `supportUserName` | `String!` |  | The support user name. |

## `agreement(id: ID!)`

- Return type: `Agreement`
- Description: Get an agreement by id.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  | The agreement id. |

## `agreementRates(agreementId: ID!, activeAt: DateTime, before: String, after: String, first: Int, last: Int)`

- Return type: `ApplicableRateConnection`
- Description: Get applicable rates for an agreement.

| Arg | Type | Default | Description |
|---|---|---|---|
| `agreementId` | `ID!` |  | The ID of the agreement. |
| `activeAt` | `DateTime` |  | The datetime to check the applicable rates at. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `agreementRollover(number: String!)`

- Return type: `AgreementRolloverType`
- Description: Get an agreement rollover by its number. The possible errors that can be raised are: - KT-CT-13705: Agreement rollover not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | Number of the agreement rollover. |

## `agreementsForRollover(daysBeforeExpiration: Int!, windowSize: Int!)`

- Return type: `[CommonAgreementType]`
- Description: Get agreements eligible for the rollover process.

| Arg | Type | Default | Description |
|---|---|---|---|
| `daysBeforeExpiration` | `Int!` |  | Days before the agreement expiration. |
| `windowSize` | `Int!` |  | Window size in days. |

## `apiBrownouts(input: APIBrownoutInput, before: String, after: String, first: Int, last: Int)`

- Return type: `APIBrownoutConnection`
- Description: Get brownouts by status.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `APIBrownoutInput` |  | Statuses to filter for. Otherwise return active and upcoming brownouts. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `apiExceptions(input: APIExceptionQueryInput, before: String, after: String, first: Int, last: Int)`

- Return type: `APIExceptionConnectionTypeConnection`
- Description: Get a connection containing API Exceptions.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `APIExceptionQueryInput` |  | Fields to filter for. Otherwise don't filter at all. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `appSessions(postcode: String, subdomain: String, before: String, after: String, first: Int, last: Int)`

- Return type: `AppSessionConnectionTypeConnection!`
- Description: App sessions recorded at the specified postcode or for the specified affiliate link subdomain.

| Arg | Type | Default | Description |
|---|---|---|---|
| `postcode` | `String` |  | The postcode of the address at which the app session was recorded. |
| `subdomain` | `String` |  | The affiliate link subdomain to filter app sessions by. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `authorizedApplications`

- Return type: `[AuthorizedApplication]`
- Description: Get all the confidential-client applications the current user has authorized.

## `autocompleteAddressFieldOptions(addressFieldDescriptorId: String!, fieldName: String!, query: String = "")`

- Return type: `[AddressFieldOptionType!]!`
- Description: Autocomplete the options of a single SELECT or TEXT field in an address field descriptor. For TEXT fields, the options are suggestions and the chosen option's `label` is the value to submit. Resolves the descriptor identified by `addressFieldDescriptorId`, locates the field named `fieldName`, and returns its options filtered by `query` (a case-insensitive substring match against each option's label, capped at a fixed result limit). An empty or omitted `query` returns the first options unfiltered, still subject to the cap, which is handy for previewing the available options before the user has typed anything. The possible errors that can be raised are: - KT-CT-4413: The supplied address field descriptor identifier is not recognised. - KT-CT-4414: The requested address field does not support autocomplete. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `addressFieldDescriptorId` | `String!` |  | Address field descriptor identifier. Typically an ISO 3166-1 alpha-2 country code, but may also be a custom descriptor key. |
| `fieldName` | `String!` |  | Machine identifier of the field to autocomplete, e.g. 'administrative_area'. |
| `query` | `String` | `""` | The user-supplied type-ahead query. An empty string matches every option, subject to the cap. |

## `auxiliaryResults(chargeId: ID!, name: String, periodStart: DateTime, periodEnd: DateTime, offset: Int, before: String, after: String, first: Int, last: Int)`

- Return type: `AuxiliaryResultConnection`
- Description: Get the auxiliary results produced when costing a charge. Page with `offset` and `first`: start at `offset: 0` and increment `offset` by the page size each request, keeping a separate `offset` per charge when fetching several via field aliases. Stop a charge once it returns an empty page or `pageInfo.hasNextPage` is false. `totalCount` is the number remaining from the given `offset`, so read it at `offset: 0` for the full total. Prefer `offset` over cursor pagination: an exhausted charge returns a null `endCursor` that, fed back as `after`, restarts it from the beginning, so cursors can silently repeat results across charges. Do not combine `offset` with `after`.

| Arg | Type | Default | Description |
|---|---|---|---|
| `chargeId` | `ID!` |  | The ID of the charge to get auxiliary results for. |
| `name` | `String` |  | Only return auxiliary results with this name. |
| `periodStart` | `DateTime` |  | Only return auxiliary results whose period falls within this window. Must be given together with periodEnd. |
| `periodEnd` | `DateTime` |  | Only return auxiliary results whose period falls within this window. Must be given together with periodStart. |
| `offset` | `Int` |  |  |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `availableOfferings`

- Return type: `[OfferingType]`
- Description: Get a list of actively available offerings from the catalog.

## `availableProductSwitchDates(agreementId: Int!, maxRange: Int = 365)`

- Return type: `[Date]`
- Description: Get available dates for product switch. The possible errors that can be raised are: - KT-CT-1501: Agreement not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `agreementId` | `Int!` |  | Agreement ID. |
| `maxRange` | `Int` | `365` | The maximum number of days to look for available dates. |

## `availableProducts(marketName: String!, productCodes: [String], tagCodes: [String], brandCode: BrandChoices, activeAt: DateTime)`

- Return type: `[SupplyProductType]`
- Description: Get available products for the given market. The possible errors that can be raised are: - KT-CT-4930: Unsupported market. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `marketName` | `String!` |  | Products available for the target market. |
| `productCodes` | `[String]` |  | Only return the products with these codes. Recommended when requesting rates, as it avoids loading the rates of every product in the market. An empty list returns no products. |
| `tagCodes` | `[String]` |  | Only return products that have all of these tags. An empty list returns no products. |
| `brandCode` | `BrandChoices` |  | Only return products belonging to this brand. Defaults to the primary brand of this Kraken. |
| `activeAt` | `DateTime` |  | The datetime to check product and rate availability at. Defaults to now. |

## `backendScreen(screenId: ID!, params: [BackendScreenParamInputType], maxVersionSupported: Int = 1)`

- Return type: `BackendScreenType`
- Description: Get mobile screen details to render. The possible errors that can be raised are: - KT-CT-8001: No backend screen available. - KT-CT-8005: Backend screen does not support parameters. - KT-CT-8008: Incorrect or missing data necessary to build the screen. - KT-CT-8006: Error applying parameters to backend screen. - KT-CT-8009: Error translating screen content. - KT-CT-8010: Invalid step ID. - KT-CT-8011: Cannot rewind past a previous irreversible step. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `screenId` | `ID!` |  | The ID of the screen to return. |
| `params` | `[BackendScreenParamInputType]` |  | List of key-value pairs (strings) to pass as parameters to the screen. |
| `maxVersionSupported` | `Int` | `1` | The maximum version of backend screens supported by the client. |

## `backendScreenEventIds`

- Return type: `[String]`
- Description: Get all registered backend screen event IDs.

## `backendScreenIds`

- Return type: `[String]`
- Description: Get all registered backend screen IDs.

## `bankDetailsValidation(iban: NonEmptyString!)`

- Return type: `BankDetailsValidationResult`
- Description: Validate bank account details to check if they are valid for direct debit setup.

| Arg | Type | Default | Description |
|---|---|---|---|
| `iban` | `NonEmptyString!` |  | The IBAN of the bank account. |

## `billingTriggerConfigurations(target: TargetInput!, effectiveFrom: DateTime, effectiveTo: DateTime, includeChildren: Boolean = false, before: String, after: String, first: Int, last: Int)`

- Return type: `BillingTriggerConfigurationsConnection`
- Description: Query billing trigger configurations for a specific target. By default returns only active configurations. Specify effective_from/effective_to for time range filtering. Use include_children=true on parent target to get configurations for all child targets.

| Arg | Type | Default | Description |
|---|---|---|---|
| `target` | `TargetInput!` |  | The target to query configurations for. |
| `effectiveFrom` | `DateTime` |  | Start of the time range to query configurations for. |
| `effectiveTo` | `DateTime` |  | End of the time range to query configurations for. |
| `includeChildren` | `Boolean` | `false` | Include all child targets of the specified target. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `buildEnrollmentPayload(input: BuildEnrollmentPayloadInput!)`

- Return type: `BuildEnrollmentPayload`
- Description: Build the complete EnrollmentInput JSON for an opportunity. Core derives market and switch type from products and funnel fields. Supports single fuel and dual fuel. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-8922: The opportunity does not have an accepted offer. - KT-CT-8923: The opportunity does not have a linked offer group. - KT-CT-8937: One or more Supply Points cannot be validated. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `BuildEnrollmentPayloadInput!` |  | Input fields for building enrollment payload. |

## `business(id: ID, displayableNumber: String, details: [BusinessDetailInput])`

- Return type: `BusinessType`
- Description: Get details about a business. The possible errors that can be raised are: - KT-CT-11101: The viewer is not authorized to execute the query/mutation. Check the ownership/permissions of provided data. - KT-CT-11107: Unauthorized. - KT-CT-1605: Invalid input. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID` |  | The business ID. |
| `displayableNumber` | `String` |  | Kraken-generated, human-readable number for display purposes. |
| `details` | `[BusinessDetailInput]` |  | List of business detail key-value pairs to filter by. |

## `businessAccountReferralRewardScheme(code: String!)`

- Return type: `ReferralSchemeType`
- Description: Return a business referral reward scheme for the given account referral code.

| Arg | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | Friend referral code. |

## `businessContract(identifier: String, accountNumber: String, version: Int)`

- Return type: `Contract`
- Description: Get details about an account contract. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10005: Missing required parameter: either identifier or accountNumber must be provided. - KT-CT-10006: Account not found. - KT-CT-10076: Invalid contract identifier. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String` |  | The identifier of the contract. |
| `accountNumber` | `String` |  | The account number to find the business contract for. |
| `version` | `Int` |  | The version of the contract. |

## `businessCreditCheckData(input: BusinessCreditCheckDataInput!)`

- Return type: `BusinessCreditCheckDataType`
- Description: The business data a third party needs to run a credit check. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-10704: Entity is not a business. - KT-CT-10706: Entity not found. - KT-CT-10707: Entity details are incomplete. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `BusinessCreditCheckDataInput!` |  | Identifies the business to return credit check data for. |

## `call(id: ID!)`

- Return type: `CallInterface!`
- Description: Get a call using an integer or UUID identifier. The possible errors that can be raised are: - KT-CT-11802: Call not found. - KT-CT-11817: Invalid call ID. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  | Identifier for the call, as an integer or a UUID. |

## `callRecordingDetail(vendor: VoiceVendor!, vendorRecordingId: ID!)`

- Return type: `CallRecordingDetailType!`
- Description: Get recording detail for a call and call recording. The possible errors that can be raised are: - KT-CT-11822: Recording detail incomplete. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `vendor` | `VoiceVendor!` |  | The voice vendor managing the call. |
| `vendorRecordingId` | `ID!` |  | Unique ID of the call in the vendor's system. |

## `callTag(id: ID!)`

- Return type: `CallTagType!`
- Description: Get the call tag for a given ID. The possible errors that can be raised are: - KT-CT-11809: Call tag not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  | The call tag ID. |

## `callTags(name: String, isActive: Boolean, before: String, after: String, first: Int, last: Int)`

- Return type: `CallTagConnectionTypeConnection!`
- Description: Get call tags.

| Arg | Type | Default | Description |
|---|---|---|---|
| `name` | `String` |  | Filter by call tag name. |
| `isActive` | `Boolean` |  | Filter by active status. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `callTranscripts(callId: ID!, before: String, after: String, first: Int, last: Int)`

- Return type: `CallTranscriptConnectionTypeConnection!`
- Description: Get all non-deleted transcripts for the given call, newest first. In-progress and failed transcripts are included for diagnostic visibility but their `download` field will be null.

| Arg | Type | Default | Description |
|---|---|---|---|
| `callId` | `ID!` |  | Identifier for the call, as an integer or a UUID. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `callTranscriptsInWindow(transcribedAfter: DateTime!, transcribedBefore: DateTime, before: String, after: String, first: Int, last: Int)`

- Return type: `CallTranscriptConnectionTypeConnection!`
- Description: Get all completed transcripts whose transcribed_at falls within a time window.

| Arg | Type | Default | Description |
|---|---|---|---|
| `transcribedAfter` | `DateTime!` |  | Only transcripts where transcribed_at is at or after this datetime. |
| `transcribedBefore` | `DateTime` |  | Only transcripts where transcribed_at is at or before this datetime. Defaults to the current time when omitted. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `calls(phoneNumber: String!, callTagIds: [ID!], before: String, after: String, first: Int, last: Int)`

- Return type: `CallConnectionTypeConnection!`
- Description: Get calls involving a given phone number, most recent first, optionally filtered by call tags. For example, this can be used to check whether previous calls from a phone number were tagged in a particular way.

| Arg | Type | Default | Description |
|---|---|---|---|
| `phoneNumber` | `String!` |  | Phone number to find calls for. Matches calls where either the caller's or the recipient's phone number contains this value. |
| `callTagIds` | `[ID!]` |  | Only include calls that have all of the given call tags applied. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `campaign(slug: String!)`

- Return type: `CampaignSummaryType`
- Description: A campaign, looked up by its slug. The possible errors that can be raised are: - KT-CT-7427: No campaign found with given slug. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `slug` | `String!` |  | The slug of the campaign. |

## `campaigns(accountNumber: String!, status: CampaignAccountStatus, before: String, after: String, first: Int, last: Int)`

- Return type: `AccountCampaignConnectionTypeConnection`
- Description: The campaigns associated with this account.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `status` | `CampaignAccountStatus` |  | Filter campaigns by their current status. ACTIVE: the account's link to the campaign is currently active. EXPIRED: the account's link to the campaign has expired. SCHEDULED: the account's link to the campaign has not yet started. If omitted, all campaigns are returned. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `canRescindAgreement(agreementId: ID!)`

- Return type: `Boolean`
- Description: Check if a rescission already underway for an agreement can proceed. Returns false if the agreement has no rescission deadline, if that deadline has passed, if the agreement has been revoked, or if the agreement has no rescission in progress. The possible errors that can be raised are: - KT-CT-1501: Agreement not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `agreementId` | `ID!` |  | The ID of the agreement to check. |

## `chargePointVariants`

- Return type: `[ChargePointVariantType]`
- Deprecated: Yes (The 'chargePointVariants' field is deprecated. Please use 'flexSupportedDevices' instead. - Marked as deprecated on 2026-04-15. - Scheduled for removal on or after 2026-10-15.)
- Description: All charge points variants.

## `collectionProcessDetails(collectionProcessRecordNumber: String!)`

- Return type: `CollectionProcessDetailsType`
- Description: Collection process record details. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-11206: Unable to retrieve disconnection related data for collection process. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `collectionProcessRecordNumber` | `String!` |  | The collection process record number. |

## `complaint(complaintId: Int!)`

- Return type: `ComplaintType`
- Description: Get a complaint. The possible errors that can be raised are: - KT-CT-12301: Complaint not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `complaintId` | `Int!` |  |  |

## `completedDispatches(accountNumber: String!)`

- Return type: `[UpsideDispatchType]`
- Description: All completed device dispatches 12 hours behind, in reverse time order. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4341: Unable to fetch completed dispatches. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |

## `consentTypes`

- Return type: `[ConsentTypeType]`
- Description: A list of the consent types available.

## `contractCreationJourney(number: String!)`

- Return type: `ContractCreationJourneyType`
- Description: Get details about a contract creation journey. The possible errors that can be raised are: - KT-CT-10017: The contract journey could not be found. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | The number of the contract journey. |

## `contractNoteReasons(activityTypes: [ContractActivityTypeOptions])`

- Return type: `[ContractNoteReasonType]`
- Description: Get a list of contract note reasons, optionally filtered by activity types.

| Arg | Type | Default | Description |
|---|---|---|---|
| `activityTypes` | `[ContractActivityTypeOptions]` |  | Filter reasons applicable to any of the given contract activity types. |

## `contracts(filters: ContractFiltersInput!)`

- Return type: `[Contract]`
- Description: Get a list of contracts filtered by party or subject. The possible errors that can be raised are: - KT-CT-10029: Missing contract filters. - KT-CT-10030: Filter by subject is not implemented. - KT-CT-10031: Invalid party filter. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `filters` | `ContractFiltersInput!` |  | Filters to apply when querying contracts. At least one filter must be provided. |

## `contributionSchemes`

- Return type: `[ContributionSchemeType]`
- Description: Get contribution schemes.

## `cupsRegion(cups: String!)`

- Return type: `String`
- Description: Gets the region where a CUPS is physically located.

| Arg | Type | Default | Description |
|---|---|---|---|
| `cups` | `String!` |  | The CUPS to obtain information for. |

## `cupsValidationToContractAtrBased(cupsAndProductInput: CupsValidationToContractInput!)`

- Return type: `CupsValidationToContract`
- Description: Get confirmation if cups is valid to make a contract. The possible errors that can be raised are: - KT-ES-7812: Product ID does not exist. - KT-ES-7802: The request to Chipiron was not fulfilled correctly. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `cupsAndProductInput` | `CupsValidationToContractInput!` |  | Input arguments validate in chipiron. |

## `cupsValidationToContractAtrBasedV2(input: CupsValidationToContractInput!)`

- Return type: `CupsValidationToContract`
- Deprecated: Yes (The 'cupsValidationToContractAtrBasedV2' field is deprecated. Never used. Use 'cupsValidationToContractAtrBased' instead. - Marked as deprecated on 2024-05-27. - Scheduled for removal on or after 2024-07-01.)
- Description: Get confirmation if cups is valid to contract the products. The possible errors that can be raised are: - KT-ES-7812: Product ID does not exist. - KT-ES-7802: The request to Chipiron was not fulfilled correctly. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CupsValidationToContractInput!` |  | Electricity and gas cups and products to contract. |

## `customerAsset(customerAssetId: String!)`

- Return type: `CustomerAssetType`
- Description: Get customer asset by ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `customerAssetId` | `String!` |  | Customer asset ID. |

## `customerFeedbackForms(accountNumber: String!, feedbackSource: CustomerFeedbackSourceChoices, before: String, after: String, first: Int, last: Int)`

- Return type: `CustomerFeedbackFormConnectionTypeConnection`
- Description: Returns all active customer feedback forms for the account's brand.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `feedbackSource` | `CustomerFeedbackSourceChoices` |  | Feedback sources currently supported. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `dailyWholesalePrices(start: Date, end: Date)`

- Return type: `[DailyWholesalePrice]`
- Deprecated: Yes (The 'dailyWholesalePrices' field is deprecated. Migrated to OE Backend API. - Marked as deprecated on 2025-10-27. - Scheduled for removal on or after 2025-11-10.)
- Description: Get the daily wholesale prices per hour for the given dates.

| Arg | Type | Default | Description |
|---|---|---|---|
| `start` | `Date` |  | The start date from which to get the daily wholesale prices. |
| `end` | `Date` |  | The end date until which to get the daily wholesale prices. |

## `dashboardScreen(dashboardId: ID!, accountNumber: String!, maxVersionSupported: Int! = 1, ledgerNumber: String, propertyId: String, params: [BackendScreenParamInputType])`

- Return type: `Dashboard`
- Description: Get a dashboard screen to render in the form of a json list of sections containing cards or grouped cards each with an order attribute. The possible errors that can be raised are: - KT-CT-3820: Received both ledger ID and number. - KT-CT-8001: No backend screen available. - KT-CT-8005: Backend screen does not support parameters. - KT-CT-8008: Incorrect or missing data necessary to build the screen. - KT-CT-8006: Error applying parameters to backend screen. - KT-CT-8009: Error translating screen content. - KT-CT-8010: Invalid step ID. - KT-CT-8011: Cannot rewind past a previous irreversible step. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `dashboardId` | `ID!` |  | The ID of the dashboard type screen to return. |
| `accountNumber` | `String!` |  | The account number of the user. |
| `maxVersionSupported` | `Int!` | `1` | The maximum version of dahshboard type screens supported by the client. |
| `ledgerNumber` | `String` |  | The ledger number associated to the account. |
| `propertyId` | `String` |  | The property id associated to the account. |
| `params` | `[BackendScreenParamInputType]` |  | List of key-value pairs (strings) to pass as parameters to the screen. |

## `defaultPaymentInstruction(accountNumber: String!, instructionType: PaymentType)`

- Return type: `PaymentInstructionType`
- Deprecated: Yes (The 'defaultPaymentInstruction' field is deprecated. Please use 'usablePaymentInstructions' on the Ledger type to get all usable instructions, or 'paymentPreferenceAtTime' on the Ledger type to get a specific one. Both require explicitly requesting a ledger. - Marked as deprecated on 2026-01-28. - Scheduled for removal on or after 2027-01-28.)
- Description: Get the default payment instruction for the account's main ledger.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `instructionType` | `PaymentType` |  | Provide an option to get either a CARD or DIRECT_DEBIT instruction. |

## `defaultRawScore(formId: Int!)`

- Return type: `Int`
- Description: Get default raw score for a customer feedback form. The possible errors that can be raised are: - KT-CT-5513: Invalid data. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `formId` | `Int!` |  |  |

## `depositAgreements(accountNumber: String!)`

- Return type: `[DepositAgreementOutput]`
- Description: Get deposit agreements for a given account. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-5714: No deposit agreements found for the given account number. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |

## `devices(accountNumber: String!, propertyId: ID, deviceId: String, integrationDeviceId: String)`

- Return type: `[SmartFlexDeviceInterface!]`
- Description: A list of devices registered to an account.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number, e.g. A-12345678. |
| `propertyId` | `ID` |  | Only list devices registered to this property. |
| `deviceId` | `String` |  | Only list the device with this ID. |
| `integrationDeviceId` | `String` |  | Only list the device with this integration device ID. |

## `domesticAccountReferralRewardScheme(code: String!)`

- Return type: `ReferralSchemeType`
- Description: Return a domestic referral reward scheme for the given account referral code.

| Arg | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | Friend referral code. |

## `domesticJoiningRewardScheme(code: String!)`

- Return type: `ReferralSchemeType`
- Description: Return a joining reward scheme with the given code, if it's active. A joining reward can be a signup reward or a promotional reward.

| Arg | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | Reward code for the scheme. |

## `domesticSignupRewardScheme(code: String!)`

- Return type: `ReferralSchemeType`
- Description: Return a signup referral reward scheme with the given code, if it's active.

| Arg | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | Reward code for the scheme. |

## `electricVehicles(make: String, supportedProvider: ProviderChoices, isIntegrationLive: Boolean)`

- Return type: `[ElectricVehicleType]`
- Deprecated: Yes (The 'electricVehicles' field is deprecated. Please use 'flexSupportedDevices' instead. - Marked as deprecated on 2026-04-15. - Scheduled for removal on or after 2026-10-15.)
- Description: All electric vehicle types and their details. The possible errors that can be raised are: - KT-CT-4343: Unable to fetch electric vehicles list for make. - KT-CT-4344: Make is not supported by provider. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `make` | `String` |  | Only return vehicle types for the specified make. |
| `supportedProvider` | `ProviderChoices` |  | Only return vehicle types supported by the specified provider, e.g. Tesla. |
| `isIntegrationLive` | `Boolean` |  | Only return vehicles that are currently integrated. |

## `electricitySupplyPoint(id: ID!)`

- Return type: `ElectricitySupplyPoint`
- Description: Get information about a supply point by its ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  | The ID of the supply point to obtain information for. |

## `eligibilityToJoinLoyaltyPointsProgram(input: LoyaltyPointsProgramEligibilityInput!)`

- Return type: `LoyaltyPointsProgramEligibilityType`
- Description: Check if an account is eligible to join the loyalty points program. The possible errors that can be raised are: - KT-CT-9202: Loyalty Points adapter not configured. - KT-CT-9218: Unauthorized. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LoyaltyPointsProgramEligibilityInput!` |  | Input fields for checking eligibility to join the loyalty points program. |

## `eligibleDeviceTypes(accountNumber: String!, propertyId: Int)`

- Return type: `[KrakenFlexDeviceTypes]`
- Description: A list of device types that are eligible for registration.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number, e.g. A-12345678. |
| `propertyId` | `Int` |  | The property's id where the device will be registered to. Note: in future, eligible device types will be dependent on the property id and it will be a required input. |

## `embeddedNetwork(id: ID!)`

- Return type: `EmbeddedNetworkType`
- Description: Get details about an embedded network.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  |  |

## `estimatedSupplyPointReadings(supplyPointId: String!, marketName: String!, startAt: DateTime!, endAt: DateTime!, timezone: String!, readingType: ReadingTypes!, timeGranularity: TimeGranularities!, deviceId: ID, registerId: ID, estimationStrategy: EstimationStrategy = EXTRAPOLATE_FORWARD)`

- Return type: `[EstimatedSupplyPointReadingType]`
- Description: Return actual readings within the requested period blended with estimated readings produced by the selected algorithm. The default strategy (EXTRAPOLATE_FORWARD) appends estimated records after the last actual reading. FILL_GAPS interpolates interior gaps between actual readings. ESTIMATE_MISSING_READING estimates a single missing boundary reading with automatically detected direction. The possible errors that can be raised are: - KT-CT-13610: Supply point not found or not configured for estimation. - KT-CT-13611: No readings found for the requested period. - KT-CT-13612: PEAK reading type is not supported for estimation. - KT-CT-13613: Market not configured for supply point readings. - KT-CT-13614: Invalid timezone. - KT-CT-13615: No readings available for estimation. - KT-CT-13616: Meter readings are invalid. - KT-CT-13617: Unsupported time granularity for estimation. - KT-CT-13618: Register metadata not found for supply point. - KT-CT-13619: Multiple register metadata records found for supply point. - KT-CT-13626: End date cannot be in the future for this estimation strategy. - KT-CT-13627: Accumulation readings are not supported for this estimation strategy. - KT-CT-13605: No estimation algorithm configured for the requested parameters. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `supplyPointId` | `String!` |  | The market-level external identifier of the supply point (e.g. ICP number). |
| `marketName` | `String!` |  | The market this supply point belongs to. |
| `startAt` | `DateTime!` |  | The start of the requested period (inclusive, timezone-aware). |
| `endAt` | `DateTime!` |  | The end of the requested period (exclusive, timezone-aware). |
| `timezone` | `String!` |  | IANA timezone name used for aggregation boundaries (e.g. 'Pacific/Auckland'). |
| `readingType` | `ReadingTypes!` |  | The reading type to estimate. PEAK is not supported. |
| `timeGranularity` | `TimeGranularities!` |  | The time granularity for aggregating readings. |
| `deviceId` | `ID` |  | Optional meter device identifier to filter readings. |
| `registerId` | `ID` |  | Optional register identifier to filter readings. |
| `estimationStrategy` | `EstimationStrategy` | `EXTRAPOLATE_FORWARD` | The algorithm strategy to apply when readings are missing or incomplete. Defaults to EXTRAPOLATE_FORWARD. |

## `externalAccountEvents(accountNumber: String!, before: String, after: String, first: Int, last: Int)`

- Return type: `ExternalAccountEventConnectionTypeConnection`
- Description: Get a list of audit account events, of type external, for a given account.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number to filter by. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `flexPlannedDispatches(deviceId: String!)`

- Return type: `[SmartFlexDispatch]`
- Description: All planned device dispatches in time order. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4340: Unable to fetch planned dispatches. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String!` |  | The SmartFlex device ID to get the planned dispatches for. |

## `flexSupportedDevices(supportedDeviceType: FlexSupportedDeviceTypes)`

- Return type: `FlexSupportedDevices`
- Description: Devices capable of being registered with SmartFlex. The possible errors that can be raised are: - KT-CT-4342: One of `deviceType` or `supportedDeviceType` must be provided. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `supportedDeviceType` | `FlexSupportedDeviceTypes` |  | The device type to get the supported devices for, including charge points. Exactly one of `deviceType` or `supportedDeviceType` must be provided. |

## `fraudMeterPointChecks(meterPointId: String!)`

- Return type: `FraudMeterPointCheckType`
- Description: Check if a given meter point ID is in suspicious meter point IDs list.

| Arg | Type | Default | Description |
|---|---|---|---|
| `meterPointId` | `String!` |  | The meter point ID. |

## `fraudRiskLevel(identifierValue: String!, identifierType: String!)`

- Return type: `FinancialRiskLevelType`
- Description: Check if a given ID and type have a financial risk level.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifierValue` | `String!` |  | The ID to be checked. |
| `identifierType` | `String!` |  | The type of object the ID represents. |

## `gasSupplyPoint(id: ID!)`

- Return type: `GasSupplyPoint`
- Description: Get information about a supply point by its ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  | The ID of the supply point to obtain information for. |

## `getAnswerHistoryForQuestionnaire(questionnaireSlug: String!, targetId: ID!, before: String, after: String, first: Int, last: Int)`

- Return type: `AnswerHistoryEntryConnectionTypeConnection`
- Description: Get every recorded answer change for the questionnaire and target, oldest first. A cleared answer is returned with a null answer.

| Arg | Type | Default | Description |
|---|---|---|---|
| `questionnaireSlug` | `String!` |  | The questionnaire slug to return the answer history for. |
| `targetId` | `ID!` |  | The account number for account-targeted questionnaires, the property ID for property-targeted questionnaires, or the account property effective period ID for account-property-effective-period-targeted questionnaires. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `getFullAddressFromAutocomplete(id: NonEmptyString!)`

- Return type: `RichAddressType`
- Description: Full address data for the supplied address. The possible errors that can be raised are: - KT-CT-4417: Address lookup is not enabled. - KT-CT-4418: Address lookup is temporarily unavailable. - KT-CT-4419: The requested address could not be processed. - KT-CT-4416: The requested address was not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `NonEmptyString!` |  | ID returned by `addressAutocomplete`. |

## `getOnSiteJobsAppointmentByExternalReference(externalReference: String!, agent: OnSiteJobsAgent!)`

- Return type: `OnSiteJobsAppointmentType`
- Description: Get appointment by external reference and agent.

| Arg | Type | Default | Description |
|---|---|---|---|
| `externalReference` | `String!` |  | The external reference of the appointment to return. |
| `agent` | `OnSiteJobsAgent!` |  | The agent for the appointment. |

## `getOnSiteJobsAppointmentById(appointmentId: UUID)`

- Return type: `OnSiteJobsAppointmentType`
- Description: Get a specific appointment by Kraken ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentId` | `UUID` |  | The Kraken ID of the appointment to return. |

## `getOnSiteJobsAppointmentSlots(appointmentBookingSessionId: UUID!, appointmentDate: Date!)`

- Return type: `OnSiteJobsAppointmentSlotResultsType`
- Description: Get appointment slot results using appointment booking session ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentBookingSessionId` | `UUID!` |  | Appointment booking session ID to fetch slots for. ID can be obtained via `startOnSiteJobsAppointmentBookingSessionForRequest` mutation. |
| `appointmentDate` | `Date!` |  | Appointment date (inclusive) to fetch slots from. |

## `getOnSiteJobsCheckResults(supplyPointIdentifierToMarketNameMapping: [SupplyPointIdentifierToMarketNameMappingInput], supplyPointInternalIds: [Int], jobType: String, requestExternalReason: String)`

- Return type: `OnSiteJobsCheckResultsType`
- Description: Get check results for creating requests and appointments.

| Arg | Type | Default | Description |
|---|---|---|---|
| `supplyPointIdentifierToMarketNameMapping` | `[SupplyPointIdentifierToMarketNameMappingInput]` |  | Supply point identifier to market name mapping. If this is provided, `supplyPointInternalIds` cannot be provided. Either one of them must be provided. |
| `supplyPointInternalIds` | `[Int]` |  | List of internal IDs of supply points. If this is provided, `supplyPointIdentifierToMarketNameMapping` cannot be provided. Either one of them must be provided. |
| `jobType` | `String` |  | Job type for appointment checks. |
| `requestExternalReason` | `String` |  | External reason for the request. |

## `getOnSiteJobsDraftAppointmentById(draftAppointmentId: UUID!)`

- Return type: `OnSiteJobsDraftAppointmentType`
- Description: Get a specific draft appointment by Kraken ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `draftAppointmentId` | `UUID!` |  | The Kraken ID of the draft appointment to return. |

## `getOnSiteJobsJobTypes(supplyPointsToMarketNamesMapping: [SupplyPointIdentifierToMarketNameMappingInput], supplyPointInternalIds: [Int])`

- Return type: `[OnSiteJobsJobTypeType]`
- Description: Get available job types for an on-site jobs request. The possible errors that can be raised are: - KT-CT-13002: Supply point not found. - KT-CT-13003: Supply points must belong to the same account. - KT-CT-13004: No account found for the given supply points. - KT-CT-13006: No properties found for the given supply points. - KT-CT-13010: No booking adapter found for agent. - KT-CT-13027: Booking system error occurred. - KT-CT-13028: Agent not found. - KT-CT-13029: Could not confirm duplicate property. - KT-CT-13047: Multiple supply points found. - KT-CT-13048: Cannot provide both supply_point_identifier_to_market_name_mapping and supply_point_internal_ids. - KT-CT-13063: Failed to derive property for the given supply points. - KT-CT-13064: Provided supply point(s) not supported by the On-Site Jobs market manager. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `supplyPointsToMarketNamesMapping` | `[SupplyPointIdentifierToMarketNameMappingInput]` |  | A list of supply point identifiers relevant to the job. If this is provided, `supplyPointInternalIds` cannot be provided. |
| `supplyPointInternalIds` | `[Int]` |  | List of internal IDs of supply points relevant to the job. If this is provided, `supplyPointsToMarketNamesMapping` cannot be provided. |

## `getOnSiteJobsRequestByExternalReference(externalReference: String!, agent: OnSiteJobsAgent!)`

- Return type: `OnSiteJobsRequestType`
- Description: Get request by external reference and agent.

| Arg | Type | Default | Description |
|---|---|---|---|
| `externalReference` | `String!` |  | The external reference of the request to return. |
| `agent` | `OnSiteJobsAgent!` |  | The agent for the request. |

## `getOnSiteJobsRequestById(requestId: UUID)`

- Return type: `OnSiteJobsRequestType`
- Description: Get a specific request by ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `requestId` | `UUID` |  | The ID of the request to return. |

## `getOnSiteJobsRequestExternalReasons(propertyId: ID!, accountNumber: NonEmptyString!, supplyPointsToMarketNamesMapping: [SupplyPointIdentifierToMarketNameMappingInput], supplyPointInternalIds: [Int], before: String, after: String, first: Int, last: Int)`

- Return type: `OnSiteJobsRequestExternalReasonConnectionTypeConnection`
- Description: Get available external reasons for creating an On-Site Jobs request.

| Arg | Type | Default | Description |
|---|---|---|---|
| `propertyId` | `ID!` |  | The Kraken property ID. |
| `accountNumber` | `NonEmptyString!` |  | The Kraken account number. |
| `supplyPointsToMarketNamesMapping` | `[SupplyPointIdentifierToMarketNameMappingInput]` |  | A list of supply point identifiers relevant to the request. If this is provided, `supplyPointInternalIds` cannot be provided. |
| `supplyPointInternalIds` | `[Int]` |  | List of internal IDs of supply points relevant to the request. If this is provided, `supplyPointsToMarketNamesMapping` cannot be provided. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `getOnSiteJobsRequests(supplyPointsToMarketNamesMapping: [SupplyPointIdentifierToMarketNameMappingInput], supplyPointInternalIds: [Int], statuses: [OnSiteJobsRequestStatus], accountNumbers: [NonEmptyString!], before: String, after: String, first: Int, last: Int)`

- Return type: `OnSiteJobsRequestConnectionTypeConnection`
- Description: Filter On-Site Jobs Requests.

| Arg | Type | Default | Description |
|---|---|---|---|
| `supplyPointsToMarketNamesMapping` | `[SupplyPointIdentifierToMarketNameMappingInput]` |  | A list of supply point identifiers to filter requests by. If this is provided, `supplyPointInternalIds` cannot be provided. |
| `supplyPointInternalIds` | `[Int]` |  | List of internal IDs of supply points to filter requests by. If this is provided, `supplyPointsToMarketNamesMapping` cannot be provided. |
| `statuses` | `[OnSiteJobsRequestStatus]` |  | A list of statuses to filter requests by. |
| `accountNumbers` | `[NonEmptyString!]` |  | A list of account numbers to filter requests by. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `getOnSiteJobsVendorComplaintById(vendorComplaintId: UUID)`

- Return type: `OnSiteJobsVendorComplaintType`
- Description: Get a specific vendor complaint by ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `vendorComplaintId` | `UUID` |  | The ID of the vendor complaint to return. |

## `getQuestionsWithAnswersForQuestionnaire(questionnaireSlug: String!, targetId: ID!, before: String, after: String, first: Int, last: Int)`

- Return type: `QuestionAndAnswerConnectionTypeConnection`
- Description: Get a list of questions with answers for the questionnaire and target.

| Arg | Type | Default | Description |
|---|---|---|---|
| `questionnaireSlug` | `String!` |  | The questionnaire slug to return questions and answers for. |
| `targetId` | `ID!` |  | The account number for account-targeted questionnaires, the property ID for property-targeted questionnaires, or the account property effective period ID for account-property-effective-period-targeted questionnaires. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `getQuestionsWithInitialAnswerValuesForQuestionnaire(questionnaireSlug: String!, targetId: ID!, before: String, after: String, first: Int, last: Int)`

- Return type: `QuestionAndInitialAnswerValueConnectionTypeConnection`
- Description: Get the list of questions to ask when answering the questionnaire for the target, with any previously provided answer as the initial answer value.

| Arg | Type | Default | Description |
|---|---|---|---|
| `questionnaireSlug` | `String!` |  | The questionnaire slug to return questions and initial answer values for. |
| `targetId` | `ID!` |  | The account number for account-targeted questionnaires, the property ID for property-targeted questionnaires, or the account property effective period ID for account-property-effective-period-targeted questionnaires. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `goodsProducts(marketName: String!, productType: [String], code: [String], before: String, after: String, first: Int, last: Int)`

- Return type: `GoodsProductConnectionTypeConnection`
- Description: List Goods products given a market.

| Arg | Type | Default | Description |
|---|---|---|---|
| `marketName` | `String!` |  | Market name of the products to list. |
| `productType` | `[String]` |  | Types of the products to filter by. |
| `code` | `[String]` |  | Code of the products to filter by. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `goodsPurchases(accountNumber: String!)`

- Return type: `[GoodsPurchase]`
- Description: List purchases for an account.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |

## `goodsQuotes(accountNumber: String, quoteCode: String)`

- Return type: `[GoodsQuote]`
- Description: List quotes given an account number or retrieve a Goods quote given a quote code. The possible errors that can be raised are: - KT-CT-8204: Invalid arguments. - KT-CT-8223: Unauthorized. - KT-CT-8201: Received an invalid quoteId. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number. |
| `quoteCode` | `String` |  | The quote code. |

## `houseMoveJoinSupplierProcess(leaveSupplierProcessNumber: String!)`

- Return type: `HouseMoveJoinSupplierProcess`
- Description: Get the join supplier process linked by a house move to a leave supplier process. The possible errors that can be raised are: - KT-CT-10302: Invalid data. - KT-CT-10369: House move missing join supplier process. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `leaveSupplierProcessNumber` | `String!` |  | The leave supplier process number, e.g. LS-12345678. |

## `houseMoveLeaveSupplierProcess(joinSupplierProcessNumber: String!)`

- Return type: `HouseMoveLeaveSupplierProcess`
- Description: Get the leave supplier process linked by a house move to a join supplier process. The possible errors that can be raised are: - KT-CT-10332: Join supplier process not found. - KT-CT-10368: House move missing leave supplier process. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `joinSupplierProcessNumber` | `String!` |  | The join supplier process number, e.g. JS-12345678. |

## `inboundCallAverageWaitTime`

- Return type: `InboundCallAverageWaitTimeType`
- Description: Get the average wait time for an inbound call.

## `inboundCallAverageWaitTimeForAttributes(attributes: [String]!)`

- Return type: `InboundCallAverageWaitTimeForAttributesType`
- Description: Get the average wait time for inbound calls with the given routing attributes. Note that calls with more attributes than those given will be included.

| Arg | Type | Default | Description |
|---|---|---|---|
| `attributes` | `[String]!` |  | Routing attribute references to filter calls by. Calls must have all of the given attributes to be included. |

## `inkCommsTemplate(templateIdentifier: String!)`

- Return type: `String!`
- Description: Fetch the content of a given comms template name. The possible errors that can be raised are: - KT-CT-7648: The comms template was not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `templateIdentifier` | `String!` |  | The identifier of the comms template. |

## `inkConversation(accountNumber: String, conversationRelayId: String)`

- Return type: `InkConversation!`
- Description: Get the Ink conversation for a given account. The possible errors that can be raised are: - KT-CT-7612: The Ink conversation was not found. - KT-CT-4177: Unauthorized. - KT-CT-7610: No Ink conversation for account. - KT-CT-7617: Must supply account number or relay id to get a conversation. - KT-CT-7638: Invalid conversation ID. - KT-CT-7658: Unauthorized to access this conversation. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number. |
| `conversationRelayId` | `String` |  | The conversation's relay id. |

## `inkConversationAttributes(conversationRelayId: String!)`

- Return type: `InkConversationAttributes!`
- Description: Get attributes of a conversation at time of query. The possible errors that can be raised are: - KT-CT-7612: The Ink conversation was not found. - KT-CT-7638: Invalid conversation ID. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `conversationRelayId` | `String!` |  | The conversation's relay id. |

## `inkLiveChatConversations(status: String, accountNumber: String, before: String, after: String, first: Int, last: Int)`

- Return type: `InkConversationsConnection!`
- Description: Returns a list of paginated conversations associated with the user.

| Arg | Type | Default | Description |
|---|---|---|---|
| `status` | `String` |  | Filter by conversation's status. |
| `accountNumber` | `String` |  | Filter by the account number associated with the live chat. When given, returns all live chats on that account, provided the viewer can administer it. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `inkMessage(messageRelayId: String, trackingCode: String)`

- Return type: `InkMessage!`
- Description: Get the content for a given message. The possible errors that can be raised are: - KT-CT-7611: The message was not found. - KT-CT-7638: Invalid conversation ID. - KT-CT-7686: Provide either a message relay id or a tracking code, not both or none. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `messageRelayId` | `String` |  | The message's relay id. |
| `trackingCode` | `String` |  | The message's tracking code. |

## `inkMessageAttributes(vendor: String!, vendorId: String!)`

- Return type: `InkMessageAttributes!`
- Description: Get attributes of a message at time of query. The possible errors that can be raised are: - KT-CT-7611: The message was not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `vendor` | `String!` |  | The message's vendor. |
| `vendorId` | `String!` |  | The message's vendor id. |

## `inkMessageTextContent(messageId: ID!)`

- Return type: `String!`
- Description: Fetch the text content of a given message. The possible errors that can be raised are: - KT-CT-7611: The message was not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `messageId` | `ID!` |  | The message's id or relay id. |

## `internalCompanies(before: String, after: String, first: Int, last: Int)`

- Return type: `InternalCompanyConnectionTypeConnection`
- Description: Get all internal companies.

| Arg | Type | Default | Description |
|---|---|---|---|
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `internalCompany(criteria: SearchCriteriaInput!)`

- Return type: `InternalCompanyType`
- Description: Get an internal company by a set of criteria. Criteria will be added as needed, check documentation for the criteria object to see what is currently supported. The possible errors that can be raised are: - KT-CT-14401: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `criteria` | `SearchCriteriaInput!` |  | Criteria to identify the internal company. |

## `isCustomerEligibleToGiveFeedbackFollowingCall(accountNumber: String!, accountUserNumber: String!, callId: Int!)`

- Return type: `Boolean`
- Description: Check if customer is eligible to give feedback following a phone call. The possible errors that can be raised are: - KT-CT-5519: Voice call not found. - KT-CT-5521: Eligibility configuration not found. - KT-CT-5522: Invalid eligibility configuration. - KT-CT-5523: Invalid account or account user. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Number of the account. |
| `accountUserNumber` | `String!` |  | Number of the account user. |
| `callId` | `Int!` |  | ID of the voice call. |

## `isCustomerEligibleToGiveFeedbackFollowingEmail(accountNumber: String!, accountUserNumber: String!, inkConversationId: Int!, conversationClosedAt: DateTime!)`

- Return type: `Boolean`
- Description: Check if customer is eligible to give feedback following an email conversation. The possible errors that can be raised are: - KT-CT-5520: Ink conversation not found. - KT-CT-5521: Eligibility configuration not found. - KT-CT-5522: Invalid eligibility configuration. - KT-CT-5523: Invalid account or account user. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Number of the account. |
| `accountUserNumber` | `String!` |  | Number of the account user. |
| `inkConversationId` | `Int!` |  | ID of the Ink conversation. |
| `conversationClosedAt` | `DateTime!` |  | Datetime when the conversation was closed. |

## `isCustomerEligibleToGiveFeedbackFromConsumerSite(accountNumber: String!)`

- Return type: `Boolean`
- Description: Check if customer is eligible to give feedback from the consumer site. True means eligible for feedback, false means not eligible. The possible errors that can be raised are: - KT-CT-5517: Account not found. - KT-CT-5521: Eligibility configuration not found. - KT-CT-5522: Invalid eligibility configuration. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Number of the account. |

## `isPasswordResetTokenValid(userId: String!, token: String!)`

- Return type: `Boolean`
- Description: Check validity of a password reset token.

| Arg | Type | Default | Description |
|---|---|---|---|
| `userId` | `String!` |  | Base64 encoded user id. |
| `token` | `String!` |  | Password reset token to check. |

## `joinSupplierProcess(number: String!)`

- Return type: `JoinSupplierProcessType`
- Description: The possible errors that can be raised are: - KT-CT-10332: Join supplier process not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | The join supplier process number, e.g. JS-12345678. |

## `knowledgeDatabaseArticle(articleId: Int!)`

- Return type: `KnowledgeDatabaseArticle`
- Description: Retrieve a single article from the Knowledge Database by ID. The possible errors that can be raised are: - KT-CT-15201: Article not found. - KT-CT-15202: Unable to retrieve the article. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `articleId` | `Int!` |  | The ID of the article to retrieve. |

## `krakenVersion`

- Return type: `KrakenVersionType`
- Description: The current version of kraken.

## `leadBlocklistValidations(blockListEntries: LeadBlockListValidationInput)`

- Return type: `LeadBlockListValidationOutput`
- Description: Run a blocklist validation out of some dynamic client entry types.

| Arg | Type | Default | Description |
|---|---|---|---|
| `blockListEntries` | `LeadBlockListValidationInput` |  | List of client-configured black list entry types. |

## `leadByContactInfo(input: LeadByContactInfoSearchInput!)`

- Return type: `Lead`
- Description: Get a lead by contact info. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LeadByContactInfoSearchInput!` |  | Input fields for retrieving the lead by contact info. |

## `leadByNumber(number: String)`

- Return type: `LeadOutput`
- Description: Get lead details by number. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String` |  | Lead number. |

## `leads(input: LeadsQueryInput, offset: Int, before: String, after: String, first: Int, last: Int)`

- Return type: `LeadsConnection`
- Description: Fetch all leads for this Kraken, with optional filtering.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LeadsQueryInput` |  | Input fields for retrieving leads. |
| `offset` | `Int` |  |  |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `leaveSupplierProcess(number: String)`

- Return type: `LeaveSupplierProcessType`
- Description: Details associated with a LeaveSupplier process. The possible errors that can be raised are: - KT-CT-10302: Invalid data. - KT-CT-10333: Missing either number of leave supplier process id. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String` |  | The leave supplier process number, e.g. LS-12345678. |

## `legalEntities(before: String, after: String, first: Int, last: Int)`

- Return type: `LegalEntityConnectionTypeConnection`
- Description: Retrieve a list of legal entities.

| Arg | Type | Default | Description |
|---|---|---|---|
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `legalEntitiesByName(name: String!)`

- Return type: `[LegalEntityType!]`
- Description: Search legal entities by name, to choose which one to link to a lead with `saveLeadLegalEntity`. Returns every legal entity whose name contains the text, ordered by name, so legal entities sharing a name can be told apart.

| Arg | Type | Default | Description |
|---|---|---|---|
| `name` | `String!` |  | Text the legal entities' names must contain, ignoring case. |

## `legalEntity(input: LegalEntityLookupInput!)`

- Return type: `LegalEntityType`
- Description: Retrieve a legal entity. The possible errors that can be raised are: - KT-CT-15601: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LegalEntityLookupInput!` |  | Provide a lookup input to retrieve a legal entity. |

## `lifecycleProcesses(onlyActive: Boolean, sortOrder: LifecycleProcessesSortOrder, accountNumber: String!)`

- Return type: `LifecycleProcessesType`
- Description: Get all lifecycle processes associated with an account. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `onlyActive` | `Boolean` |  | A flag to filter out only active/current processes. |
| `sortOrder` | `LifecycleProcessesSortOrder` |  | The chronological order in which the lifecycle processes are sorted. |
| `accountNumber` | `String!` |  | The account number, e.g. A-12345678. |

## `livePaymentAdequacyCalculation(ledgerNumber: String!)`

- Return type: `LivePaymentAdequacyCalculation`
- Description: Get payment adequacy data with an up to date calculation. The possible errors that can be raised are: - KT-CT-3822: Unauthorized. - KT-CT-3963: Could not calculate live PA data. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `ledgerNumber` | `String!` |  | Kraken ledger number. |

## `loyaltyCards(accountUserId: String!)`

- Return type: `[LoyaltyCardType]`
- Description: Get all loyalty cards for the given account user. The possible errors that can be raised are: - KT-CT-5412: No account user exists with the given id. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountUserId` | `String!` |  | Account user id. |

## `loyaltyPointLedgerEntry(input: LoyaltyPointLedgerEntryInput!)`

- Return type: `LoyaltyPointLedgerEntryType`
- Description: Resolve a loyalty point ledger entry. The possible errors that can be raised are: - KT-CT-9215: Loyalty points balance query disabled. - KT-CT-9223: Loyalty points ledger entry not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LoyaltyPointLedgerEntryInput!` |  | Input fields for resolving a loyalty point ledger entry. |

## `loyaltyPointLedgers(input: LoyaltyPointLedgersInput)`

- Return type: `[LoyaltyPointLedgerEntryType]`
- Description: Get the Loyalty Point ledger entries for the passed user. Returns null if the user has no ledger. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LoyaltyPointLedgersInput` |  | The input object for retrieving a loyalty point ledger entry. |

## `loyaltyPointsBalance(input: LoyaltyPointsBalanceInput)`

- Return type: `AccountLoyaltyPointsType`
- Description: Get the loyalty points balance for an account. The possible errors that can be raised are: - KT-CT-9218: Unauthorized. - KT-CT-9217: Unauthorized. - KT-CT-9215: Loyalty points balance query disabled. - KT-CT-9216: Unauthorized. - KT-CT-9222: Loyalty points balance query requires either accountNumber field (deprecated) or input object (preferred) with account number and optional account user id. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LoyaltyPointsBalanceInput` |  | Input fields for getting the loyalty points balance. |

## `loyaltyPointsMembershipFields(input: LoyaltyPointsMembershipFieldsInput!)`

- Return type: `[LoyaltyPointsMembershipFieldType]!`
- Description: Get the fields a loyalty scheme's third-party partner needs when enrolling a customer. Empty if the scheme has no partner. The possible errors that can be raised are: - KT-CT-9202: Loyalty Points adapter not configured. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LoyaltyPointsMembershipFieldsInput!` |  | Input fields for getting a scheme's membership fields. |

## `message(messageId: ID!)`

- Return type: `Message!`
- Description: Get the details of a transactional message with a given external ID. The possible errors that can be raised are: - KT-CT-9911: Message not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `messageId` | `ID!` |  | The ID of the transactional message. |

## `metadata(linkedObjectType: LinkedObjectType, identifier: String!)`

- Return type: `[Metadata]`
- Description: Metadata for a linked object. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-4177: Unauthorized. - KT-CT-4124: Unauthorized. - KT-CT-6622: Unauthorized. - KT-CT-6637: Unauthorized. - KT-CT-8411: Invalid data. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `linkedObjectType` | `LinkedObjectType` |  |  |
| `identifier` | `String!` |  |  |

## `metadataForKey(linkedObjectType: LinkedObjectType, identifier: String!, key: String!)`

- Return type: `Metadata`
- Description: Metadata for a linked object with key. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-4177: Unauthorized. - KT-CT-4124: Unauthorized. - KT-CT-6622: Unauthorized. - KT-CT-6637: Unauthorized. - KT-CT-8411: Invalid data. - KT-CT-4155: Invalid data. - KT-CT-4179: No metadata found with given key. - KT-CT-8416: No metadata found with given key. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `linkedObjectType` | `LinkedObjectType` |  |  |
| `identifier` | `String!` |  |  |
| `key` | `String!` |  |  |

## `node(id: ID!)`

- Return type: `Node`
- Description: Represents an individual object/resource in the API.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  | The ID of the object |

## `ocppConnection(accountNumber: String!)`

- Return type: `OCPPConnectionType`
- Deprecated: Yes (The 'ocppAuthentication' field is deprecated. OCPP device onboarding through this mutation is no longer supported. Use `startSmartFlexOnboarding` for device onboarding. - Marked as deprecated on 2026-11-23. - Scheduled for removal on or after 2027-01-23. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/01a20f4b-1e58-7821-9ad4-22df3d8f1186/)
- Description: To confirm whether a device is connected to OCPP. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4311: Unable to confirm OCPP connection. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |

## `ocppDetails(accountNumber: String!)`

- Return type: `OCPPDetailsType`
- Deprecated: Yes (The 'ocppAuthentication' field is deprecated. OCPP device onboarding through this mutation is no longer supported. Use `startSmartFlexOnboarding` for device onboarding. - Marked as deprecated on 2026-11-23. - Scheduled for removal on or after 2027-01-23. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/01a20f4b-1e58-7821-9ad4-22df3d8f1186/)
- Description: The user specific generated OCPP details. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |

## `ocuCollectivePurchaseCanContract(customerId: String!)`

- Return type: `Boolean`
- Description: Resolves whether an OCU collective purchase customer can contract or not. The possible errors that can be raised are: - KT-ES-7810: Customer has reached its max amount of agreements for the OCU collective purchase product. - KT-ES-7811: Customer isn't allowed to contract OCU collective purchase product. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `customerId` | `String!` |  | OCU customer id to check. |

## `offerForQuoting(identifier: ID)`

- Return type: `OfferType`

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `ID` |  | The identifier of the offer to query. |

## `offerGroupForQuoting(identifier: ID)`

- Return type: `OfferGroupType`

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `ID` |  | The identifier of the offer group to query. |

## `offering(identifier: String)`

- Return type: `OfferingType`
- Description: Get details about a product offering. The possible errors that can be raised are: - KT-CT-12001: Product catalogue offering with given identifier not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String` |  | The identifier of the offering to query. |

## `onboardingReferralCurrentlyAllowed(referralCode: String!)`

- Return type: `OnboardingReferralAllowedType`
- Description: Gives a prediction on whether a referral will be valid. The possible errors that can be raised are: - KT-ES-6701: Referral currently not allowed. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `referralCode` | `String!` |  | Referral code to be checked. |

## `opportunities(input: OpportunitiesQueryInput, offset: Int, before: String, after: String, first: Int, last: Int)`

- Return type: `OpportunitiesConnection`
- Description: Fetch opportunities accessible to the current viewer, with optional filtering.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OpportunitiesQueryInput` |  | Input fields for retrieving opportunities. |
| `offset` | `Int` |  |  |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `opportunity(input: OpportunityLookupInput!)`

- Return type: `Opportunity`
- Description: Get one opportunity by opportunity number, join supplier process number, or account number. When an account has multiple opportunities, this returns the most recent. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-8942: Exactly one opportunity identifier must be provided. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OpportunityLookupInput!` |  | Provide exactly one identifier for the opportunity. |

## `opportunityByNumber`

- Return type: `OpportunityOutput`
- Description: Get opportunity details by number. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

## `opportunityEvents(input: OpportunityEventsQueryInput!, before: String, after: String, first: Int, last: Int)`

- Return type: `TimelineEventConnection`
- Description: Fetch opportunity events, with optional filtering.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OpportunityEventsQueryInput!` |  | Input fields for retrieving opportunity events. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `opportunityProductSummary(number: String)`

- Return type: `[OpportunityProductSummary!]!`
- Description: Return summaries of all products in opportunity's accepted offer. Supports multi-product offerings like dual fuel. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-8923: The opportunity does not have a linked offer group. - KT-CT-8922: The opportunity does not have an accepted offer. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String` |  | Opportunity number. |

## `opportunitySalesOptions`

- Return type: `OpportunitySalesOptionsType`
- Description: Get all available sales and assignment options for an opportunity.

## `opportunityValueByKey(opportunityId: ID, key: String)`

- Return type: `String`
- Description: Get the value of a given key that is stored in an opportunity's related JSONFields. The possible errors that can be raised are: - KT-CT-8903: Unable to update opportunity. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `opportunityId` | `ID` |  | The identifier of the opportunity to query. |
| `key` | `String` |  | The key the a funnel-specific value you wish to obtain. |

## `p0Details(cups: String!, nif: String)`

- Return type: `P0Details`
- Description: Retrieve P0 supply point information including acceptance, rejection, or error details. The possible errors that can be raised are: - KT-ES-4501: Unexpected error retrieving P0 details. - KT-ES-4502: P0 requests are currently not supported for the provided DNO. - KT-ES-4503: The DNO sent a malformed P0 response that could not be processed. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `cups` | `String!` |  | Universal Supply Point code. |
| `nif` | `String` |  | Spanish tax identification number (optional). |

## `p0Validation(cups: String!, nif: String!)`

- Return type: `NifCupsCorrelationValidation`
- Description: Call to P0 endpoint crosschecking that a customer with a given NIF is the current owner of the given cups.

| Arg | Type | Default | Description |
|---|---|---|---|
| `cups` | `String!` |  | Universal Supply Point code. |
| `nif` | `String!` |  | Spanish tax identification number. |

## `partnerCommissions(number: ID!, activeAt: DateTime, before: String, after: String, first: Int, last: Int)`

- Return type: `PartnerOrganisationCommissionConnectionTypeConnection`
- Description: Partner commissions for an affiliate organisation, including the valid-from and valid-to dates of each commission.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `ID!` |  | The affiliate organisation number, in the format O-XXXXXXXX. |
| `activeAt` | `DateTime` |  | Return only commissions effective at this time. When omitted, every commission for the organisation is returned. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `partnerTeam(input: PartnerTeamInput!)`

- Return type: `PartnerTeamType`
- Description: Return the details of a given partner team. The possible errors that can be raised are: - KT-CT-7731: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PartnerTeamInput!` |  | Input object to identify the partner team. |

## `partnerUser(number: String, email: String)`

- Return type: `PartnerUserType`
- Description: Return the details of a given partner user, if any exists. The possible errors that can be raised are: - KT-CT-7724: Either number or email must be provided. - KT-CT-7725: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String` |  | The partner user number. |
| `email` | `String` |  | The partner user email address. |

## `partnerUserRoles`

- Return type: `[PartnerUserRoleType!]!`
- Description: Return the available roles that can be assigned to a partner user.

## `partnerViewer`

- Return type: `PartnerViewerType`
- Description: The currently authenticated partner user. This field requires the `Authorization` header to be set.

## `passwordValidatorHelpTexts(asHtml: Boolean = false)`

- Return type: `[String]`
- Description: The help text of all configured password validators as plain-text or html. Defaults to plain-text.

| Arg | Type | Default | Description |
|---|---|---|---|
| `asHtml` | `Boolean` | `false` | Return the results as html instead of plain-text. Defaults to False. |

## `paymentFingerprintChecks(fingerprint: String!)`

- Return type: `PaymentFingerPrintCheckType`
- Description: Check if a given payment fingerprint already exists and/or is risk-listed.

| Arg | Type | Default | Description |
|---|---|---|---|
| `fingerprint` | `String!` |  | Fingerprint. |

## `paymentRequests(ledgerNumber: String!)`

- Return type: `PaymentRequestsType`
- Description: Get all payment requests for the given ledger.

| Arg | Type | Default | Description |
|---|---|---|---|
| `ledgerNumber` | `String!` |  | Kraken ledger number. |

## `personCreditCheckData(input: PersonCreditCheckDataInput!)`

- Return type: `PersonCreditCheckDataType`
- Description: The person data a third party needs to run a credit check. Only domestic leads are supported. A lead's address is the address of its newest opportunity. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-10706: Entity not found. - KT-CT-10707: Entity details are incomplete. - KT-CT-10708: Person credit check data is only available for domestic leads. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PersonCreditCheckDataInput!` |  | Identifies the person to return credit check data for. |

## `plannedDispatches(accountNumber: String!)`

- Return type: `[UpsideDispatchType]`
- Deprecated: Yes (The 'plannedDispatches' field is deprecated. Please use 'flexPlannedDispatches' instead. - Marked as deprecated on 2025-05-27. - Scheduled for removal on or after 2026-01-16. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/604/)
- Description: All planned device dispatches 24 hours ahead, (usually) in time order. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4340: Unable to fetch planned dispatches. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |

## `portfolio(portfolioNumber: String!)`

- Return type: `PortfolioType`
- Description: Get details about a portfolio, using its portfolio number. The possible errors that can be raised are: - KT-CT-9403: Received an invalid portfolioId. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `portfolioNumber` | `String!` |  | Portfolio number to be retrieved. |

## `portfolioByReference(portfolioReference: PortfolioReferenceInput!)`

- Return type: `PortfolioType`
- Description: Get details about a portfolio, using its reference. The possible errors that can be raised are: - KT-CT-9409: Invalid portfolio reference. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `portfolioReference` | `PortfolioReferenceInput!` |  | Portfolio reference namespace-value pair to filter by. |

## `possibleErrors(input: PossibleErrorsInputType!)`

- Return type: `PossibleErrorsOutputType`
- Description: Possible errors of the requested query/mutation. The possible errors that can be raised are: - KT-CT-1606: Query/Mutation not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PossibleErrorsInputType!` |  | Query or Mutation for which to get the possible errors list. |

## `priceAdjustmentBundles(accountNumber: String!)`

- Return type: `[PriceAdjustmentBundle]`
- Description: Get all price adjustment bundles currently assigned to an account. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |

## `printBatch(batchId: ID)`

- Return type: `PrintBatchType!`
- Description: Get print batch details, including messages in the batch. The possible errors that can be raised are: - KT-CT-9013: Invalid data. - KT-CT-9012: Invalid data. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `batchId` | `ID` |  | The print batch ID. |

## `productSwitchProcess(uuid: UUID!)`

- Return type: `ProductSwitchProcessType`
- Description: Get a Product Switch Process by its uuid. The possible errors that can be raised are: - KT-CT-1517: Product switch process not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `uuid` | `UUID!` |  | Product Switch Process identifier. |

## `productsWithEstimates(electricityCups: String, electricityAnnualConsumption: Int, gasCups: String, gasAnnualConsumption: Int, brand: String = "OCTOPUS_ENERGY_SPAIN", date: Date, organizationName: String, isHidden: Boolean)`

- Return type: `ProductWithEstimates`
- Description: Get all products providing an estimate, either CUPS or annualConsumption. The possible errors that can be raised are: - KT-ES-7802: The request to Chipiron was not fulfilled correctly. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `electricityCups` | `String` |  | Supply point electricity CUPS. |
| `electricityAnnualConsumption` | `Int` |  | Estimated electricity annual consumption. |
| `gasCups` | `String` |  | Supply point gas CUPS. |
| `gasAnnualConsumption` | `Int` |  | Estimated gas annual consumption. |
| `brand` | `String` | `"OCTOPUS_ENERGY_SPAIN"` | The market brand code. |
| `date` | `Date` |  | The date when product must be available. |
| `organizationName` | `String` |  | The organization from which filter the products. |
| `isHidden` | `Boolean` |  | Get products based on its hidden attribute. |

## `productsWithoutEstimates(brand: String = "OCTOPUS_ENERGY_SPAIN", date: Date, organizationName: String, isHidden: Boolean)`

- Return type: `[ProductWithoutEstimates]`
- Description: Get all active non-hidden products without providing any estimate. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `brand` | `String` | `"OCTOPUS_ENERGY_SPAIN"` | The market brand code. |
| `date` | `Date` |  | The date when product must be available. |
| `organizationName` | `String` |  | The organization from which filter the products. |
| `isHidden` | `Boolean` |  | Get products based on its hidden attribute. |

## `propertiesSearch(searchTerm: String!)`

- Return type: `[PropertySearchResult!]!`
- Description: Search for properties that are already in Kraken and match the search term.

| Arg | Type | Default | Description |
|---|---|---|---|
| `searchTerm` | `String!` |  | The search term. It can be an address or a meter point identifier. |

## `property(id: ID!)`

- Return type: `PropertyType`
- Description: A property with the given ID. Usually associated with supply points. The possible errors that can be raised are: - KT-CT-6622: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID!` |  | The property ID. |

## `propertySearch(searchTerm: String!)`

- Return type: `[PropertyType]`
- Deprecated: Yes (The 'propertySearch' field is deprecated. This query is being deprecated in favour of `propertiesSearch`. The latter returns not only the matched properties but the level of confidence in the results through the `score` field. - Marked as deprecated on 2023-05-23. - Scheduled for removal on or after 2024-01-01.)
- Description: Search for properties that are already in Kraken and match the search term.

| Arg | Type | Default | Description |
|---|---|---|---|
| `searchTerm` | `String!` |  | The search term. It can be an address or a meter point identifier. |

## `providerVirtualKeyDetails(provider: ProviderChoices!, deviceType: KrakenFlexDeviceTypes!)`

- Return type: `ProviderVirtualKeyDetailsType`
- Deprecated: Yes (The 'providerVirtualKeyDetails' field is deprecated. This query is part of the deprecated onboarding V1 journey. Instead, use `startSmartFlexOnboarding`. - Marked as deprecated on 2026-11-23. - Scheduled for removal on or after 2027-01-23. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/01a20f4b-1e58-7821-9ad4-22df3d8f1186/)
- Description: Virtual key details (e.g. certificate public key) for the provider (if available).

| Arg | Type | Default | Description |
|---|---|---|---|
| `provider` | `ProviderChoices!` |  | The provider to get the virtual key details for. |
| `deviceType` | `KrakenFlexDeviceTypes!` |  | The device type to get the virtual key details for (as providers may support multiple). |

## `provinces`

- Return type: `[Province]`
- Description: Spanish provinces.

## `question(formId: Int!)`

- Return type: `String`
- Description: Get the customer feedback survey question. The possible errors that can be raised are: - KT-CT-5513: Invalid data. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `formId` | `Int!` |  |  |

## `quoteConfigurationByNumber(number: String)`

- Return type: `QuoteConfigurationType`
- Description: Get a quote configuration by its number. The possible errors that can be raised are: - KT-CT-14701: QuoteConfiguration not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `number` | `String` |  | Unique number identifying the quote configuration. |

## `quoteConfigurationsByOpportunityNumber(opportunityNumber: String)`

- Return type: `[QuoteConfigurationType!]`
- Description: Get all quote configurations for an opportunity.

| Arg | Type | Default | Description |
|---|---|---|---|
| `opportunityNumber` | `String` |  | Number of the opportunity to retrieve quote configurations for. |

## `quoteRequest(code: String!)`

- Return type: `QuoteRequest`
- Description: The quote request with a list of quoted supply points and their products.

| Arg | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The quote request code. |

## `quotingParamDefinitionsForProductOffering(productOfferingIdentifier: ID)`

- Return type: `QuotedOfferingParamsType`
- Description: The possible errors that can be raised are: - KT-CT-12403: Product offering not found. - KT-CT-12404: Product offering has expired. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `productOfferingIdentifier` | `ID` |  | The identifier of the product offering. |

## `rateGroupTouScheme(specificationIdentifier: String!, rateGroupCode: String!)`

- Return type: `TimeOfUseSchemeType`
- Description: Get the time of use scheme definition and available time slots for a rate group within a product specification. The possible errors that can be raised are: - KT-CT-12010: Unable to find the product's specification. - KT-CT-12049: Rate specification not found in the given product specification. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `specificationIdentifier` | `String!` |  | The identifier of the product specification. |
| `rateGroupCode` | `String!` |  | The rate group code (rate specification code). |

## `rateLimitInfo`

- Return type: `CombinedRateLimitInformation`
- Description: Combined information about points-allowance rate limiting and request-specific rate limiting.

## `registeredKrakenflexDevice(accountNumber: String!)`

- Return type: `KrakenFlexDeviceType`
- Deprecated: Yes (The 'registeredKrakenflexDevice' field is deprecated. Please use 'devices' instead. - Marked as deprecated on 2024-04-23. - Scheduled for removal on or after 2026-03-01. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/677/)
- Description: A device registered with KrakenFlex for a given account. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |

## `retrieveSupplyAccountByCupsIdentifier(input: RetrieveSupplyAccountByCupsIdentifierInput!)`

- Return type: `String`
- Description: Get the account currently supplying a CUPS (electricity or gas). Returns null if the CUPS is not on supply with us. The possible errors that can be raised are: - KT-ES-7822: The CUPS provided is not valid. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RetrieveSupplyAccountByCupsIdentifierInput!` |  | The CUPS identifier to look up. |

## `returnSchedule(accountNumber: String!)`

- Return type: `[DepositReturnScheduleOutput]`
- Description: Get deposit agreement related return schedules for a given account. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to retrieve return schedules for. |

## `routingAttributes(category: String, search: String)`

- Return type: `[RoutingAttributeType]!`
- Description: Get routing attributes available for call routing configuration. The possible errors that can be raised are: - KT-CT-11816: Invalid routing attribute category. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `category` | `String` |  | Filter by category (LANGUAGE, OPERATIONS_GROUP, SKILL). |
| `search` | `String` |  | Filter by friendly name (case-insensitive). |

## `salesChannelByCode(input: SalesChannelByCodeInput!)`

- Return type: `SalesChannelType`
- Description: Retrieve a sales channel by its code. The possible errors that can be raised are: - KT-CT-12701: Invalid sales channel code. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SalesChannelByCodeInput!` |  | The sales channel to retrieve. |

## `salesFunnelByCode(input: SalesFunnelInput!)`

- Return type: `SalesFunnel`
- Description: Get the sales funnel by input. The possible errors that can be raised are: - KT-CT-8912: Funnel not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SalesFunnelInput!` |  | Input fields for retrieving the sales funnel. |

## `salesFunnels(input: SalesFunnelsInput)`

- Return type: `[SalesFunnel]`
- Description: Get all sales funnels.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SalesFunnelsInput` |  | Input fields for retrieving the sales funnels. |

## `searchExternalReferrals(input: SearchExternalReferralsInput!, before: String, after: String, first: Int, last: Int)`

- Return type: `ExternalReferralConnectionTypeConnection`
- Description: Search external referrals, newest first. Viewers whose access is limited to some brands only get referrals for accounts of those brands.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SearchExternalReferralsInput!` |  | Filters for the external referrals to return. Give at least one. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `searchLead(filters: SearchLeadFilters!)`

- Return type: `LeadIdType`
- Description: Search and return the identifiers of a lead. The possible errors that can be raised are: - KT-CT-8920: Search filters are invalid. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `filters` | `SearchLeadFilters!` |  | Filters to search for leads. All passed filters will be checked against the lead. |

## `searchLegalEntities(searchInput: LegalEntitySearchInput!, before: String, after: String, first: Int, last: Int)`

- Return type: `LegalEntityConnectionTypeConnection`
- Description: Search legal entities matching the given search criteria.

| Arg | Type | Default | Description |
|---|---|---|---|
| `searchInput` | `LegalEntitySearchInput!` |  | The search criteria for legal entities. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `simpleQuoteLevels`

- Return type: `[QuoteEstimatimation]`
- Deprecated: Yes (The 'simpleQuoteLevels' field is deprecated. Migrated to OE Backend API. - Marked as deprecated on 2025-10-27. - Scheduled for removal on or after 2025-11-10.)
- Description: Get quote estimation list.

## `sipsData(cups: String!, market: String!)`

- Return type: `SIPSData`
- Description: Get SIPS (Sistema Información Puntos Suministro) data for a given CUPS. The possible errors that can be raised are: - KT-ES-7820: SIPS data not available for the given supply point. - KT-ES-7821: An unexpected error occurred while attempting to retrieve SIPS data. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `cups` | `String!` |  | The CUPS identifier to retrieve SIPS data for. |
| `market` | `String!` |  | The market type: 'electricity' or 'gas'. |

## `siteworksRequests(ids: [UUID], createdAfter: DateTime, statuses: [RequestStatus], before: String, after: String, first: Int, last: Int)`

- Return type: `CoreSiteworksRequestConnectionTypeConnection`
- Deprecated: Yes (The 'siteworksRequests' field is deprecated. Please use getOnSiteJobsRequests instead. - Marked as deprecated on 2026-03-01. - Scheduled for removal on or after 2027-02-28.)
- Description: A query to get a subset of Requests.

| Arg | Type | Default | Description |
|---|---|---|---|
| `ids` | `[UUID]` |  | A list of request IDs. If provided, only these requests will be returned. |
| `createdAfter` | `DateTime` |  | Only requests created after this datetime will be included. |
| `statuses` | `[RequestStatus]` |  | Only requests with a status in this list will be included. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `smartFlexDeviceSupplyPoint(smartFlexDeviceId: String)`

- Return type: `SmartFlexDeviceSupplyPointType`
- Description: The supply point linked to the SmartFlex device.

| Arg | Type | Default | Description |
|---|---|---|---|
| `smartFlexDeviceId` | `String` |  | The SmartFlex device ID to get the supply point details for. |

## `smartFlexOnboardingWizard(wizardId: ID!)`

- Return type: `SmartFlexOnboardingWizard`
- Description: Get a specific Flex onboarding wizard by ID.

| Arg | Type | Default | Description |
|---|---|---|---|
| `wizardId` | `ID!` |  | The wizard's ID. |

## `smartFlexOnboardingWizards(accountNumber: String!, propertyId: Int, wizardId: ID, includeCancelled: Boolean, includeCompleted: Boolean, isResumable: Boolean)`

- Return type: `[SmartFlexOnboardingWizard!]`
- Description: A list of wizards for onboarding devices for an account and property. The possible errors that can be raised are: - KT-CT-4321: Serializer validation error. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number, e.g. A-12345678. |
| `propertyId` | `Int` |  | Only list wizards for this property. |
| `wizardId` | `ID` |  | To get a specific wizard by ID, if it exists. |
| `includeCancelled` | `Boolean` |  | Include cancelled wizards. |
| `includeCompleted` | `Boolean` |  | Include completed wizards. |
| `isResumable` | `Boolean` |  | Filters for onboarding wizards that can be resumed. List limits to one resumable wizard. |

## `solarSimulatorQuote(roofSize: Float!, consumption: Int!)`

- Return type: `SolarSimulationQuote`
- Deprecated: Yes (The 'solarSimulatorQuote' field is deprecated. Migrated to OE Backend API. - Marked as deprecated on 2025-10-27. - Scheduled for removal on or after 2025-11-10.)
- Description: Get solar simulator response data.

| Arg | Type | Default | Description |
|---|---|---|---|
| `roofSize` | `Float!` |  | Roof size in square meters. |
| `consumption` | `Int!` |  | High-range monthly consumption in EUR. |

## `solarTariff`

- Return type: `SpecialTariff`
- Description: Send information about the current solar tariff. The possible errors that can be raised are: - KT-ES-7802: The request to Chipiron was not fulfilled correctly. - KT-CT-1113: Disabled GraphQL field requested.

## `standardisedAddressInfo(postcode: String)`

- Return type: `StandardAddressInfo`
- Description: Get standardised address information from the postcode. The possible errors that can be raised are: - KT-CT-4410: Invalid postcode. - KT-ES-4401: Unexpected Chipiron vendor response. - KT-ES-4402: Error while calling Chipiron vendor. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `postcode` | `String` |  | Postcode used to retrieve standard address info. |

## `streetTypes`

- Return type: `[StreetType]`
- Description: Street types.

## `supplyPoint(externalIdentifier: String!, marketName: String!)`

- Return type: `SupplyPointType`
- Description: Get a supply point by its market specific id. The possible errors that can be raised are: - KT-CT-4722: Supply point readings API not configured. - KT-CT-4719: No supply point found for identifier provided. - KT-CT-4723: Invalid market name provided. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The market specific supply point id. |
| `marketName` | `String!` |  | The name of the market in which this supply point exists. |

## `supplyPointFieldDefinitions(marketName: SupplyPointMarketNameEnum!)`

- Return type: `SupplyPointFieldDefinitionsType`
- Description: Get the enrollment fields collected for a supply point in a given market, along with their choices and the rules controlling when they apply.

| Arg | Type | Default | Description |
|---|---|---|---|
| `marketName` | `SupplyPointMarketNameEnum!` |  | The market to return supply point enrollment fields for. |

## `supplyPointMarketsForEnrollment(productOfferingIdentifier: String)`

- Return type: `[SupplyPointMarketType!]!`
- Description: Get the markets a supply point can be enrolled in, in display order. The possible errors that can be raised are: - KT-CT-8974: Product offering not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `productOfferingIdentifier` | `String` |  | The product offering selected for the opportunity, to narrow the markets to those it supplies. Omit to get every market a supply point can be enrolled in. |

## `supplyPointStandingDataExistence(identifiers: [SupplyPointIdentifierInput!]!, valueAt: DateTime, believedAt: DateTime)`

- Return type: `[SupplyPointStandingDataExistenceType!]`
- Description: Check whether standing data exists for a list of supply points. Returns one result per requested identifier, in the order requested, with the validity of the standing data state if it exists. The state validity is null for supply points that do not exist at the requested times or whose data is malformed. Does not return the state data itself. The possible errors that can be raised are: - KT-CT-8804: Too many supply point identifiers. - KT-CT-8805: Unable to check supply point standing data existence. - KT-CT-8806: Supply point standing data is not available. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifiers` | `[SupplyPointIdentifierInput!]!` |  | The supply points to look up. At most 100 identifiers can be requested at once. |
| `valueAt` | `DateTime` |  | The time at which the state must be valid. Defaults to now. |
| `believedAt` | `DateTime` |  | The time at which the state was known to be valid. Defaults to the latest correct time. |

## `supplyPointStandingDataHistory(identifier: SupplyPointIdentifierInput!, startAt: DateTime!, endAt: DateTime!)`

- Return type: `[SupplyPointStandingDataHistoryStateType!]`
- Description: Return the historical standing data of one supply point. Overwritten states are omitted. The possible errors that can be raised are: - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-8806: Supply point standing data is not available. - KT-CT-8807: Unable to query supply point standing data history. - KT-CT-8808: Invalid time range. - KT-CT-8809: Unregistered market. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `SupplyPointIdentifierInput!` |  | The supply point to look up. |
| `startAt` | `DateTime!` |  | Start of the validity window, inclusive. |
| `endAt` | `DateTime!` |  | End of the validity window, exclusive. Equal to start_at is valid. |

## `supplyPointTimeOfUseReadings(externalIdentifier: String!, marketName: String!, startAt: DateTime!, endAt: DateTime!, timezone: String!, readingType: ReadingTypes!, timeOfUseSchemeName: String!, timeGranularity: TimeGranularities!)`

- Return type: `TimeOfUseReadingsType`
- Description: Return usage within the requested period, per device and register, bucketed into calendar periods and split by time-of-use band according to the named time-of-use scheme. Each reading is assigned to the band that is active at the start of its interval, then summed into the calendar period (of the requested time granularity, in the requested timezone) containing that instant. Readings that match no band are reported under the 'UNCOVERED' band. Periods that contain no readings are omitted from the result. The possible errors that can be raised are: - KT-CT-4719: No supply point found for identifier provided. - KT-CT-4723: Invalid market name provided. - KT-CT-15501: Time-of-use scheme not found. - KT-CT-15502: Peak reading type is not supported. - KT-CT-15503: Invalid timezone. - KT-CT-15504: Overlapping time-of-use activation rules. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The market-level external identifier of the supply point (e.g. ICP number). |
| `marketName` | `String!` |  | The market this supply point belongs to. |
| `startAt` | `DateTime!` |  | The start of the requested period (inclusive, timezone-aware). |
| `endAt` | `DateTime!` |  | The end of the requested period (exclusive, timezone-aware). |
| `timezone` | `String!` |  | IANA timezone name used for aggregation boundaries (e.g. 'Pacific/Auckland'). |
| `readingType` | `ReadingTypes!` |  | The reading type to group. PEAK is not supported. |
| `timeOfUseSchemeName` | `String!` |  | The name of the time-of-use scheme used to group the readings. |
| `timeGranularity` | `TimeGranularities!` |  | The time granularity to bucket usage into within each time-of-use band. |

## `supplyPoints(accountNumber: String, portfolioNumber: String, before: String, after: String, first: Int, last: Int)`

- Return type: `SupplyPointConnectionTypeConnection`
- Deprecated: Yes (The 'supplyPoints' field is deprecated. Please use 'supplyPointsInterface' instead. It returns SupplyPointInterfaceConnection, whose node is CommonSupplyPointInterface, and supports inline fragments (e.g. `... on WaterSupplyPointType`, `... on ElectricitySupplyPointType`). - Marked as deprecated on 2026-07-23. - Scheduled for removal on or after 2027-01-23.)
- Description: Get list of supply points.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | Filter meter points by account. |
| `portfolioNumber` | `String` |  | Filter meter points by portfolio. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `supplyPointsInterface(accountNumber: String, portfolioNumber: String, before: String, after: String, first: Int, last: Int)`

- Return type: `SupplyPointInterfaceConnection`
- Description: Get list of supply points. Node type is the CommonSupplyPointInterface; use inline fragments (e.g. `... on WaterSupplyPointType`, `... on ElectricitySupplyPointType`) to access concrete types.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | Filter meter points by account. |
| `portfolioNumber` | `String` |  | Filter meter points by portfolio. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `supportUser(id: ID, email: String)`

- Return type: `SupportUserType!`
- Description: Get a support user by ID or email address. The possible errors that can be raised are: - KT-CT-10822: Unauthorized. - KT-CT-10823: Either id or email must be provided. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `id` | `ID` |  | The ID of the support user, as carried by events such as `support_user_id`. An unknown or inactive support user returns an Unauthorized error. |
| `email` | `String` |  | The email of the support user. An unknown or inactive support user returns an Unauthorized error. |

## `supportUserForVendorUserId(vendor: VoiceVendor!, vendorUserId: String!)`

- Return type: `SupportUserType!`
- Description: Get the support user linked to a user ID in the given voice vendor's system. The possible errors that can be raised are: - KT-CT-11832: Support user not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `vendor` | `VoiceVendor!` |  | The voice vendor that the user ID belongs to. |
| `vendorUserId` | `String!` |  | Unique ID of the user in the vendor's system. |

## `taskResult(taskId: String!, accountNumber: String!)`

- Return type: `TaskResult`
- Description: Get the status of a background task. The possible errors that can be raised are: - KT-CT-10401: Task not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `taskId` | `String!` |  |  |
| `accountNumber` | `String!` |  |  |

## `termsAndConditionsForProduct(productCode: String!)`

- Return type: `[TermsAndConditionsType]`
- Description: Get the active terms and conditions for a market supply product. The possible errors that can be raised are: - KT-CT-8501: No active terms and conditions found for product. - KT-CT-1199: Too many requests. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `productCode` | `String!` |  | The product code of the market supply product. |

## `thirdPartyViewer`

- Return type: `ThirdPartyOrganizationType`
- Description: The currently authenticated third party. This field requires the `Authorization` header to be set.

## `trigger(triggerId: ID!)`

- Return type: `Trigger!`
- Description: Get the details of a published trigger with a given ID. The possible errors that can be raised are: - KT-CT-9904: Trigger not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `triggerId` | `ID!` |  | The ID of the trigger. |

## `validateReferralCode(value: String!)`

- Return type: `ReferralClaimCodeType`
- Description: Validate referral claim code.

| Arg | Type | Default | Description |
|---|---|---|---|
| `value` | `String!` |  | Referral claim code value. |

## `vehicleChargingPreferences(accountNumber: String!)`

- Return type: `VehicleChargingPreferencesType`
- Deprecated: Yes (The 'vehicleChargingPreferences' field is deprecated. Please use 'devices.preferences' instead. - Marked as deprecated on 2024-04-23. - Scheduled for removal on or after 2026-03-01. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/675/)
- Description: Vehicle charging preference details. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4339: Your device charging preferences could not be fetched. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |

## `verificationStatus(email: String!)`

- Return type: `EmailVerificationStatus`
- Description: Check the verification status of a given email address.

| Arg | Type | Default | Description |
|---|---|---|---|
| `email` | `String!` |  | The email address to be checked. |

## `viewer`

- Return type: `EspAccountUserType`
- Description: The currently authenticated user. This field requires the `Authorization` header to be set.

## `voiceCampaign(campaignId: String!)`

- Return type: `VoiceCampaignType!`
- Description: Get the voice campaign for a given ID. The possible errors that can be raised are: - KT-CT-11501: Voice campaign not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `campaignId` | `String!` |  | The campaign ID. |

## `voiceCampaigns(status: CampaignStatus, campaignType: TypeOfVoiceCampaign, name: String, before: String, after: String, first: Int, last: Int)`

- Return type: `VoiceCampaignConnectionTypeConnection!`
- Description: Get voice campaigns.

| Arg | Type | Default | Description |
|---|---|---|---|
| `status` | `CampaignStatus` |  | Filter by campaign status. |
| `campaignType` | `TypeOfVoiceCampaign` |  | Filter by campaign type. |
| `name` | `String` |  | Filter by campaign name. |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `vouchersBalanceDetail(accountNumber: ID!)`

- Return type: `VouchersBalanceDetail`
- Description: Query the detail of vouchers balance for an account. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4178: No account found with given account number. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The account number. |

## `vouchersForAccount(accountNumber: ID!, redeemableOnly: Boolean!, purchasedFromDate: Date, purchasedBeforeDate: Date, availableFromDate: Date, availableBeforeDate: Date, excludeRefunded: Boolean = false, excludeByDisplayName: [String], before: String, after: String, first: Int, last: Int)`

- Return type: `VoucherPurchaseConnectionTypeConnection`
- Description: Query the voucher purchases for an account.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The account number. |
| `redeemableOnly` | `Boolean!` |  | Whether to only return vouchers that can be redeemable. |
| `purchasedFromDate` | `Date` |  | An optional date to limit the response to vouchers that have been purchased from the particular date (inclusive) onwards. |
| `purchasedBeforeDate` | `Date` |  | An optional date to limit the response to vouchers that have been purchased before the particular date (exclusive). |
| `availableFromDate` | `Date` |  | An optional date to limit the response to vouchers that are available from the particular date (inclusive) onwards. |
| `availableBeforeDate` | `Date` |  | An optional date to limit the response to vouchers that are available before the particular date (exclusive). |
| `excludeRefunded` | `Boolean` | `false` | Whether to exclude refunded vouchers from the response. By default, refunded vouchers will be included in the response. |
| `excludeByDisplayName` | `[String]` |  | An optional list of display names to exclude from the results (case-insensitive). |
| `before` | `String` |  |  |
| `after` | `String` |  |  |
| `first` | `Int` |  |  |
| `last` | `Int` |  |  |

## `workSchedule(identifier: String!)`

- Return type: `WorkScheduleType!`
- Description: Get the work schedule with the given identifier. The possible errors that can be raised are: - KT-CT-11804: Work schedule not found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String!` |  | The identifier of the work schedule (also known as the 'slug'). |

