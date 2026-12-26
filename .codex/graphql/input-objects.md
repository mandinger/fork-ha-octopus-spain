# Input Objects

Total `INPUT_OBJECT` types: **666**

## `ACHDirectDebitDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `bankName` | `String` |  | The name of the bank. |
| `bankRoutingNumber` | `String!` |  | The 9-digit bank routing number. |
| `fingerprint` | `String` |  | The unique digital identifier of this bank account. |
| `lastFourDigits` | `String!` |  | The last four digits of the account number. |

## `ACSSDebitDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `bankName` | `String` |  | The name of the bank. |
| `fingerprint` | `String` |  | The unique digital identifier of this bank account. |
| `institutionNumber` | `String!` |  | The 3-digit bank identifier. |
| `lastFourDigits` | `String!` |  | The last four digits of the account number. |
| `transitNumber` | `String!` |  | The 5-digit branch identifier. |

## `APIBrownoutInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `statuses` | `[APIBrownoutStatus]` |  | Return brownouts with these statuses. |

## `APIExceptionQueryInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID` |  | The account number to filter for. |
| `category` | `APIExceptionCategories` | `null` | The category to filter for. |
| `channel` | `String` |  | The channel to filter for. |
| `customerContact` | `String` |  | The customer contact to filter for. |
| `externalIdentifier` | `String` |  | The external identifier to filter for. |
| `priority` | `APIExceptionPriority` | `null` | The priority to filter for. |
| `resolutionStatus` | `APIExceptionResolutionStatus` | `null` | The resolution status to filter for. |
| `resolutionType` | `APIExceptionResolutionType` | `null` | The resolution type to filter for. |
| `supplyPointIdentifier` | `ID` |  | The supply point identifier to filter for. |
| `tags` | `[APIExceptionTags]` |  | Tags to filter for. |
| `userId` | `ID` |  | The user ID to filter for. |

## `AcceptGoodsQuoteInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `clientParams` | `JSONString` |  | A JSON object containing client parameters to store on the quote. |
| `marketParams` | `JSONString` |  | A JSON object containing market parameters to store on the purchase. |
| `quoteId` | `ID!` |  | ID of the accepted quote. |

## `AcceptOfferForQuotingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `ID` |  | Identifier of the Offer. |

## `AcceptRetentionOfferInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `offerIdentifier` | `UUID!` |  | Identifier of the offer the customer accepted. |

## `AccountBillingAddressInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number of the account to update. |
| `billingAddress` | `BillingAddressDetailsInput` | `null` | Billing address details. |

## `AccountLedgerInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The account number. |
| `ledgerNumber` | `String` |  | The ledger number for the account. |

## `AccountNumberInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |

## `AccountReferenceInput`

The input type for the account reference.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `namespace` | `String!` |  | The namespace for the reference. |
| `value` | `String!` |  | The reference value. |

## `AccountSearchInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `account` | `String` |  | Internal account id (not account number). |
| `accountNumber` | `String` |  | The account number eg. A-FF15AE70. |
| `accountReferences` | `String` |  | Account Reference. |
| `bill` | `String` |  | Bills (Shortcut). |
| `billingName` | `String` |  | Account or Billing name. |
| `businessName` | `String` |  | Business name. |
| `businessNumber` | `String` |  | Business identifier or number. |
| `cups` | `String` |  | CUPS of supply points. |
| `device` | `String` |  | Device ID. |
| `email` | `String` |  | Email of the account user. |
| `location` | `String` |  | Location (Supply or Billing, full or partial, address or post code). |
| `meterSerialNumber` | `String` |  | Meter Serial Number. |
| `nif` | `String` |  | NIF of the account user. |
| `phone` | `String` |  | Phone number of the account user. |
| `portfolioNumber` | `String` |  | The portfolio number eg. P-A123B456. |
| `statements` | `String` |  | Statements (Alias for bills). |
| `urn` | `String` |  | URN Number. |
| `user` | `String` |  | The Account User ID (not account number). |

## `AccountUserDetailInput`

Identifies an account user by a detail namespace and value.

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace` | `String!` |  | The namespace of the account user detail. |
| `value` | `String!` |  | The value of the account user detail. |

## `ActiveLegalEntityInput`

The legal entity of a business lead. The legal entity is found by its name, type and legal address. If there's none, a new active legal entity is created with these details.

| Field | Type | Default | Description |
|---|---|---|---|
| `industryClassificationCodes` | `[String]` |  | The industry classification (SIC) codes of the legal entity. |
| `legalAddress` | `RichAddressInput!` |  | The legal address of the legal entity. |
| `legalEntityType` | `String!` |  | The type of the legal entity, e.g. 'LTD' or 'SOLE_TRADER'. |
| `name` | `String!` |  | The registered name of the legal entity. |
| `primaryTaxIdentifierNumber` | `String` |  | The primary tax identifier number of the legal entity. |
| `registrationNumber` | `String` |  | The primary registration number of the legal entity. |
| `secondaryRegistrationNumber` | `String` |  | The secondary registration number of the legal entity. |
| `secondaryTaxIdentifierNumber` | `String` |  | The secondary tax identifier number of the legal entity. |
| `tradingName` | `String` |  | The name the legal entity trades under. |

## `ActualizeContractInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `NonEmptyString!` |  | The unique identifier of the contract to actualize. |
| `validFromDate` | `IndustryMidnightAlignedDateField!` |  | The date from when the contract actualization is valid. |

## `AdHocRecipientInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String` |  | Recipient's email. |
| `familyName` | `String!` |  | Recipient's family name. |
| `givenName` | `String!` |  | Recipient's given name. |
| `mobile` | `String` |  | Recipient's mobile number. |
| `postalAddress` | `RichAddressInput` |  | Recipient's postal address. |
| `title` | `String` |  | Recipient's title. |

## `AddBusinessToSegmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `businessId` | `ID!` |  | The business ID. |
| `segmentName` | `String!` |  | The segment name. |

## `AddCampaignToAccountInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `campaign` | `String!` |  | The slug of the campaign we want to assign. |
| `expiryDate` | `Date` |  | The date in which the link between the campaing and the account is meant to expire. If null, no specific expiring date will be set. |
| `startDate` | `Date` |  | The date in which the link between the campaing and the account is meant to start. If null, no specific start date will be set. |

## `AddChildToPropertyInput`

Input for adding a child property to a parent property in a hierarchy.

| Field | Type | Default | Description |
|---|---|---|---|
| `childId` | `ID!` |  | The ID of the child property to add to the parent. |
| `hierarchyName` | `String` | `"default"` | The name of the hierarchy. |
| `parentId` | `ID!` |  | The ID of the parent property. |

## `AddComplaintNoteInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `complaintUuid` | `UUID!` |  | The UUID of the complaint to add the note to. |
| `content` | `String!` |  | The content of the note. |

## `AddHistoricalCallParticipantsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `participants` | `[HistoricalCallParticipantInput!]!` |  | The list of historical call participants to add. |

## `AddHistoricalCallRecordingsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `recordings` | `[HistoricalCallRecordingInput!]!` |  | The list of historical call recordings to add. |

## `AddHistoricalCallTranscriptionsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `transcriptions` | `[HistoricalCallTranscriptionInput!]!` |  | The list of historical call transcriptions to add. |

## `AddNoteToInkConversationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `addedAt` | `DateTime` |  | The time at which the note will appear to have been added (defaults to now). |
| `content` | `String!` |  | The content of the note. |
| `conversationRelayId` | `ID!` |  | The relay id of the conversation that will be assigned to the bucket. |
| `isPinned` | `Boolean` | `false` | Is the note pinned, to make it clearer to the support user. |

## `AddOpportunityEventDataInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `conversionStatus` | `ConversionStatusEventDataInput` |  | Structured payload for this opportunity event type. |
| `flow` | `FlowEventDataInput` |  | Structured payload for this opportunity event type. |

## `AddOpportunityEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `eventData` | `AddOpportunityEventDataInput!` |  | Structured event payload. Provide exactly one branch; that branch selects the event type (for example ``btp`` records a BTP event, ``conversionStatus`` records CONVERSION_STATUS). |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity. |

## `AddParentToPropertyInput`

Input for adding a parent property to a child property in a hierarchy.

| Field | Type | Default | Description |
|---|---|---|---|
| `childId` | `ID!` |  | The ID of the child property. |
| `hierarchyName` | `String` | `"default"` | The name of the hierarchy. |
| `parentId` | `ID!` |  | The ID of the parent property to add to the child. |

## `AddPartnerUserToTeamInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `partnerTeamNumber` | `String!` |  | The number of the partner team to assign the user to. |
| `partnerUserNumber` | `String!` |  | The number of the partner user to assign. |

## `AddPortfolioReferenceInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `portfolioNumber` | `String!` |  | The portfolio number to which the reference will be added. |
| `referenceNamespace` | `String!` |  | The namespace of the portfolio reference. |
| `referenceValue` | `String!` |  | The value of the portfolio reference. |

## `AddPropertyInput`

Input type for adding a new property to an account.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to add the property to. |
| `address` | `RichAddressInput!` |  | The address of the property using the rich address format. |

## `AddPropertyToHierarchyInput`

Input for adding a property to a hierarchy as a root node.

| Field | Type | Default | Description |
|---|---|---|---|
| `hierarchyName` | `String` | `"default"` | The name of the hierarchy to add the property to. |
| `propertyId` | `ID!` |  | The ID of the property to add to the hierarchy. |

## `AddSignupReferralOnAccountInput`

Required information for creating a referral reward for an organization

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number for the referred account. |
| `schemeCode` | `String!` |  | The referral scheme code for the organization. |

## `AddStorylineToInkConversationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `analyzerResults` | `[InkStorylineAnalyzerResultInput!]` |  | Optional analyzer results from Neuralink. |
| `conversationRelayId` | `ID!` |  | The relay id of the conversation that will be assigned to the bucket. |
| `entries` | `[InkStorylineEntryInput!]!` |  | A list of entries to add to the storyline. |
| `generatedAt` | `DateTime!` |  | The time the storyline was generated. |
| `knowledgeArticleIds` | `[Int!]` |  | A list of knowledge article IDs to associate with the storyline. |
| `neuralinkRequestId` | `UUID!` |  | The Neuralink request ID. |
| `summary` | `String` |  | The summary of the storyline. |
| `topic` | `String` |  | The topic of the storyline. |
| `triggerId` | `String` |  | The Neuralink trigger ID that caused this storyline to be generated. |

## `AddUserToPortfolioInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `portfolioNumber` | `String!` |  | The portfolio number for the portfolio to add the user to. |
| `roleCode` | `String!` |  | The role code to assign to the user. |
| `userNumber` | `String!` |  | The user number for the user to add to the portfolio. |

## `AddressFieldGroupInput`

A group of address field values.

| Field | Type | Default | Description |
|---|---|---|---|
| `fields` | `[AddressFieldInput!]!` |  | The fields within this group. |
| `name` | `String!` |  | The machine identifier of the group (e.g. 'address_fields', 'country_selection'). |

## `AddressFieldInput`

A single address field value submission.

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `String!` |  | The machine identifier of the field (e.g. 'locality', 'postal_code'). |
| `value` | `String` |  | The submitted value for this field. Null means no value provided. |

## `AffiliateOrganisationsInput`

Filters for the affiliate organisations query.

| Field | Type | Default | Description |
|---|---|---|---|
| `isActive` | `Boolean` |  | When set, return only organisations with this active status. |

## `AlignAnswersForQuestionnaireInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `answers` | `[QuestionSlugAndAnswerValueInput!]!` |  | The question slugs and answer values to align for the target. Replaces all saved answers for the target. Answers for questions not included, or with an empty answer, are removed. |
| `questionnaireSlug` | `String!` |  | The questionnaire slug to align questions and answers for. |
| `targetId` | `ID!` |  | The account number for account-targeted questionnaires, the property ID for property-targeted questionnaires, or the account property effective period ID for account-property-effective-period-targeted questionnaires. |

## `AmendContractSubjectInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `additions` | `[SubjectAdditionInput]` |  | Accounts to add to the contract's subject group. |
| `identifier` | `NonEmptyString!` |  | The unique identifier of the business contract to amend. |
| `removals` | `[SubjectRemovalInput]` |  | Accounts to remove from the contract's subject group. |
| `updates` | `[SubjectUpdateInput]` |  | Updates to existing account membership periods in the subject group. |

## `AmendPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `amount` | `Int!` |  | The new amount for the amended payment. |
| `paymentDate` | `Date!` |  | The new date to collect the payment. |
| `paymentId` | `Int` |  | The ID of the payment to amend. Deprecated: use paymentUuid instead. |
| `paymentUuid` | `String` |  | The UUID of the payment to amend. |
| `reason` | `String` |  | Reason for amending the payment. |

## `ApproveRepaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The account number for the requested repayment. |
| `repaymentId` | `ID!` |  | The id of the account repayment to be approved. |

## `ArchiveKnowledgeDatabaseArticleInput`

Required information for archiving a Knowledge Database article.

| Field | Type | Default | Description |
|---|---|---|---|
| `articleId` | `Int!` |  | The ID of the article to archive. |

## `ArchivedCallRecordingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `archivedRecordingFileUri` | `URI!` |  | An S3 virtual-hosted-style URL pointing to the recording file in the S3_ARCHIVE_BUCKET, e.g. https://<bucket>.s3.<region>.amazonaws.com/<key>. The file must already exist in the bucket; it will not be downloaded or copied. |
| `vendorCallLegId` | `String!` |  | The vendor's call leg ID, used to find the call participant and associate the recording with the correct call. |

## `AssessCollectionProcessRecordForPauseInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `allowUnpausing` | `Boolean` |  | Whether to resume automatic pauses when no pause rule applies. Defaults to false. |
| `number` | `String!` |  | The collection process number to run pause assessment against. |

## `AssessCollectionProcessRecordForWithdrawalInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | The collection process number to run withdrawal assessment against. |

## `AssignInkBucketInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bucketName` | `String!` |  | The name of the bucket to assign the conversation to. |
| `conversationRelayId` | `ID!` |  | The relay id of the conversation that will be assigned to the bucket. |

## `AssignSupplyPointToEstimationGroupInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `estimationGroupCode` | `String!` |  | Unique slug identifier for the estimation group. |
| `supplyPointExternalId` | `String!` |  | Supply point external identifier. |
| `supplyPointPeriodStart` | `DateTime` | `null` | Datetime period start to look for supply point. |

## `AssociateArchivedCallRecordingsWithCallsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `recordings` | `[ArchivedCallRecordingInput!]!` |  | The list of external call recordings to associate with calls. |

## `AssociateCallWithAccountInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to associate to the call. |
| `callId` | `ID!` |  | The ID of the call. |

## `AssociateItemToCollectionProcessInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `extraDetails` | `JSONString` |  | A JSON object of additional details regarding the item. |
| `itemReference` | `String!` |  | Unique reference to look up the associated item (ex. UUID or primary key). |
| `itemType` | `CollectionProcessAssociatedItemType!` |  | Associated item type. |
| `number` | `String!` |  | The Collection Process Record Number. |
| `occurredAt` | `DateTime` |  | The datetime when action that resulted in the associated item happened. |

## `AttachAgreementsToContractsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountContractIdentifier` | `String` |  | Identifier of the account contract to attach the agreements to. |
| `agreementIds` | `[Int!]!` |  | IDs of the agreements to attach. |
| `businessContractIdentifier` | `String` |  | Identifier of the business contract to attach the agreements to. |

## `AudioRecordingInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` | `null` | Account number. |
| `addressLine1` | `String` | `""` | Address line 1. |
| `addressLine2` | `String` | `""` | Address line 2. |
| `addressLine3` | `String` | `""` | Address line 3. |
| `addressLine4` | `String` | `""` | Address line 4. |
| `addressLine5` | `String` | `""` | Address line 5. |
| `contentType` | `String!` |  | Content type of the recording. |
| `duration` | `String!` |  | Duration of the recording in seconds. |
| `fileSize` | `Int!` |  | Size of the file in bytes. |
| `id` | `UUID` |  | UUID of the audio recording. |
| `locationAt` | `DateTime` | `null` | Timestamp of the recorded location. |
| `locationHorizontalAccuracy` | `Int` | `null` | Horizontal accuracy of the location. |
| `locationLatitude` | `Decimal` | `null` | Latitude of the recorded location. |
| `locationLongitude` | `Decimal` | `null` | Longitude of the recorded location. |
| `outcomes` | `[OutcomeInput]` | `[]` | List of outcomes for the session. |
| `photos` | `[PhotoInput]` | `[]` | List of uploaded photos. |
| `postcode` | `String` | `""` | Postal code. |
| `s3Bucket` | `String!` |  | S3 bucket where the audio file is stored. |
| `s3Key` | `String!` |  | S3 key for the audio recording. |
| `salesMode` | `String` | `""` | Sales mode of the session. |
| `scans` | `[String]` | `[]` | List of scan values. |
| `startedAt` | `DateTime!` |  | Start time of the session. |
| `stoppedAt` | `DateTime!` |  | End time of the session. |
| `subdomain` | `String!` |  | Subdomain of the affiliate link. |
| `type` | `String` | `null` | Type of the session. |

## `AusBECSDirectDebitDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `bankName` | `String` |  | The name of the bank. |
| `bsbNumber` | `String!` |  | The 6-digit bank-state-branch identifier (format: XXX-XXX). |
| `fingerprint` | `String` |  | The unique digital identifier of this bank account. |
| `lastFourDigits` | `String!` |  | The last four digits of the account number. |

## `AuthenticationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accessToken` | `String` |  | SSO access token for the chosen provider authentication. |
| `authorizationCode` | `String` |  | Provider code from user login used for SSO. |
| `expiresIn` | `Int` |  | SSO token expiry for the provider's authentication (integer in seconds). |
| `providerDeviceId` | `String` |  | ID of the device in the external provider system. |
| `redirectUri` | `String` |  | Full redirect URI (including all query string parameters) from the result of an OAuth 2.0 flow. |
| `refreshToken` | `String` |  | SSO refresh token for the chosen provider authentication. |
| `state` | `String` |  | State from user login used for SSO. |

## `AwardLoyaltyPointsInput`

The input type for awarding Loyalty Points.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `idempotencyKey` | `UUID` |  | A unique idempotency key for the award operation. |
| `note` | `String` |  | A note about the award. |
| `points` | `Int!` |  | The number of Loyalty Points to award. |
| `reasonCode` | `LoyaltyPointAwardEntryReasonCode` |  | The reason code associated with the award. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `BACSDirectDebitDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `fingerprint` | `String` |  | The unique digital identifier of this bank account. |
| `lastFourDigits` | `String!` |  | The last four digits of the account number. |
| `sortCode` | `String!` |  | The sort code of the bank account. |

## `BPAYDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountName` | `String` |  | The name of the account holder. |
| `billerCode` | `String!` |  | The BPAY biller code. |
| `referenceNumber` | `String!` |  | The BPAY reference number. |

## `BackendScreenEventInput`

Input for a backend action.

| Field | Type | Default | Description |
|---|---|---|---|
| `eventId` | `ID!` |  | The ID of the action to perform. |
| `params` | `[BackendScreenParamInputType]` |  | List of key-value pairs (strings) to pass as parameters to the mutation. |

## `BackendScreenParamInputType`

A key-value pair (both Strings) which is passed in parameters to a backend action.

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `String!` |  |  |
| `value` | `String!` |  |  |

## `BalanceTriggeredScheduleInput`

A payment schedule which triggers a payment the balance of a ledger drops below a certain value.

| Field | Type | Default | Description |
|---|---|---|---|
| `balanceThreshold` | `Int!` |  | The ledger balance (in the minor currency unit) which when passed will trigger a payment to be taken. |
| `targetBalance` | `Int` | `0` | The target balance (in the minor currency unit) for the ledger; used to calculate the payment amount. Defaults to zero. |

## `BankDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String` |  | The name of the account holder. Required by nearly all vendors. |
| `accountNumber` | `String` |  | The domestic bank account number. Used together with `branchCode` for GBR, AUS, NZL and CAN bank details. Not needed when `iban` is provided. |
| `accountType` | `String` |  | The account type. For NZL this is the account suffix (sent together with `bankCode`). For USA it is `CHQ` (checking) or `SAV` (savings). Not used for IBAN, GBR, AUS or CAN details. |
| `bankCode` | `String` |  | The bank identifier. Used for NZL (together with `accountType`) and CAN bank details. Not used for IBAN, GBR or AUS details. |
| `branchCode` | `String` |  | The branch identifier: the sort code (GBR), BSB (AUS) or branch code (NZL/CAN). Used together with `accountNumber`. Not needed when `iban` is provided. |
| `iban` | `String` |  | The International Bank Account Number. Used by SEPA vendors. Not used by vendors that take local account details (GBR, AUS, NZL). |

## `BaseInitializeAccountInput`

Minimum input required to initiate the Initialize Account step prior to sign up. This type should be extended by clients/territories in order to define the input required by the specific client/territory for account preparation. Either the preferred rich_billing_address or the legacy billing_address must be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountType` | `AccountTypeChoices` | `DOMESTIC` | The type of account to create. |
| `billingAddress` | `LifecycleAddressInput` | `null` | The billing address in legacy format. Must be provided if rich_billing_address is not provided. |
| `billingName` | `String!` |  | The billing name. |
| `brandCode` | `String!` |  | The brand of the created account. |
| `chosenPaymentDay` | `Int` |  | The chosen payment day. |
| `dateOfSale` | `Date` |  | The date of sale, defaults to today if not provided. |
| `portfolioNumber` | `String` |  | The number of the portfolio that the account will be associated with. |
| `preferredSsd` | `Date` |  | The preferred supply start date. |
| `richBillingAddress` | `RichAddressInput` | `null` | The billing address in the preferred RichAddress format. Must be provided if billing_address is not provided. |
| `salesInfo` | `SalesInformationInput!` |  | Sales information. |
| `supplyPointInfoList` | `[PrepareAccountSupplyPointInput]` |  | Information of the supply points that the customer is intending to sign up for supply. |
| `userNumber` | `String!` |  | The number of the user that owns the account. |

## `BaseInitializeUserInput`

Minimum input required to initiate the Initialize User step prior to sign up. This type should be extended by clients/territories in order to define the input required by the specific client/territory for user preparation.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountType` | `AccountTypeChoices` | `DOMESTIC` | The type of account this user is associated with initially. |
| `brandCode` | `String!` |  | The brand of the created portfolio. |
| `customerDetails` | `CustomerDetailsInput!` |  | The customer's details. |
| `details` | `[DetailsInputType]` |  | Optional user details to set on the user (e.g. namespace-based values like SSN last 4, PIN). |
| `portfolioNumber` | `String` |  | The number of portfolio this user will be linked to. |
| `role` | `RoleString` | `null` | The user's role for the portfolio. |

## `BaseLeaveSupplierInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The Kraken account number. |
| `futureBillingAddress` | `RichAddressInput` | `null` | Future billing address. |
| `idempotencyKey` | `String` |  | Optional idempotency key to prevent duplicate journey creation on retry. |
| `isHouseMove` | `Boolean` | `false` | Whether this leave supplier is part of a house move. |
| `marketData` | `LeaveSupplierMarketInputType` | `null` |  |
| `subtype` | `LeaveSupplierSubType` | `null` | The type of leave supplier process to initiate. |

## `BespokeRateConfigurationInput`

Input type for the BespokeRateConfigurationType.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `schedules` | `[BespokeRateScheduleInput]` |  | The schedules for the bespoke rate configuration. |

## `BespokeRateItemInput`

Item for the BespokeRateConfiguration term.

| Field | Type | Default | Description |
|---|---|---|---|
| `pricePerUnit` | `Decimal` |  | The price per unit for the bespoke rate item. |
| `rateSpecificationCode` | `String` |  | The rate specification code for the bespoke rate item. |
| `rateSpecificationType` | `String` | `"PRODUCT_RATE"` | The rate specification type for the bespoke rate item. |
| `variantProfile` | `VariantProfileInput` |  | The variant profile for the bespoke rate item. |

## `BespokeRateScheduleInput`

Schedule for the BespokeRateConfiguration term.

| Field | Type | Default | Description |
|---|---|---|---|
| `items` | `[BespokeRateItemInput]` |  | The items for the bespoke rate schedule. |
| `productCode` | `String` |  | The product code for the bespoke rate schedule. |
| `supplyPointIdentifier` | `String` | `null` | The external identifier of the supply point that this bespoke rate schedule targets. |
| `validFrom` | `DateTime` |  | The datetime the schedule of bespoke rates is valid from. |
| `validTo` | `DateTime` |  | The datetime the schedule of bespoke rates is valid to. |

## `BespokeRateTermInput`

Input for updating a bespoke rate term within a quote configuration.

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String!` |  | The unique identifier for the term within the quote configuration. |
| `schedules` | `[UpdateBespokeRateScheduleInput]!` |  | The schedules to update within this term. |

## `BetalingsserviceDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String` |  | The name of the account holder. |
| `bankRegistrationNumber` | `String!` |  | The bank registration number of the bank account linked to this mandate, or "****" if unknown. |
| `lastFourDigits` | `String!` |  | The last four digits of the bank account linked to this mandate, or "****" if unknown. |

## `BillDueDateInput`

Input type for BillDueDateTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `numberOfDays` | `Int` |  | The number of days to pay a bill from issue date, after which the debt becomes delinquent. |
| `typeOfDays` | `DayType` |  | The type of day to consider (WORKING or CALENDAR). |

## `BillTriggeredBalanceTargetScheduleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `targetBalance` | `Int` | `0` | The target balance (in the minor currency unit) for the ledger; used to calculate the payment amount. Defaults to zero. |

## `BillTriggeredScheduleInput`

A payment schedule which triggers a payment when a bill is issued. Optionally a payment day frequency multiplier can be specified in which case the payment is taken on the first occurrence of the payment day after a bill has been issued.

| Field | Type | Default | Description |
|---|---|---|---|
| `frequencyMultiplier` | `Int` |  | The multiple of months at which payment are taken. Required when a payment day is chosen, ignored if payment day not set. |
| `paymentDay` | `Int` |  | The day of the month at which to take payment; allowed values -28 to 28 (excl. 0). Negative values count backwards from the end of the month. If not provided payment is taken whenever a bill is issued. |

## `BillingAddressDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `administrativeArea` | `String` |  | Administrative area. |
| `country` | `String` |  | Billing country. |
| `deliveryPointIdentifier` | `String` |  | Billing delivery point identifier. |
| `dependentLocality` | `String` |  | Billing dependent locality. |
| `geographicalId` | `String` |  | Billing address geographical identifier. |
| `locality` | `String` |  | Billing locality. |
| `postalCode` | `String` |  | Billing postal code. |
| `sortingCode` | `String` |  | Billing sorting code. |
| `streetAddress` | `String` |  | Billing street address. |
| `structuredStreetAddress` | `GenericScalar` |  | Billing structured street address. |
| `subAdministrativeArea` | `String` |  | Second-level administrative area. |

## `BillingDocumentIssuanceFrequencyInput`

Input type for the BillingDocumentIssuanceFrequencyTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |

## `BuildEnrollmentPayloadInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `opportunityNumber` | `ID!` |  | The opportunity number to build enrollment payload for. |

## `BulkAwardLoyaltyPointsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `awards` | `[BulkAwardLoyaltyPointsItemInput]!` |  | The list of loyalty points awards to process. |
| `note` | `String` |  | A note applied to all awards in this bulk request. |
| `reasonCode` | `LoyaltyPointAwardEntryReasonCode` |  | The reason code associated with all awards in this bulk request. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `BulkAwardLoyaltyPointsItemInput`

The input type for a single loyalty points award in a bulk request.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `idempotencyKey` | `UUID!` |  | A unique idempotency key for this award operation. |
| `points` | `Int!` |  | The number of Loyalty Points to award. |

## `BusinessCreditCheckDataInput`

Input identifying the business to return credit check data for.

| Field | Type | Default | Description |
|---|---|---|---|
| `entityReference` | `EntityReferenceInput!` |  | The business to return credit check data for. |

## `BusinessDetailInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `String!` |  | The key of the business detail. |
| `value` | `String!` |  | The value of the business detail. |

## `CallMetadataInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `callId` | `ID!` |  | The ID of the call to add the metadata to. |
| `metadata` | `[CallMetadataItemInput!]!` |  | List of metadata items to add to the call. |

## `CallMetadataItemInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `hideOnSupportSite` | `Boolean` | `false` | Whether this metadata item should be hidden on the support site and kraken phone. |
| `key` | `String!` |  | The key of the metadata item. |
| `value` | `String!` |  | The value of the metadata item. |

## `CallerIdentificationRestrictionsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountBrandCodes` | `[String!]` |  | Brand codes to restrict suggested accounts. When provided, only accounts belonging to one of these brands are suggested for the caller. |

## `CampaignItemInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number of the item. |
| `callWindowEnd` | `DateTime` |  | The end of the call window for the item. |
| `callWindowStart` | `DateTime` |  | The start of the call window for the item. |
| `metadata` | `JSONString` |  | The metadata of the item. |
| `phoneNumber` | `String` |  | The phone number of the item. |

## `CancelEnrollmentInput`

Input required to cancel an enrollment.

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String` |  | The identifier of the process to cancel. |
| `reason` | `String` |  | The reason for the cancellation. |

## `CancelLeaveSupplierInput`

Input required to cancel a LeaveSupplier journey.

| Field | Type | Default | Description |
|---|---|---|---|
| `marketData` | `CancelLeaveSupplierMarketInputType` | `null` |  |
| `number` | `NonEmptyID` |  | The ID of the LeaveSupplier process to cancel. |
| `reason` | `String` |  | The reason for the cancellation. |

## `CancelLeaveSupplierMarketInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `voidField` | `String` | `null` | Input types cannot be without fields. And because no market cancellation input type is defined, we must have a void field. |

## `CancelOnSiteJobsAppointmentInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `alignRequestStatus` | `OnSiteJobsAlignRequestStatus` | `AUTO` | Whether to automatically update the request status to match the appointment if no active appointments remain. Example: Cancelling the last active appointment on a request will also cancel the request. |
| `appointmentId` | `UUID!` |  | The ID of the appointment. |
| `cancellationCategory` | `OnSiteJobsAppointmentCancellationCategory` | `null` | The cancellation reason for this appointment. |

## `CancelOnSiteJobsRequestInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `requestId` | `UUID!` |  | The UUID of the OnSite Jobs request to cancel. |

## `CancelPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The account number. |
| `paymentId` | `ID!` |  | The ID of the payment to cancel. |
| `reason` | `String` |  | Reason for cancelling the payment. |

## `CancelRepaymentRequestInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `requestId` | `String!` |  | The id of the request to be cancelled. |

## `CancelSmartFlexOnboardingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard to cancel. |

## `CancelledPaymentDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PaymentUUIDOnlyActionIntentInput!` |  | The payment action intent containing Kraken-assigned UUID that identifies this payment. |
| `cancelledAt` | `DateTime!` |  | The timezone aware datetime when the payment was cancelled. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment entered the reported state. |

## `CardDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `cardType` | `CardType!` |  | What kind this card is. |
| `expiryMonth` | `String` |  | The month this card is due to expire. |
| `expiryYear` | `String` |  | The year this card is due to expire. |
| `fingerprint` | `String` |  | The unique digital identifier of this card. |
| `lastFourDigits` | `String!` |  | The last four digits of the card. |
| `network` | `CardPaymentNetwork!` |  | What network processes the transactions made by this card. |
| `walletType` | `String` |  | If this card is a wallet, specify the type. |

## `ChangeContractGroupCompositionInput`

Input type for changing the composition of a contract group.

| Field | Type | Default | Description |
|---|---|---|---|
| `contractGroupIdentifier` | `UUID!` |  | The unique identifier of the contract group to update. |
| `contractIdentifiersToAdd` | `[NonEmptyString!]!` | `[]` | Contract identifiers to add as members of the group. Each membership starts now and lasts until the group ends, or indefinitely if the group has no end date. |
| `contractIdentifiersToRemove` | `[NonEmptyString!]!` | `[]` | Contract identifiers to remove from membership of the group. |
| `membershipsToAdd` | `[MembershipInput!]!` | `[]` | Memberships to add with explicit start dates and optional exclusive end dates. An omitted end date defaults to the group's end date, or no end date for an open-ended group. Each contract may appear only once across both addition lists. |
| `membershipsToEnd` | `[MembershipEndInput!]!` | `[]` | Memberships to end at explicit exclusive end dates. Each contract may appear only once across this list and contractIdentifiersToRemove. |

## `CharacteristicOverride`

Override for a product characteristic.

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The code of the characteristic to override. |
| `values` | `JSONString!` |  | Override the characteristic with a list of values. |

## `CharacteristicOverrideConfigurationInput`

Input type for the CharacteristicOverrideConfigurationTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `overrides` | `[CharacteristicOverrideInputType!]!` |  | List of characteristic overrides. |

## `CharacteristicOverrideInputType`

Input type for overriding a product characteristic.

| Field | Type | Default | Description |
|---|---|---|---|
| `characteristicCode` | `NonEmptyString!` |  | The code of the characteristic to override. |
| `overrideValue` | `JSONString!` |  | Override the characteristic with a list of values. |
| `productCode` | `String` |  | Optional product code. If specified, the override applies only to this product. |

## `CharacteristicValueInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `characteristicCode` | `String!` |  | The characteristic code. |
| `value` | `String!` |  | The value for the characteristic. |

## `ChargedBackPaymentDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PaymentActionIntentOneOfInput!` |  | The payment action intent details that identify the target for this payment. |
| `amount` | `Int!` |  | The payment amount in the minor unit of currency. |
| `chargebackDescription` | `String` |  | Any further information about why the payment has been charged back. |
| `chargebackReason` | `String!` |  | The reason for the payment being charged back. |
| `chargedBackAt` | `DateTime!` |  | The timezone aware datetime when the payment was charged back. |
| `customerReference` | `String` |  | The description of the payment, as shown to the customer. |
| `paymentDate` | `Date!` |  | The date when the payment was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payment. |
| `reference` | `String!` |  | The reference used to uniquely identify this payment. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment entered the reported state. |

## `CheckCreditRiskInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountId` | `Int!` |  | The account ID for which the credit risk is being checked. |
| `accountUserId` | `Int!` |  | The account user ID for which the credit risk is being checked. |

## `ClickedInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `ipAddress` | `String` |  | The IP address of the device that clicked the link. |
| `url` | `String!` |  | The URL that was clicked. |
| `userAgent` | `String` |  | The browser or client user agent string. |

## `CloseDCAProceedingInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `agency` | `String!` |  | The DCA agency owning the proceeding. |
| `billingDocumentUuid` | `UUID` |  | The UUID of the billing document whose proceeding should be closed. |
| `campaign` | `String` |  | The campaign for the proceeding. |
| `ledgerNumber` | `String` |  | The ledger identifier. |
| `notifyDca` | `Boolean` |  | Whether to send a notification to the DCA. |
| `stopReason` | `String!` |  | The reason for stopping. |
| `stoppedDate` | `Date!` |  | The date where dca proceeding stopped. |

## `CloseInkConversationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `closeReason` | `ConversationClosedReasonChoices!` |  | The reason for closing the conversation. |
| `conversationRelayId` | `ID!` |  | The relay id of the conversation to close. |

## `CloseInkLiveChaConversationtInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The number of the Kraken account that the conversation is from. Required for Account User authorization. |
| `liveChatConversationRelayId` | `ID!` |  | The relay id of the live chat conversation. |

## `CollateralRequiredInput`

Input type for CollateralRequiredTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `Int!` |  | Amount set up as collateral as condition for account creation. |
| `collateralType` | `SettableCollateralType` |  | The kind of collateral that satisfies the requirement. Naming one sets the collateral up when the contract is actualized, and fixes the requirement: it cannot be varied afterwards. |
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `reason` | `CollateralRequiredReason!` |  | Reason for setting up required collateral. |
| `reasonDescription` | `String` |  | The reason spelled out. Required when the reason is OTHER, otherwise omit. |

## `CollectDepositInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `depositKey` | `String!` |  | The deposit agreement key (unique). |
| `idempotencyKey` | `String!` |  | The token used to identify this payment (unique). |
| `instructionId` | `String` |  | The ID of the payment instruction to use for this payment. |

## `CollectPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `amount` | `Int!` |  | The payment amount in minor currency units. |
| `collectionMethod` | `PaymentType` | `null` | The type of the payment instruction. |
| `description` | `String!` |  | The reason a payment is being collected, for internal audit purposes. |
| `idempotencyKey` | `String!` |  | A unique key to prevent duplicate payment collection. |
| `ledgerNumber` | `String` |  | The number of the ledger on which to collect the payment. |
| `paymentDate` | `Date!` |  | The date to attempt to take the payment. Cannot be a date in the past. Payment will be collected on the requested date or as soon as possible after that date. |
| `reason` | `CollectPaymentReasonChoices` |  | The structured reason for collecting the payment, recorded for audit and reporting purposes. Unlike the free-text description, this can be filtered on. |

## `CommenceDCAProceedingInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `agency` | `String!` |  | The agency. |
| `amount` | `Int` |  | Amount of debt. |
| `billingDocumentUuid` | `UUID` |  | The billing document UUID for the debt collection proceeding. |
| `campaign` | `String!` |  | The campaign. |
| `dateStarted` | `String!` |  | The date where commencement started. |
| `isWhiteLabel` | `Boolean!` |  | If the commencement is white label. |
| `ledgerNumber` | `String` |  | The ledger identifier. |
| `notes` | `String` |  | Notes for the commencement. |

## `CompleteApprovalInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `approvalUuid` | `UUID!` |  | The UUID of the approval to complete. |
| `approvedAt` | `DateTime` |  | The timestamp when the approval was approved. Must be null if rejected_at is provided. |
| `rejectedAt` | `DateTime` |  | The timestamp when the approval was rejected. Must be null if approved_at is provided. |

## `CompleteAuthFlowInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `continuationUri` | `String!` |  | The entire continuation URI returned by the vendor. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `CompleteReminderInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `completedById` | `Int` |  | The ID of the support user completing the reminder. |
| `reason` | `String` |  | Reason for completing the reminder. |
| `reminderId` | `Int!` |  | The ID of the reminder to complete. |

## `CompleteSmartFlexOnboardingStepInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `CompleteStandalonePaymentInput`

Input fields for completing a standalone payment.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `completionToken` | `String!` |  | The vendor's token used to complete the operation. |
| `idempotencyKey` | `String!` |  | The token used to identify this payment to ensure it is only processed once. |
| `ledgerNumber` | `String!` |  | The number of the specific ledger against which this payment should be applied. |
| `retrievalToken` | `String!` |  | The retrieval token for this standalone payment. |

## `ConfirmDoubleOptInInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `ipAddress` | `String` |  | The IP address of the customer confirming the double opt-in, if applicable. |
| `token` | `String!` |  | The token for the consent to be updated. |

## `ConfirmOnSiteJobsJobResolutionActionInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionKey` | `String!` |  | The key of the job resolution action to confirm. |
| `jobResolutionId` | `UUID!` |  | The UUID of the job resolution. |
| `note` | `String` |  | An optional note about how the action was done. |

## `ConsentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The code of the consent type. |
| `value` | `ConsentValue!` |  | The value to update the consent to. |

## `ConsentTypeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `campaign` | `String` |  | The campaign the consent was obtained through. Only recorded by updateAccountUserConsents. |
| `channel` | `ConsentEventChannel` |  | The route the customer used to give or confirm their consent. Only recorded by updateAccountUserConsents. |
| `consentTypeCode` | `String!` |  | The code of the consent type. |
| `ipAddress` | `String` |  | The IP address of the customer giving or confirming their consent. Only recorded by updateAccountUserConsents. |
| `source` | `ConsentEventSource` |  | The source of the consent event. |
| `value` | `ConsentValue` |  | The value to update the consent to. |

## `ConsumptionSplitInput`

Input for a time-of-use consumption split.

| Field | Type | Default | Description |
|---|---|---|---|
| `splitPercentage` | `Decimal!` |  | Percentage split for this TOU time slot. |
| `timeSlot` | `String!` |  | Specific time slot within the TOU scheme (e.g. PEAK, OFFPEAK, SHOULDER). |

## `ContactEmailInput`

Add, change or remove one of an account user's contact email addresses. Provide `newEmail` alone to add a new address; `currentEmail` with `newEmail` to change that address; or `currentEmail` with an empty `newEmail` to remove it.

| Field | Type | Default | Description |
|---|---|---|---|
| `currentEmail` | `String` |  | An existing contact email address to change or remove. Omit to add a new address. |
| `newEmail` | `String` |  | The contact email address to set. Provide an empty string together with `currentEmail` to remove that address. |

## `ContractFiltersInput`

Input type for filtering contracts by party or subject.

| Field | Type | Default | Description |
|---|---|---|---|
| `party` | `PartyInput` |  | Filter contracts by party (the entity that signed the contract). Provide either an account number or business ID. |
| `subject` | `NonEmptyString` |  | Filter contracts by subject (the account impacted by the contract). Provide the account number. |

## `ContractMetaDataInput`

Input type for the ContractMetaDataTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `metadata` | `JSONString!` |  | The additional metadata of the contract. |

## `ContractNoteInput`

Input for capturing a note alongside a contract mutation.

| Field | Type | Default | Description |
|---|---|---|---|
| `note` | `String` |  | Optional free-text note (max 1,000 characters). |
| `reasonSlug` | `NonEmptyString!` |  | The slug of the reason for this note. |

## `ContractReferencesInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountContractIdentifier` | `String` |  | Identifier of the account contract this journey's account is subject to. |
| `businessContractIdentifier` | `String` |  | Identifier of the business contract this journey's account is subject to. |

## `ContractedVolumeConfigurationInput`

Input type for the ContractedVolumeConfigurationType.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `periods` | `[ContractedVolumePeriodInput]` |  | The periods for the contracted volume configuration. |

## `ContractedVolumeConfigurationTraitInput`

Input type for the ContractedVolumeTrait.

| Field | Type | Default | Description |
|---|---|---|---|
| `periods` | `[ContractedVolumePeriodInput]` |  | The periods for the contracted volume configuration. |

## `ContractedVolumePeriodInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `characteristics` | `GenericScalar` |  | The market-supply-characteristic scope, as a code-to-value map. |
| `marketName` | `String` |  | The market name the contracted volume applies to. |
| `maximum` | `Decimal` |  | Optional upper bound around the value (e.g. a tolerance cap). |
| `measurementPeriod` | `ContractedVolumeMeasurementPeriod!` |  | The measurement cadence of the quantity. |
| `minimum` | `Decimal` |  | Optional lower bound around the value (e.g. a take-or-pay floor). |
| `purpose` | `ContractedVolumePurpose!` |  | The role of the quantity. |
| `unit` | `String` |  | The unit for the commodity provided by the contracted volume. |
| `validFrom` | `DateTime` |  | When the contracted volume is valid from. |
| `validTo` | `DateTime` |  | When the contracted volume is valid to. |
| `value` | `Decimal` |  | The decimal value of the quantity provided by the contracted volume. |

## `ConversionStatusEventDataInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `String` |  | Optional detail shown on the opportunity timeline. |
| `name` | `String!` |  | Label for the conversion milestone. |
| `status` | `String!` |  | Status of the conversion milestone. |

## `CorrectExpiredContractEndDateInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `NonEmptyString!` |  | The unique identifier of the expired contract to correct. |
| `validToDate` | `IndustryMidnightAlignedDateField!` |  | The corrected end date. Like the contract's `validTo`, it is exclusive: the contract applies up to, but not including, this date. It must not be in the future, and must be after the contract's start date and the start of its current version. |

## `CorrectivePeriodInput`

Input type for the CorrectivePeriod term.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `marketConfigs` | `[CorrectivePeriodMarketConfigInput]!` |  | Per-market corrective period configurations. |

## `CorrectivePeriodMarketConfigInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `length` | `Int!` |  | The length of the corrective period window. |
| `lengthUnit` | `String!` |  | The unit of time for the corrective period length. |
| `marketName` | `String!` |  | The market this corrective period configuration applies to. |
| `supplyPointIds` | `[BigInt]` |  | Supply point IDs this config applies to. Omit or pass null to apply to all supply points in this market. |

## `CreateAPICallInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `apiExceptionId` | `Int` |  | The ID of the associated API exception, if any. |
| `context` | `JSONString` |  | Any optional useful context involved in the API call. |
| `correlationId` | `String!` |  | The correlation id header from the HTTP request. |
| `inputData` | `JSONString` |  | The input data provided to the API, if any. |
| `operationName` | `String!` |  | The name of the operation associated with this call. |
| `response` | `JSONString!` |  | The response returned by the API. |

## `CreateAPIExceptionEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `apiExceptionId` | `Int` |  | The ID of the associated API exception, if any. |
| `category` | `String!` |  | The event category. |
| `context` | `JSONString` |  | Any optional useful context involved in the event. |
| `description` | `String!` |  | Any useful event description. |
| `eventType` | `String!` |  | The event type. |

## `CreateAPIExceptionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID` |  | The account number associated with the exception, if available. |
| `assignedUserId` | `Int` |  | The ID of the user assigned to handle this exception.If no user is provided, no user will be assigned to the exception. |
| `category` | `APIExceptionCategories` | `UNKNOWN` | Category associated with this exception. Uses the default category if not provided. |
| `channel` | `String!` |  | The API client channel where the exception was triggered from. |
| `context` | `JSONString` |  | Contextual information about the exception, if any. |
| `customerContact` | `String` |  | The customer contact associated with the exception, if available. |
| `externalIdentifier` | `String!` |  | External identifier mapping an entity on the client's database. |
| `keyDate` | `Date` |  | The key date associated with the exception, if available. |
| `operationsTeamId` | `Int` |  | The ID of an operations team to handle this exception. If no team is provided, no team will be assigned to the exception. |
| `priority` | `APIExceptionPriority` | `null` | The priority. Defaults to LOW if not provided. |
| `resolutionStatus` | `APIExceptionResolutionStatus` | `null` | The resolution status. Defaults to UNASSIGNED if not provided. |
| `resolutionType` | `APIExceptionResolutionType` | `null` | The resolution type. Defaults to UNASSIGNED if not provided. |
| `supplyPointIdentifier` | `String` |  | The supply point identifier associated with the exception, if available. |
| `tags` | `[APIExceptionTags]` |  | Tags associated with this exception if any. |
| `userId` | `Int` |  | The user ID associated with the exception, if available. |

## `CreateAPIExceptionNoteInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `apiExceptionId` | `ID!` |  | The ID of the associated API exception. |
| `body` | `String!` |  | The body of the note. |

## `CreateAccountChargeInput`

The input type for the account charge.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `displayNote` | `String` |  | Optional short note about account charge for customer display. |
| `grossAmountDetails` | `MoneyInput` |  | The gross amount of the charge to be added. Exactly one of `grossAmount` and `grossAmountDetails` must be provided. |
| `metadata` | `JSONString` |  | Any extra data that will be associated with account charge. |
| `note` | `String` |  | Optional short note about account charge for internal use. |
| `reason` | `String!` |  | The reason why the charge is added to the account. This should be a valid charge reason code. |

## `CreateAccountFileAttachmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |
| `category` | `Category!` |  |  |
| `filename` | `String!` |  |  |

## `CreateAccountManualHoldInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to place a manual billing hold on. |
| `reasonCode` | `String!` |  | The code of an active manual hold reason. |
| `validFrom` | `DateTime` |  | The start of the hold validity period. Defaults to the current time if not provided. |
| `validTo` | `DateTime!` |  | The end of the hold validity period. |

## `CreateAccountNoteInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `isPinned` | `Boolean!` |  | Pin the note to account. |
| `note` | `String!` |  | The note to add. |
| `unpinAt` | `DateTime` |  | When to unpin the note from the account. |

## `CreateAccountPaymentScheduleInput`

Input type for updating the payment schedule on a ledger. Requires an `account_number`, `ledger_number` and at least one of `payment_day` or `payment_amount` to be provided. `trigger` and `amount_strategy` should be provided when updating the payment amount of a variable payment schedule.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Number of the account for which to update the schedule. |
| `amountStrategy` | `AmountStrategy` |  | How the payment value is determined. |
| `ledgerNumber` | `String!` |  | Number of the ledger associated with the current payment schedule. |
| `paymentAmount` | `Int` |  | The new fixed payment amount. |
| `paymentDay` | `Int` |  | The new day of the month at which to take payment; ranges from 1 to 28. |
| `trigger` | `ScheduleTrigger` |  | When a payment is due. |

## `CreateAccountReminderInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `content` | `String!` |  | Reminder content. |
| `dueAt` | `DateTime!` |  | When the reminder is due. |
| `reminderType` | `AccountReminderTypes!` |  | The reminder type. |

## `CreateAddressData`

| Field | Type | Default | Description |
|---|---|---|---|
| `addressExtraInfo` | `String` |  | The extra infomation of the address like building clarifier. |
| `block` | `String` |  | Block. |
| `city` | `String` |  | City. |
| `cityCode` | `String` |  | The municipality city code. |
| `country` | `String` |  | Country. |
| `door` | `String` |  | Door. |
| `floor` | `String` |  | Floor. |
| `gate` | `String` |  | Gate. |
| `postcode` | `String` |  | Postcode. |
| `provinceCode` | `String` |  | The first numbers of the province code. |
| `stair` | `String` |  | Stair. |
| `streetName` | `String` |  | Street name. |
| `streetNumber` | `String` |  | Street number. |
| `streetType` | `String` |  | Street type. |

## `CreateAffiliateLinkInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `contactEmail` | `String!` |  | The contact email for the link. |
| `contactName` | `String!` |  | The contact name for the link. |
| `isBusiness` | `Boolean` |  | Is this link for business customers. |
| `organisationId` | `ID` |  | The organisation for whom to create the affiliate link for. Deprecated in favour of organisationNumber. |
| `organisationNumber` | `String` |  | The number of the organisation for whom to create the affiliate link for. Preferred over organisationId; either one must be provided. |
| `subdomain` | `String!` |  | Will be validated as follows: - should be at least two characters - should only contain (letters, numbers, and Hyphen) - should not contain bad words - should not contain any of the reserved words including: affiliates, api, business, click, consul, developer, friends, kraken, mail, sendgrid, tech, webhooks, www, www2 |

## `CreateAffiliateOrganisationInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `allowAlternativePaymentMethods` | `Boolean` |  | Is this partner allowed to specify payment methods other than Direct Debit in the import csv or API. |
| `canRegisterBusinessMeterPoints` | `Boolean` |  | Are meter point registrations limited for profile classes 1 and 2 for registrations from csv or API. |
| `canRegisterCustomersWithoutEmailAddress` | `Boolean` |  | Allow registration requests with customers without an email address. |
| `canRegisterPortfolioAccounts` | `Boolean` |  | Allow registration requests with exiting account user emails to add to the portfolio belonging to the account user. |
| `canRenewTariffs` | `Boolean` |  | Allow performing tariff renewals via API. |
| `canUseIvrSupportApi` | `Boolean` |  | Allow this partner access to the IVR support API (modify their own IVR handling through third party 'IVR Flow Editor'). |
| `contactEmail` | `String` |  | The primary contact email for the organisation. |
| `defaultAccountType` | `AccountTypeChoices!` |  | Default Account Type. |
| `isFieldSalesOnlyProduct` | `Boolean` |  | Restrict to field-sales-only products? This is only allowed for the 'field-sales' and 'events' sales channels. |
| `name` | `String!` |  | The name of the organisation that is going to be created. |
| `salesChannelCode` | `String` |  | Sales Channel Code. |
| `skipMeterPointAddressValidation` | `Boolean` |  | Allow this partner to skip validation that ensures all meter points belong to the same address. |

## `CreateAffiliateSessionInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `ipAddress` | `String` |  | The IP Address of the user. |
| `linkId` | `ID!` |  | The affiliate link for whom to create the session for. |
| `queryParams` | `JSONString` |  | Additional query parameters to attach to this session. |
| `quoteShareId` | `ID` |  | The quote share that led to this session. |
| `userAgent` | `String` |  | The HTTP user agent. |

## `CreateAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | A code that uniquely identifies the account. |
| `agreedAt` | `DateTime!` |  | The date and time when the agreement was made. |
| `params` | `GenericScalar` |  | A dictionary of additional parameters for the agreement. |
| `productCode` | `String!` |  | A code that uniquely identifies the product. |
| `rescissionDeadlineAt` | `DateTime` |  | The deadline date and time for rescinding the agreement. |
| `supplyPointExternalIdentifier` | `String!` |  | The external identifier of the supply point. |
| `validFrom` | `DateTime!` |  | The start date of the agreement. |
| `validTo` | `DateTime` |  | The end date of the agreement (exclusive). |

## `CreateAgreementRolloverInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Identification of the account that is requesting the agreement rollover. |
| `currentAgreementId` | `ID!` |  | Identification of the agreement that is being rolled over. |
| `expectedSendDate` | `Date` |  | The expected date when the agreement rollover will be executed.If not provided, will calculate it taking into account the valid to date of the agreement. |
| `params` | `GenericScalar` |  | A JSON object containing additional parameters for the agreement rollover. Ensure it's properly encoded. |
| `renewProductCode` | `String!` |  | The product code for the new agreement. |
| `rolloverDate` | `Date` |  | If the agreement is open-ended, will terminate the agreement on this date. |
| `suppressComms` | `Boolean` | `false` | Suppress Agreement Rollover communications. |
| `tags` | `[String]` |  | List of comma-separated tags to be added to the rollover. |

## `CreateBillingAddress`

| Field | Type | Default | Description |
|---|---|---|---|
| `addressLine1` | `String` |  | Billing address 1. |
| `addressLine2` | `String` |  | Billing address 2. |
| `addressLine3` | `String` |  | Billing address 3. |
| `city` | `String` |  | Billing address city. |
| `postcode` | `String` |  | Billing postcode. |

## `CreateBillingData`

| Field | Type | Default | Description |
|---|---|---|---|
| `addressLine1` | `String` |  | Billing address 1. |
| `addressLine2` | `String` |  | Billing address 2. |
| `addressLine3` | `String` |  | Billing address 3. |
| `city` | `String` |  | Billing address city. |
| `email` | `String` |  | Billing email. |
| `fullName` | `String` |  | Billing full name. |
| `iban` | `String` |  | Account holder iban. |
| `nif` | `String` |  | Billing NIF. |
| `postcode` | `String` |  | Billing postcode. |

## `CreateBillingDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String` |  | Billing email. |
| `fullName` | `String` |  | Billing full name. |
| `iban` | `String` |  | Account holder iban. |
| `nif` | `String` |  | Billing NIF. |

## `CreateBusinessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `businessBillingAddress` | `RichAddressInput` | `null` | The billing address for the business. |
| `businessDetails` | `[BusinessDetailInput]` |  | Additional details for the business. |
| `businessLegalAddress` | `RichAddressInput` | `null` | The legal address for the business. |
| `businessName` | `String!` |  | The business' name. |
| `businessNumber` | `String!` |  | The business' number. |
| `businessSectors` | `[BusinessSectorString!]` |  | The list of sectors the business operates in. |
| `businessType` | `BusinessTypeOptions!` |  | The company type of a business account. |

## `CreateCampaignItemsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `campaignId` | `String!` |  | The campaign ID. |
| `campaignItems` | `[CampaignItemInput]!` |  | The items to add. |

## `CreateCollectionProcessEventInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `data` | `JSONString` |  | Additional data about the event (e.g., error details, reactivation reason). |
| `eventType` | `CollectionProcessEventTypeEnum!` |  | The type of event that occurred. |
| `number` | `String!` |  | The Collection Process Record Number. |
| `occurredAt` | `DateTime` |  | When the event actually occurred. If not provided, uses current time. |

## `CreateContractGroupInput`

Input type for creating a contract group.

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `NonEmptyString` |  | Optional identifier supplied by the caller. Must be unique across contract groups and at most 255 characters. Creating a group with an identifier that already exists is rejected. |
| `groupType` | `String!` |  | The type of the contract group. |
| `managingParty` | `ManagingPartyInput` |  | The managing party for the contract group. |
| `memberships` | `[MembershipInput!]!` | `[]` | Memberships of the contract group. |
| `name` | `String` |  | Optional human-readable name for the contract group. Non-unique. Must be at least 1 character and at most 255 characters. |
| `traits` | `[OneOfTraitInput!]!` | `[]` | The contract group's traits. |
| `validFrom` | `IndustryMidnightAlignedDateField!` |  | The date from which the contract group is valid. |
| `validTo` | `IndustryMidnightAlignedDateField` |  | The date until which the contract group is valid. Leave null for open-ended groups. |

## `CreateContractGroupVersionInput`

Input type for creating a new version of a contract group.

| Field | Type | Default | Description |
|---|---|---|---|
| `contractGroupIdentifier` | `UUID!` |  | The unique identifier of the contract group to update. |
| `traits` | `[OneOfTraitInput!]!` | `[]` | The traits for the new contract group version. |
| `validFrom` | `IndustryMidnightAlignedDateField!` |  | The date from which the new version applies. |
| `validTo` | `IndustryMidnightAlignedDateField` |  | The date until which the new version applies. Leave null for an open-ended version. |

## `CreateContractInput`

Input type for creating a contract.

| Field | Type | Default | Description |
|---|---|---|---|
| `party` | `PartyInput!` |  | The party for the contract. |
| `sale` | `SalesDetailsInput!` |  | The sale metadata associated with the contract. |
| `signedAtDate` | `IndustryMidnightAlignedDateField!` |  | Date when the contract was signed. |
| `subject` | `[NonEmptyString!]` |  | The accounts impacted by this contract, supplied as a list of account numbers. This field is only applicable when the party is a business. |
| `terms` | `[OneOfTermInput!]!` |  | The terms of the contract. |
| `title` | `NonEmptyString` |  | Title of the contract. |
| `validFromDate` | `IndustryMidnightAlignedDateField!` |  | Date from which the contract is valid. |
| `validToDate` | `IndustryMidnightAlignedDateField` |  | Date until which the contract is valid. Leave null for open-ended contracts. |

## `CreateContributionAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `activeFrom` | `DateTime!` |  | The start datetime of the agreement. |
| `activeTo` | `DateTime` |  | The end datetime of the agreement, if any. |
| `amount` | `Int!` |  | The amount contributed per interval. Note, this is in the smallest domination that the currency supports. e.g. Pence, Cents, Yen, etc. |
| `interval` | `Interval!` |  | The frequency of contributions. |
| `schemeCode` | `String!` |  | The code of the scheme to contribute to. |

## `CreateCreditTransferPermissionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `sourceLedgerNumber` | `String!` |  | Source ledger number. |
| `targetLedgerNumber` | `String!` |  | Target ledger number. |

## `CreateCustomerFeedbackInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the affected account. |
| `accountUserId` | `Int` |  | The id of the affected user. |
| `accountUserNumber` | `String` |  | The number of the affected user. |
| `feedbackSource` | `String!` |  | The source of the feedback. |
| `inkConversationId` | `Int` |  | The id of the ink conversation that triggered this feedback request. |
| `lastContactedSupportUserId` | `Int` |  | The id of the support user who last contacted the customer. |
| `voiceCallId` | `Int` |  | The id of the voice call (new call system) that triggered this feedback request. |

## `CreateDepositAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number for which to create a deposit agreement. |
| `depositKey` | `String!` |  | The unique key for the deposit agreement being created. |
| `reason` | `String!` |  | The reason for creating the deposit agreement. |

## `CreateDraftLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `industryClassificationCodes` | `[String!]` |  | The industry classification codes for the legal entity. |
| `legalAddress` | `RichAddressInput` |  | The legal address of the legal entity. |
| `legalEntityType` | `LegalEntityTypeOptions` |  | The type of legal entity. |
| `name` | `String!` |  | The name of the legal entity. |
| `primaryRegistrationNumber` | `String` |  | The registration number deemed as primary for the legal entity. |
| `primaryTaxIdentifierNumber` | `String` |  | The tax identifier number deemed as primary for the legal entity. |
| `secondaryRegistrationNumber` | `String` |  | The registration number deemed as secondary for the legal entity. |
| `secondaryTaxIdentifierNumber` | `String` |  | The tax identifier number deemed as secondary for the legal entity. |
| `tradingName` | `String` |  | The trading name of the legal entity. |

## `CreateEnergyAccountInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `affiliateSessionId` | `String` |  | Affiliate session id. |
| `billingInfo` | `CreateBillingData!` |  | Account details. |
| `dateOfBirth` | `Date` |  | Birth date. |
| `electricitySupplyPoint` | `SupplyPoint` | `null` | The electricity supply point data. |
| `email` | `String!` |  | Account email. |
| `firstFamilyName` | `String!` |  | Spanish first family name. |
| `gasSupplyPoint` | `SupplyPoint` | `null` | The gas supply point data. |
| `gettingInTouch` | `Boolean` |  | Whether to receive promotional mail. |
| `givenName` | `String!` |  | Birth name. |
| `mobile` | `String!` |  | Account mobile phone number. |
| `nif` | `String!` |  | Customer's national ID number. |
| `propertyInfo` | `CreateAddressData!` |  | Property address Data. |
| `referralCode` | `String` |  | Referral code the signing-up customer might have. |
| `salesChannel` | `String` |  | Sales channel. |
| `salesSubchannel` | `String` |  | Sales subchannel. |
| `secondFamilyName` | `String` |  | Spanish second family name. |
| `urn` | `String` |  | Unique reference number. |

## `CreateExternalAccountEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the account that the event should be created for. |
| `category` | `ExternalAccountEventCategory!` |  | The category of the event. |
| `content` | `[ExternalAccountEventContent]!` |  | An array of content data associated with the event. |
| `description` | `String` |  | A human-readable description of the event. |
| `occurredAt` | `DateTime` |  | The time the event occurred. |
| `subcategory` | `ExternalAccountEventSubCategory` |  | The subcategory of the event. |

## `CreateExternalAccountUserEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `ExternalAccountEventCategory!` |  | The category of the event. |
| `content` | `[ExternalAccountEventContent]!` |  | An array of content data associated with the event. |
| `description` | `String` |  | A human-readable description of the event. |
| `occurredAt` | `DateTime` |  | The time the event occurred. |
| `subcategory` | `ExternalAccountEventSubCategory` |  | The subcategory of the event. |
| `userId` | `String!` |  | The user that the event should be created for. |

## `CreateExternalMessageEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `additionalVendorData` | `JSONString` |  | Optional JSON object for vendor-specific data that doesn't fit the structured event data fields. Stored separately from the structured fields. |
| `clickedEventData` | `ClickedInput` |  | Event data for CLICKED events. |
| `deferredEventData` | `DeferredInput` |  | Event data for DEFERRED events. |
| `deliveryFailedEventData` | `DeliveryFailedInput` |  | Event data for DELIVERY_FAILED events. |
| `eventType` | `MessageEventType!` |  | The type of message event. |
| `occurredAt` | `DateTime!` |  | The date and time this event occurred. |
| `openedEventData` | `OpenedInput` |  | Event data for OPENED events. |
| `vendor` | `String!` |  | The name of the external messaging vendor. |
| `vendorMessageId` | `String!` |  | The unique ID of the message in the external vendor's system. This must match a previously created external message. |

## `CreateExternalMessageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number of the account to link this message to. |
| `emailContent` | `EmailContentInput` |  | Content specific for emails. Exactly one of emailContent or smsContent must be provided. |
| `sentAt` | `DateTime!` |  | The date and time this message was sent. |
| `smsContent` | `SMSContentInput` |  | Content specific for SMS messages. Exactly one of emailContent or smsContent must be provided. |
| `vendor` | `String!` |  | The name of the external messaging vendor that sent this message (for example, 'SENDGRID'). |
| `vendorMessageId` | `String!` |  | The unique ID of the message in the external vendor's system. |

## `CreateExternalReferralInput`

Required information for creating a referral between an account in Kraken and a party held in an external system.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the account of the party held in Kraken. |
| `externalReference` | `String!` |  | The identifier of the other party in the external system. |
| `krakenParty` | `ReferralParty!` |  | Whether the party held in Kraken is the referrer or the referee. |
| `params` | `ExternalReferralParamsInput` |  | Client-specific parameters of the referral. |
| `referralCode` | `String` |  | The referral code used to make the referral, if one was used (for auditing purposes). |
| `referralSchemeCode` | `String!` |  | The code of an active external referral scheme for the account's brand and account type. |

## `CreateGoodsQuoteInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `clientParams` | `JSONString` |  | A JSON object containing client parameters to store on the quote. |
| `marketParams` | `JSONString` |  | A JSON object containing market parameters to store on the quote. |
| `productsToQuote` | `[ProductToQuoteInput]!` |  | Products to get a quote for. |

## `CreateGoodsQuoteWithoutAccountInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `clientParams` | `JSONString` |  | A JSON object containing client parameters to store on the quote. |
| `customerProfile` | `CustomerProfileInput!` |  | Customer profile. |
| `marketParams` | `JSONString` |  | A JSON object containing market parameters to store on the quote. |
| `productsToQuote` | `[ProductToQuoteInput]!` |  | Products to get a quote for. |

## `CreateHistoricalCallsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `calls` | `[HistoricalCallInput!]!` |  | The list of historical calls to create. |

## `CreateInboundCallInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `callerIdentificationRestrictions` | `CallerIdentificationRestrictionsInput` |  | Restrictions used to narrow the accounts suggested for the caller. These are supplied by the upstream IVR flow, which knows contextual information about the call (for example, which brand's phone number was dialled). |
| `fromPhoneNumber` | `String!` |  | The phone number that the call is from. |
| `toPhoneNumber` | `String!` |  | The phone number that the call is to. |
| `vendor` | `VoiceVendor!` |  | The Voice vendor managing the call. |
| `vendorCallId` | `String!` |  | The ID of the call in the vendor's system. |

## `CreateInkInboundMessageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The number of the Kraken account that the message was from. |
| `channel` | `InkCommunicationChannel!` |  | The channel type the posted message should be treated as in Ink. It is used to determine how the message should be processed and what channel-specific features are available for this message. |
| `messageHeaders` | `JSONString` |  | An optional parameter where we can pass the generic message headers if it has one Email channel tries to get the value `conversation-relay-id` from this parameter |
| `messageId` | `String!` |  | An arbitrary, unique ID for this message. This must be unique for each message that is supplied using the same organisation; collisions between messages provided by different organisations are tolerated. Stored as vendor_id. |
| `newMessage` | `InkMessageInput!` |  | The message to ingest. |
| `occurredAt` | `DateTime` |  | When the message occurred in the system of origin. |
| `vendor` | `String` |  | An optional vendor value to denote which system it originated from. If no vendor is passed, we will get the default generic vendor from the setting called INK_DEFAULT_GENERIC_MESSAGE_API_VENDOR. |

## `CreateInkLiveChatMessageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the Kraken account that the message was from. |
| `messageId` | `String!` |  | An arbitrary, unique ID for this message. Used in combination with vendor to guarantee uniqueness of the message in Ink. Stored as vendor_id. |
| `newMessage` | `InkMessageInput!` |  | The message to ingest. |
| `occurredAt` | `DateTime` |  | When the message occurred in the system of origin. |
| `vendor` | `String` |  | An optional value that is used in conjunction with message_id to guarantee uniqueness of a message in Ink. It is usually name of the system the message originated from. If not supplied, Ink provides a default system value. |

## `CreateInternalCompanyInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `legalAddress` | `RichAddressInput` |  | The legal address of the internal company. |
| `name` | `String!` |  | The name of the internal company. |
| `primaryRegistrationNumber` | `String` |  | The registration number deemed as primary for the internal company. |
| `primaryTaxIdentifierNumber` | `String` |  | The tax identifier number deemed as primary for the internal company. |
| `secondaryRegistrationNumber` | `String` |  | The registration number deemed as secondary for the internal company. |

## `CreateJoinSupplierSecurityDepositsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountDeposit` | `SecurityDepositInput` |  | The account level security deposit input data. |
| `processNumber` | `ID!` |  | The process number of the join supplier process. |
| `supplyPointDeposits` | `[SupplyPointSecurityDepositInput!]` |  | List of per supply point security deposit input data. |

## `CreateKnowledgeDatabaseArticleFromTextInput`

Input fields for creating a Knowledge Database article from text.

| Field | Type | Default | Description |
|---|---|---|---|
| `articleType` | `ArticleType!` |  | The content type of the article to create. |
| `audience` | `ArticleAudience!` |  | Whether the article is for internal or external consumption. |
| `brandCodes` | `[String!]` |  | The codes of the brands to associate with the article. |
| `domainCodes` | `[String!]` |  | The codes of the domains to associate with the article. |
| `tags` | `[String!]` |  | Any metadata tags to attach to the article. |
| `text` | `String!` |  | The body text of the article. |
| `title` | `String!` |  | The title of the article. |

## `CreateLeadInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` | `null` | Account number's external identifier. |
| `businessNumber` | `String` |  | The number of the business the lead belongs to, if known. |
| `extraDetailsItems` | `[ExtraDetailsItem]` |  | The extra details for the lead. |
| `leadContacts` | `[LeadContactDetailsInput]!` |  | A list of contact details for the lead. |
| `leadType` | `LeadTypeChoices` | `null` | The type of lead to create. It must be one of the available lead types and can't be changed after the lead is created. It's required when more than one lead type is available; when only one is, the lead gets that type. |

## `CreateLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `industryClassificationCodes` | `[String!]` |  | The industry classification codes for the legal entity. |
| `legalAddress` | `RichAddressInput!` |  | The legal address of the legal entity. |
| `legalEntityType` | `LegalEntityTypeOptions!` |  | The type of legal entity. |
| `name` | `String!` |  | The name of the legal entity. |
| `primaryRegistrationNumber` | `String` |  | The registration number deemed as primary for the legal entity. |
| `primaryTaxIdentifierNumber` | `String` |  | The tax identifier number deemed as primary for the legal entity. |
| `secondaryRegistrationNumber` | `String` |  | The registration number deemed as secondary for the legal entity. |
| `secondaryTaxIdentifierNumber` | `String` |  | The tax identifier number deemed as secondary for the legal entity. |
| `tradingName` | `String` |  | The trading name of the legal entity. |

## `CreateOfferGroupForProductSwitchInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the account whose supply point is switching product. |
| `marketName` | `String!` |  | The market of the supply point. Supply point identifiers can repeat across markets, so both are needed to find it. |
| `supplyPointIdentifier` | `ID!` |  | The market identifier of the supply point to get offers for. |

## `CreateOfferGroupForQuotingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `offerValidFrom` | `DateTime` |  | Validity start of the created offers. Defaults to the offer's creation moment. |
| `offerValidTo` | `DateTime` |  | Validity end (expiry) of the created offers. Defaults to `offer_valid_from` plus the configured offer validity period. |
| `productOfferings` | `[OfferingForQuotingInput]!` |  | List of Offerings. |

## `CreateOnSiteJobsRequestInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The Kraken account to associate with the request. |
| `assets` | `[OnSiteJobsAssetInput!]!` |  | Request related assets. |
| `comment` | `String` |  | Comment for the request. |
| `customFields` | `JSONString` |  | Custom fields for the external reason. |
| `externalReason` | `String` |  | External reason for the request. |
| `externalReference` | `String` |  | External reference for the request. |
| `isEmergency` | `Boolean` | `false` | Is emergency. |
| `overrideRequestCheckWarnings` | `Boolean` | `false` | Ignore any warnings raised by the request checks. |
| `propertyId` | `BigInt` |  | The Kraken property to associate with the request. |
| `reporter` | `ReporterInput` | `null` | Request reporter. |
| `runRequestChecks` | `Boolean` | `true` | Run validation checks before creating the request. Cannot be false when using AccountUser authentication. |
| `status` | `OnSiteJobsRequestStatus` | `PENDING` | Request status. This value may be overridden to APPROVAL_PENDING if the reason or emergency requires approval. |
| `supplyPointIdentifierToMarketNameMapping` | `[SupplyPointIdentifierToMarketNameMappingInput!]` |  | Supply point external identifier to market name mappings to associate with the request. If this is provided, `supply_point_internal_ids` cannot be provided. |
| `supplyPointInternalIds` | `[Int!]` |  | List of internal IDs of supply points to associate with the request. If this is provided, `supply_point_identifier_to_market_name_mapping` cannot be provided. |

## `CreateOpportunityFileAttachmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `OpportunityAttachmentCategory!` |  | The category of the file being created. |
| `opportunityNumber` | `String` |  | The unique number of the opportunity. |
| `s3Key` | `String!` |  | S3 key for the file attachment. |

## `CreateOpportunityForLeadInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `address` | `RichAddressInput` |  | The address for the opportunity. |
| `assignedToAffiliateNumber` | `String` | `null` | The number of the affiliate organisation the opportunity is assigned to. |
| `assignedToTeamIdentifier` | `String` |  | The identifier of the team to assign the opportunity to. |
| `assignedToUserIdentifier` | `String` |  | The identifier of the user to assign the opportunity to. |
| `extraDetailsItems` | `[_CreateOpportunityExtraDetailsItem]` |  | The extra details for the opportunity. |
| `funnelCode` | `String` |  | The code of the funnel. |
| `leadNumber` | `String!` |  | The number of the lead. |
| `notes` | `String!` |  | Notes about the opportunity. |
| `productOfferingIdentifier` | `String` |  | The ID of the product offering. |
| `salesChannel` | `String` |  | The sales channel of the opportunity. |
| `supplyPoints` | `[LeadSupplyPoint]` |  | Supply points for the opportunity. |
| `useSameAddressAsBilling` | `Boolean` | `false` | Whether to use the same address for billing. |

## `CreateOrUpdateLoyaltyCardInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountUserId` | `String` |  | The id of the account user. |
| `number` | `String` |  | The number of the loyalty card. |
| `scheme` | `String` |  | The scheme of the loyalty card. |

## `CreateOrUpdateProductPricesInput`

Prices to create for a product, one entry per rate group and validity period.

| Field | Type | Default | Description |
|---|---|---|---|
| `prices` | `[ProductPriceInput!]!` |  | The prices to create. |
| `product` | `String!` |  | The product code. |

## `CreateOrUpdateTimeSeriesEntriesInput`

All information provided in order to create or update time series entries associated with an existing time series.

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `NonEmptyString!` |  | The time series code. |
| `entries` | `[TimeSeriesEntryInput!]!` |  | The time series entries. |
| `productCode` | `NonEmptyString` |  | The product code associated to the time series. |
| `version` | `Int` |  | The version of the time series. Defaults to the latest active version. |

## `CreateOrganisationFileUploadInput`

Input fields to register an organisation file after it has been uploaded.

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `String!` |  | The category of the file. Allowed values are configured for the client. |
| `s3Key` | `String!` |  | S3 key returned when the upload URL was generated. |

## `CreatePartnerUserInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String!` |  | The partner user's email address. |
| `familyName` | `String!` |  | The partner user's family name. |
| `givenName` | `String!` |  | The partner user's given name. |
| `partnerTeamNumber` | `String!` |  | The number of the partner team to assign the new user to. |
| `roleCode` | `String!` |  | The code of the role to grant to the new partner user. |

## `CreatePaymentActionIntentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `idempotencyKey` | `String!` |  | The unique string used to identify this intent to ensure it is only processed once. |
| `targetIdentifier` | `String!` |  | The unique identifier for the target the payment should be associated with. |
| `targetType` | `PaymentActionIntentTargetType!` |  | The type of target the payment should be associated with. |

## `CreatePaymentMethodActionIntentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `idempotencyKey` | `String!` |  | The unique string used to identify this intent to ensure it is only processed once. |
| `owners` | `[PaymentMethodOwnerInput]` |  | The owners of the financial account the payment method represents. |
| `targetIdentifier` | `String!` |  | The unique identifier for the target the payment method should be associated with. |
| `targetType` | `PaymentMethodActionIntentTargetType!` |  | The type of target the payment method should be associated with. |

## `CreatePortfolioInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `brandCode` | `String` |  | The brand to associate with this portfolio, if not provided the default brand will be used. |
| `collectiveBilling` | `Boolean` | `false` | Whether collective bills should be issued for the portfolio's accounts. The default value is False. |
| `collectivePayments` | `Boolean` | `false` | Whether collective payments will be used for the portfolio's bills. The default value is False. |
| `operationsTeamId` | `ID` |  | The ID of the operations team to associate with this portfolio.If no team is provided, no team will be assigned to the portfolio. |

## `CreatePortfolioUserRoleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountUserId` | `ID!` |  | The user to associate with the portfolio. |
| `portfolioId` | `ID!` |  | The portfolio to associate the user with. |
| `role` | `RoleString` | `null` | The role to assign to the user. If not provided the default role will be used. |

## `CreatePostEventsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `events` | `[PostEventInput]!` |  | List of post events to create. |

## `CreateProductInput`

Input type for creating a product.

| Field | Type | Default | Description |
|---|---|---|---|
| `availabilityStatus` | `ProductAvailability!` |  | The product availability status. |
| `availableFrom` | `DateTime!` |  | The date the product is available from. |
| `availableTo` | `DateTime` |  | The date the product is available to. |
| `brandCode` | `NonEmptyString!` |  | The brand code. |
| `characteristicOverrides` | `[CharacteristicOverride!]` |  | Overrides for product characteristics. |
| `code` | `NonEmptyString!` |  | The product code. |
| `description` | `String!` |  | The product description. |
| `displayName` | `NonEmptyString!` |  | The product description. |
| `endsAt` | `DateTime` |  | The date the product ends. |
| `fullName` | `NonEmptyString!` |  | The product title. |
| `isHidden` | `Boolean!` |  | Whether the product is hidden. |
| `marketName` | `NonEmptyString!` |  | The name of the market the product belongs to. |
| `notes` | `String!` |  | The product notes. |
| `params` | `JSONString` |  | The product parameters. |
| `specificationCode` | `String` |  | The product specification code. |
| `tags` | `[String!]!` |  | Tags associated with the product. |
| `term` | `Int` |  | The product term in months. |
| `termsAndConditionsTypes` | `[String!]!` |  | A list of terms and conditions specified by codes to associate with the product. |
| `termsContractType` | `String!` |  | The product contract type. |

## `CreatePurchaseInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `clientParams` | `JSONString` |  | A JSON object containing client parameters to store on the purchase. |
| `marketParams` | `JSONString` |  | A JSON object containing client parameters to store on the purchase. |
| `saleItems` | `[ProductToPurchaseInput]!` |  | Products being purchased. |

## `CreateQuoteForAccountInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `asOf` | `Date!` |  | Date as of when the quote is applicable. |
| `identifiers` | `[String]!` |  | List of supply point identifiers to be quoted. |

## `CreateQuoteForProductsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `products` | `[ProductInput]!` |  | The list of products to create a quote for. |

## `CreateQuoteInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountType` | `AccountTypeChoices!` |  | The type of account. |
| `affiliateSessionId` | `ID` |  | The affiliate session ID for the quote. |
| `agreementId` | `ID` |  | The agreement ID for the quote. To be used if we are requoting for an existing supply point. |
| `brand` | `String` | `"OCTOPUS_ENERGY_SPAIN"` | The market brand code. |
| `date` | `Date!` |  | The date when product must be available. |
| `identifier` | `ID!` |  | The identifier for the quote (CUPS / Annual consumption ). |
| `isHidden` | `Boolean!` |  | Get products based on its hidden attribute. |
| `marketName` | `MarketName!` |  | The market name. |

## `CreateReferralInput`

Required information for creating a referral

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number for the referred account. |
| `reference` | `String!` |  | A referral code, e.g. grey-badger-47. |

## `CreateReminderInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number. |
| `assigneeId` | `ID` |  | The id of the user responsible for completing the reminder. |
| `assigneeTeamId` | `ID` |  | The id of the team responsible for completing the reminder. |
| `assigneeTeamName` | `String` |  | The name of the team responsible for completing the reminder. |
| `assigneeUsername` | `String` |  | The username of the user responsible for completing the reminder. |
| `businessId` | `Int` |  | The business ID. |
| `content` | `String!` |  | Reminder content. |
| `dueAt` | `DateTime` |  | When the reminder is due. |
| `params` | `JSONString` |  | Additional parameters for the reminder type. |
| `reminderTypeName` | `String!` |  | The reminder type name. |
| `reopenInkConversation` | `Boolean` |  | Reopen ink conversation. |

## `CreateRetentionOfferGroupInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementRolloverNumber` | `String!` |  | Number of the agreement rollover to create a retention offer group for. |

## `CreateScheduledTransactionsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `action` | `String!` |  | Whether the scheduled transaction is a 'CHARGE' or a 'CREDIT'. |
| `ancillaryData` | `JSONString` | `"{}"` | Additional data that will be consumed and associated with the scheduled transaction. |
| `displayNote` | `String` | `""` | Optional short note about the scheduled transaction for customer display. |
| `grossAmount` | `Int!` |  | The gross amount of the scheduled transaction. |
| `idempotencyKey` | `String!` |  | Unique identifier for the scheduled transaction. |
| `internalNote` | `String` | `""` | Optional short note about the scheduled transaction for internal use. |
| `ledgerNumber` | `String!` |  | The number of the ledger the scheduled transaction is for. |
| `metadata` | `JSONString` | `"{}"` | Any extra data that will be associated with scheduled transaction. |
| `netAmount` | `Int!` |  | The net amount of the scheduled transaction. |
| `postedAfter` | `DateTime!` |  | The schedule on which the scheduled transaction will be posted. |
| `reason` | `String!` |  | The reason why the scheduled transaction is added to the account. Based on the input this should be a valid charge or a valid credit reason code. |
| `taxAmount` | `Int!` |  | The tax amount of the scheduled transaction. |
| `taxRate` | `Decimal!` |  | The tax rate of the scheduled transaction. |

## `CreateShellAccountInput`

Input fields for creating a shell account.

| Field | Type | Default | Description |
|---|---|---|---|
| `billingAddressLine1` | `String` |  | First line of the billing address. |
| `billingAddressLine2` | `String` |  | Second line of the billing address. |
| `billingAddressLine3` | `String` |  | Third line of the billing address. |
| `billingAddressLine4` | `String` |  | Fourth line of the billing address. |
| `billingAddressLine5` | `String` |  | Fifth line of the billing address. |
| `billingName` | `String` |  | The name to use for billing purposes. |
| `billingPeriodDay` | `Int` |  | Day to fixed bill on if billing_period_length set. |
| `billingPeriodLength` | `String` |  | For fixed billing accounts only, the length of their billing period. Can be MONTHLY or QUARTERLY. |
| `billingPeriodMonth` | `Int` |  | Month to start billing from if billing_period_length set to QUARTERLY or the multiplier is > 1. |
| `billingPeriodMultiplier` | `Int` |  | For fixed billing accounts only, the number the period length is to be multiplied by to get the total period length, i.e. for billing every second month, select 2 combined with a billing period length MONTHLY. Can't be > 1 for quarterly billing. |
| `billingPostcode` | `String` |  | The billing address postcode. |
| `billingRichAddress` | `String` |  | This must be a string-ified version of the JSON representation of RichAddressInput type. |
| `brand` | `String` |  | The brand to associate the account with. |
| `businessType` | `String` |  | The type of business for business accounts. |
| `clientMutationId` | `String` |  | A unique identifier for the client performing the mutation. |
| `companyName` | `String` |  | The name of the company for business accounts. |
| `companyNumber` | `String` |  | The company registration number for business accounts. |
| `dateOfBirth` | `Date` |  | The user's date of birth. |
| `email` | `String!` |  | The user's email address. |
| `familyName` | `String!` |  | The user's family (last) name. |
| `givenName` | `String!` |  | The user's given (first) name. |
| `isBusinessAccount` | `Boolean` |  | Whether this is a business account. |
| `landline` | `String` |  | The user's landline phone number. |
| `mobile` | `String` |  | The user's mobile phone number. |
| `password` | `String` |  | The password for the new account user. |
| `passwordUpdateToken` | `String` |  | Token required to set a password during account creation. |
| `portfolioNumber` | `String` |  | The portfolio number to associate the account with. |
| `taxNumber` | `String` |  | The tax number for the business account. |
| `urn` | `String` |  | Unique reference number from a 3rd party enrolment. |

## `CreateSolarWalletRelationshipType`

| Field | Type | Default | Description |
|---|---|---|---|
| `sourceAccountNumber` | `String` |  | Source account number of the solar wallet ledger. |
| `targetAccountNumber` | `String` |  | Target account number of the electricity ledger. |
| `validFrom` | `DateTime!` |  | Datetime when the solar wallet credit sharing ledger begins. |
| `validTo` | `DateTime` |  | Datetime when the solar wallet credit sharing ledger ends. |

## `CreateTimeSeriesPricesInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `NonEmptyString!` |  | The time series code. |
| `entries` | `[TimeSeriesEntryInput!]!` |  | The time series entries. |
| `productCode` | `NonEmptyString` |  | The product code associated to the time series. |
| `version` | `Int` |  | The version of the time series. Defaults to the latest active version. |

## `CreditCheckMetadataInput`

Metadata about the credit check: agency, type, timing, and identifiers.

| Field | Type | Default | Description |
|---|---|---|---|
| `checkId` | `UUID!` |  | Unique identifier for this credit check, used for idempotency. |
| `checkType` | `CreditCheckType!` |  | Whether this was a soft or hard check. |
| `checkedAt` | `DateTime!` |  | Timestamp at which the credit check was performed (timezone-aware). |
| `creditRequestReason` | `CreditCheckRequestReason` |  | Why this check was requested, if known. |
| `externalReference` | `String` |  | Optional reference linking this check to the Kraken process that requested it, such as a join supplier process number. |
| `vendor` | `CreditCheckAgency!` |  | The agency that returned this outcome. |

## `CreditCheckOutcomeDataInput`

Decision and risk classification returned by the agency.

| Field | Type | Default | Description |
|---|---|---|---|
| `checkResults` | `[CreditCheckResultInput!]` |  | Optional per-sub-check results returned by the agency. |
| `decision` | `CreditCheckDecisionState!` |  | The agency's decision for this check. |
| `reason` | `String` |  | Optional reason or explanation accompanying the decision. |
| `riskBracket` | `CreditCheckRiskBracket!` |  | The risk band this outcome falls into. |

## `CreditCheckRawPayloadInput`

Optional raw request and response payloads for audit purposes.

| Field | Type | Default | Description |
|---|---|---|---|
| `rawRequest` | `String` |  | Raw request payload sent to the credit reference agency. |
| `rawResponse` | `String` |  | Raw response payload received from the credit reference agency. |

## `CreditCheckResultInput`

Result of an individual sub-check returned by the agency.

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `String!` |  | Identifier for the sub-check (e.g. risk_list, delinquent_debt). |
| `value` | `JSONString!` |  | The sub-check result payload as a valid JSON string. |

## `CreditScoresInput`

Optional numeric scores returned by the agency.

| Field | Type | Default | Description |
|---|---|---|---|
| `creditScore` | `Decimal` |  | Numeric credit score returned by the agency. |
| `probabilityOfDefault` | `Decimal` |  | Probability of default as a rate between 0 and 1. |
| `riskScore` | `Decimal` |  | Numeric risk score returned by the agency. |

## `CupsValidationToContractInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `electricityCups` | `String!` |  | The electricity cups to validate. |
| `electricityProductId` | `ID!` |  | The electricity product id to validate. |
| `gasCups` | `String` |  | The gas cups to validate. |
| `gasProductId` | `ID` |  | The gas product id to validate. |

## `CustomerDetailsInput`

Details about the customer.

| Field | Type | Default | Description |
|---|---|---|---|
| `contactEmail` | `String` |  | A contact email address for the account user. Unlike the `email` field, it does not have to be unique: the same address can belong to several account users. |
| `dateOfBirth` | `Date` |  | The customer's date of birth. |
| `email` | `String` |  | Account email. |
| `familyName` | `String!` |  | Family name. |
| `givenName` | `String!` |  | Given name. |
| `label` | `String` |  | A free text field to help identifying the customer (e.g. for a job title). |
| `landline` | `String` |  | Account landline number. |
| `mobile` | `String` |  | Account mobile phone number. |
| `preferences` | `UpdateAccountUserCommsPreferencesInput` | `null` | The customer's communication preferences. |
| `pronouns` | `String` |  | The customer's pronouns. |
| `title` | `String` |  | The customer's title. |

## `CustomerFeedbackInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |
| `answer` | `String` |  |  |
| `feedbackId` | `Int!` |  |  |
| `formId` | `Int!` |  |  |
| `issueResolved` | `Boolean!` |  |  |

## `CustomerProfileInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `addressLine1` | `String!` |  | Line 1 of customer's address. |
| `addressLine2` | `String` |  | Line 2 of customer's address. |
| `addressLine3` | `String` |  | Line 3 of customer's address. |
| `addressLine4` | `String` |  | Line 4 of customer's address. |
| `addressLine5` | `String` |  | Line 5 of customer's address. |
| `email` | `String!` |  | Customer's email. |
| `familyName` | `String!` |  | Customer's family name. |
| `givenName` | `String!` |  | Customer's given name. |
| `phoneNumber` | `String!` |  | Customer's phone number. |
| `postcode` | `String!` |  | Customer's postcode. |

## `DeAuthenticationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `deviceType` | `KrakenFlexDeviceTypes` | `null` | The most recently registered device of this type will be de-authenticated. |

## `DeauthenticateFlexDeviceInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String!` |  | Device ID. |

## `DeductLoyaltyPointsInput`

The input type for deducting Loyalty Points.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `accountUserId` | `String` |  | The related user id to deduct points from. The primary account user will have their points deducted if this isn't present. |
| `idempotencyKey` | `UUID` |  | A unique idempotency key for the deduction operation. |
| `note` | `String` |  | A note about the deduction. |
| `points` | `Int!` |  | The number of Loyalty Points to deduct. |
| `reasonCode` | `LoyaltyPointDeductionEntryReasonCode` |  | The reason code associated with the deduction. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `DeferredInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `attempt` | `Int` |  | The number of delivery attempts made so far. |
| `reason` | `String` |  | The reason for the deferral. |

## `DelayerDaysInput`

Input type for the PaysByDirectDebitTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `days` | `Int!` |  | Number of days to delay based on delay strategy. |
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `strategy` | `DelayerDaysStrategy!` |  | Defines the method for calculating the delay period. |

## `DeleteAccountReferenceInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number associated with the removed AccountReference. |
| `namespace` | `String!` |  | The namespace associated with the removed AccountReference. |

## `DeleteBoostChargeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |

## `DeleteKnowledgeDatabaseArticleInput`

Required information for deleting a Knowledge Database article.

| Field | Type | Default | Description |
|---|---|---|---|
| `articleId` | `Int!` |  | The ID of the article to delete. |

## `DeletePropertyDescendantsInput`

Input for deleting all descendants of a property in a hierarchy.

| Field | Type | Default | Description |
|---|---|---|---|
| `hierarchyName` | `String` | `"default"` | The name of the hierarchy. |
| `propertyId` | `ID!` |  | The ID of the property whose descendants should be deleted. |

## `DeletePushNotificationBindingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalProvider` | `NotifiableApplicationExternalProvider` |  | The provider that delivers push notifications for the application: `PINPOINT` for AWS Pinpoint / `FCM` for Firebase Cloud Messaging. Disambiguates apps that share a bundle ID and service but use different providers. Defaults to `PINPOINT` when omitted. |
| `token` | `String!` |  | Device push notification token. |

## `DeliveryFailedInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `isPermanent` | `Boolean` |  | Whether the failure is permanent. For example True for hard bounces or permanent SMS failures, False for soft bounces or temporary failures, null if unknown. |
| `reason` | `String` |  | The reason for the delivery failure. |
| `vendorErrorCode` | `String` |  | The vendor-specific error code (for example, SMTP '550' or Twilio '30006'). |

## `DepositAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number for the deposit agreement. |
| `depositKey` | `String!` |  | The key identifying the deposit agreement. |

## `DetachAgreementsFromContractsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementIds` | `[Int!]!` |  | IDs of the agreements to detach from all linked contracts. |

## `DetachSupplyPointFromEstimationGroupInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `supplyPointExternalId` | `String!` |  | Supply point external identifier. |
| `supplyPointPeriodStart` | `DateTime` | `null` | Datetime period start to look for supply point. |

## `DetailsInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace` | `String!` |  | Namespace of the detail. |
| `value` | `String` |  | Value of the detail. |

## `DeviceDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `auxDeviceVariantId` | `ID` |  | Auxiliary device variant id. |
| `deviceVariantId` | `ID` |  | Unique device variant id. |

## `DeviceRegistrationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `authentication` | `AuthenticationInput` |  | The authentication details required given the chosen provider. |
| `deviceDetails` | `DeviceDetailsInput` |  | The device type specific details required for registering a device. |
| `deviceType` | `KrakenFlexDeviceTypes!` |  | The device type to be registered - batteries, electric vehicles, heat pumps or thermostats. |
| `propertyId` | `Int!` |  | The ID of the property the device belongs to. |
| `provider` | `ProviderChoices!` |  | The provider used to authenticate the device. |

## `DoubleOptInInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The number of the account requesting the double opt-in. |
| `consentTypeCode` | `String!` |  | The consent type code to create a consent for. |
| `emailAddress` | `String` |  | The email address of the customer requesting the double opt-in. |
| `ipAddress` | `String!` |  | The IP address of the customer requesting the double opt-in. |
| `mobileNumber` | `String` |  | The mobile number of the customer requesting the double opt-in. |

## `DraftLegalEntityDetailsInput`

The details of a legal entity, to create a new draft one or to update an existing draft one.

| Field | Type | Default | Description |
|---|---|---|---|
| `industryClassificationCodes` | `[String]` |  | The industry classification (SIC) codes of the legal entity. |
| `legalAddress` | `RichAddressInput` |  | The legal address of the legal entity. |
| `legalEntityType` | `String` |  | The type of the legal entity, e.g. 'LTD' or 'SOLE_TRADER'. If omitted, an existing legal entity keeps its current type. |
| `name` | `String!` |  | The registered name of the legal entity. |
| `primaryTaxIdentifierNumber` | `String` |  | The primary tax identifier number of the legal entity. |
| `registrationNumber` | `String` |  | The primary registration number of the legal entity. |
| `secondaryRegistrationNumber` | `String` |  | The secondary registration number of the legal entity. |
| `secondaryTaxIdentifierNumber` | `String` |  | The secondary tax identifier number of the legal entity. |
| `tradingName` | `String!` |  | The name the legal entity trades under. |

## `EVChargerLeadZohoType`

| Field | Type | Default | Description |
|---|---|---|---|
| `chargerModel` | `String` |  | Charger model of the lead. |
| `email` | `String` |  | Email of the lead. |
| `extraCable` | `Boolean` |  | Extra cable of the lead. |
| `firstName` | `String` |  | First name of the lead. |
| `garage` | `String` |  | Garage of the lead. |
| `lastName` | `String` |  | Last name of the lead. |
| `phoneNumber` | `String` |  | Phone number of the lead. |
| `postcode` | `String` |  | Postcode of the lead. |
| `powerBalance` | `Boolean` |  | Power balance of the lead. |
| `triphasic` | `Boolean` |  | Triphasic of the lead. |

## `ElectricityFiltersInput`

Filter measurements by electricity parameters.

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String` |  | The identifier of the specific device associated to this reading. |
| `marketSupplyPointId` | `String` |  | The identifier of the market supply point associated to this reading. |
| `readingDirection` | `ReadingDirectionType` | `CONSUMPTION` | Reading direction is based on the utility generated or consumed by the customer. |
| `readingFrequencyType` | `ReadingFrequencyType` | `RAW_INTERVAL` | The frequency of the reading. |
| `readingQuality` | `ReadingQualityType` | `COMBINED` |  |
| `registerId` | `String` |  | The identifier of the register associated to this reading. |

## `ElectricityTerminationInput`

Input required to initiate a LeaveSupplier journey for the electricity market.

| Field | Type | Default | Description |
|---|---|---|---|
| `additionalInformation` | `String` |  | The declared additional information for the request. |
| `contactName` | `String` | `null` | The declared contact name for the request. |
| `contactTelephoneNumber` | `String!` |  | The contact phone number for the request. |
| `cutReason` | `CutReason!` |  | The declared reason for the request. |
| `desiredEffectiveDate` | `Date` |  | The requested last day of supply. |
| `desiredEffectiveDateType` | `RequestedDateType!` |  | The requested supply end date type for the leave supplier. |
| `supplyPointIdentifier` | `String!` |  | The market supply point identification number. |

## `EmailContentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bodyHtml` | `String` |  | An HTML email body. At least one of bodyTxt, bodyHtml or bodyHtmlFileReference must be provided. Cannot be provided together with bodyHtmlFileReference. |
| `bodyHtmlFileReference` | `String` |  | A reference to a pre-uploaded HTML email body, as returned in the processed event once the file has been virus scanned and sanitised. At least one of bodyTxt, bodyHtml or bodyHtmlFileReference must be provided. Cannot be provided together with bodyHtml. |
| `bodyTxt` | `String` |  | A plain text email body. At least one of bodyTxt, bodyHtml or bodyHtmlFileReference must be provided. |
| `fromEmail` | `String!` |  | Either the sender's email address or the sender's name and email address (for example, 'sender@example.com' or 'Sender Name <sender@example.com>'). |
| `replyToEmails` | `[String]` |  | List of reply-to email addresses (for example, 'reply@example.com'). |
| `subjectTxt` | `String!` |  | The email subject line. |
| `toEmail` | `String!` |  | The recipient email address (for example, 'user@example.com'). |

## `EndContributionAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `contributionAgreementId` | `ID!` |  | The ID of the Contribution Agreement to end. |
| `endAt` | `DateTime` |  | The future end datetime of the agreement. If not given, terminate now. |

## `EnqueueInboundCallInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `callId` | `ID!` |  | Identifier for the call to enqueue, as an integer or a UUID. |
| `enqueueAsCallback` | `Boolean` | `false` | Enqueue the call as a callback: the caller's place in the queue is held, the call ends, and we ring them back when an agent accepts. |
| `enqueueContext` | `String` |  | Optional free-text context about the call to surface to the next support user who picks it up (for example, a summary of the caller's intent). |
| `enqueuedByAiAgent` | `Boolean` | `false` | Whether the call is being enqueued by an AI agent. This field is used for internal monitoring only by the Kraken team and has no effect. |
| `inferLanguageAttribute` | `Boolean` | `true` | Whether to infer the preferred language of the calling account. |
| `inferOperationsGroupAttributes` | `Boolean` | `true` | Whether to infer the operations group attributes of the calling account. |
| `priority` | `Int` | `0` | The priority with which the call should be routed. A higher number corresponds to a higher routing priority. |
| `routingAttributes` | `[String!]` |  | List of routing attribute references to add to the call. For example, 'SKILL.ENERGY'. Each attribute should already have been created in Kraken. |
| `waitingBehaviourUrl` | `String` |  | A URL that defines the behaviour of the call when it is enqueued and the caller is waiting. If not set, audio configured in Kraken will be played to the caller. The URL must return a response that can be interpreted by the vendor handling the call. For example, if the call is handled by Twilio, TwiML supported by a <Conference> waitUrl must be returned. |

## `EnrollAccountInLoyaltyProgramInput`

The input type for enrolling an account in loyalty program.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to enroll. |
| `accountUserId` | `ID` |  | The account user id to enroll. |
| `membershipFields` | `[LoyaltyPointsMembershipFieldInput!]` |  | Values for the scheme's third-party membership fields, as returned by `loyaltyPointsMembershipFields`. Required for a scheme which has a partner, and not accepted for one which has none. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `EnrollmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The Kraken account number. |
| `bankDetails` | `BankDetailsInput` |  | Bank details for setting up a payment instruction as part of the enrollment. |
| `contractReferences` | `ContractReferencesInput` |  | Typed contract identifiers for contracts that this journey's account is subject to. |
| `idempotencyKey` | `String` |  | Optional idempotency key to prevent duplicate journey creation on retry. |
| `instructionDetails` | `InstructionDetailsInput` |  | Details of an externally created payment instruction to be recorded in Kraken. |
| `leaveSupplierNumber` | `String` |  | If this is a house move, the number of the leave supplier process associated with the move out. |
| `note` | `String` |  | Enrollment note. |
| `orderSubmittedAt` | `DateTime` |  | Optional datetime when the order was submitted. If not provided, the current time will be used. |
| `paymentSchedule` | `PaymentScheduleDetailsInput` |  | Details of the payment schedule(s) to be created as part of enrollment. |
| `paymentSlipDetails` | `PaymentSlipDetailsInput` |  | Payment slip details for setting up a payment instruction in the vendor's system as part of the enrollment. |
| `salesInfo` | `SalesInformationInput` |  | Sales info for this enrollment. |
| `securityDeposit` | `SecurityDepositInput` |  | Details of the security deposit to be created as part of enrollment. |
| `storedPaymentMethodDetailsReference` | `String` |  | UUID reference returned by the storeDirectDebitPaymentMethodDetails mutation. Used when bank details were pre-stored with the vendor before an account existed, e.g. during third-party SFTP enrolment. |

## `EntityReferenceInput`

Reference identifying a Kraken entity by its type and public identifier.

| Field | Type | Default | Description |
|---|---|---|---|
| `entityId` | `String!` |  | The entity's public identifier: the number of an account user, the displayable number of a business, the number of a lead, or an identity document number such as a tax code. |
| `entityType` | `CreditCheckEntityType!` |  | The kind of entity referenced. |

## `EscalateInkConversationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number that requested to escalate the conversation. |
| `conversationRelayId` | `ID!` |  | The relay id of the conversation to escalate to the team leader. |
| `note` | `String` |  | An optional note explaining why the customer is escalating the conversation. At most 2000 characters. |

## `ExtendAgreementPeriodInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | A code that uniquely identifies the account. |
| `agreementId` | `ID!` |  | A code that uniquely identifies the agreement. |
| `reason` | `String` |  | The reason for the change. |
| `validTo` | `Date!` |  | The end date of the agreement (exclusive). The agreement will end on midnight of this date, such that the previous day is the last day covered by this agreement. |

## `ExternalAccountEventContent`

A piece of content associated with an external account event.

| Field | Type | Default | Description |
|---|---|---|---|
| `contentType` | `ExternalAccountEventContentType!` |  | The content type of the content. |
| `description` | `String!` |  | A human-readable description of the content. |
| `value` | `String!` |  | The value of the content. |

## `ExternalReferralParamsInput`

Client-specific parameters of an external referral.

| Field | Type | Default | Description |
|---|---|---|---|
| `noData` | `Boolean` |  | Ignored. External referrals have no parameters in this Kraken. |

## `ExtraDetailInput`

Input for updating an extra detail field in a quote configuration. At least one of field_value or field_type must be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `fieldCode` | `String!` |  | The code of the extra detail field to update. |
| `fieldType` | `ExtraDetailFieldType!` |  | The type of the extra detail field. |
| `fieldValue` | `String!` |  | The value to set for the extra detail field. |

## `ExtraDetailsItem`

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `String!` |  | The key of the extra detail item to be added or modified. |
| `value` | `GenericScalar!` |  | The value of the extra detail item to be added or modified. |

## `FailedPaymentDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PaymentActionIntentOneOfInput!` |  | The payment action intent details that identify the target for this payment. |
| `amount` | `Int!` |  | The payment amount in the minor unit of currency. |
| `customerReference` | `String` |  | The description of the payment, as shown to the customer. |
| `failedAt` | `DateTime!` |  | The timezone aware datetime when the payment failed. |
| `failureDescription` | `String` |  | The customer-facing description of the failure. |
| `failureReason` | `FailureReason!` |  | The reason for the failure. |
| `paymentDate` | `Date!` |  | The date when the payment was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payment. |
| `reference` | `String!` |  | The reference used to uniquely identify this payment. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment entered the reported state. |
| `vendorFailureCode` | `String` |  | The code the payment provider specified. |

## `FailedPayoutDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PayoutActionIntentInput!` |  | The payout action intent details that identify the target for this payout. |
| `amount` | `Int!` |  | The payout amount in the minor unit of currency. |
| `customerReference` | `String!` |  | The description of the payout, as shown to the customer. |
| `failedAt` | `DateTime!` |  | The timezone aware datetime when the payout failed. |
| `failureDescription` | `String` |  | The customer-facing description of the failure. |
| `failureReason` | `PayoutFailureReason!` |  | The reason for the failure. |
| `paymentDate` | `Date!` |  | The date when the payout was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payout. |
| `paymentUuid` | `String` |  | If this payout is a refund, the Kraken-assigned UUID of the payment being refunded. |
| `reference` | `String!` |  | The reference used to uniquely identify this payout. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payout entered the reported state. |
| `vendorFailureCode` | `String` |  | The code the payment provider specified. |

## `FetchGeneratePaymentFingerprintInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `paymentInstructionId` | `Int!` |  | Payment instruction ID. |

## `FetchPreSignedLinkForOpportunityAttachmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `attachmentId` | `Int` | `null` | File attachment ID. |
| `opportunityNumber` | `String` | `null` | Opportunity number. |

## `FinancialAccountDetailsOneOfInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `achDirectDebit` | `ACHDirectDebitDetailsInput` |  | The ACH direct debit details of this payment method. |
| `acssDebit` | `ACSSDebitDetailsInput` |  | The Canadian pre-authorized debit details of this payment method. |
| `ausBecsDirectDebit` | `AusBECSDirectDebitDetailsInput` |  | The Australian BECS direct debit details of this payment method. |
| `bacsDirectDebit` | `BACSDirectDebitDetailsInput` |  | The BACS direct debit details of this payment method. |
| `betalingsservice` | `BetalingsserviceDetailsInput` |  | The Betalingsservice details of this payment method. |
| `bpay` | `BPAYDetailsInput` |  | The BPAY details of this payment method. |
| `card` | `CardDetailsInput` |  | The card details of this payment method. |
| `jpnDirectDebit` | `JPNDirectDebitDetailsInput` |  | The Japanese direct debit details of this payment method. |
| `nzlBecsDirectDebit` | `NzlBECSDirectDebitDetailsInput` |  | The New Zealand BECS direct debit details of this payment method. |
| `sepaDirectDebit` | `SEPADirectDebitDetailsInput` |  | The SEPA direct debit details of this payment method. |

## `FinancialParametersInput`

Optional financial parameters derived from the outcome.

| Field | Type | Default | Description |
|---|---|---|---|
| `advanceAmount` | `Int!` |  | Advance payment amount in minor currency units (e.g. pence). |
| `depositAmount` | `Int!` |  | Security deposit amount in minor currency units (e.g. pence). |

## `FlowEventDataInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `String` |  | A descriptive text about the flow event. |
| `flowId` | `String!` |  | The ID of the flow. |
| `name` | `String!` |  | The name of the flow event. It will be the label to show. |
| `status` | `String!` |  | The status of the flow. |

## `ForceReauthenticationInput`

The input type for repudiating previously issued Kraken Tokens and refresh tokens.

| Field | Type | Default | Description |
|---|---|---|---|
| `includeThirdParties` | `Boolean!` |  | Also force third-party applications you have authorized to use your account to reauthenticate. |

## `ForecastConsumptionEntryInput`

Input for partially updating a forecast consumption entry. Only provided fields will be updated; omitted fields remain unchanged. To clear consumption_split, pass an empty list.

| Field | Type | Default | Description |
|---|---|---|---|
| `consumptionSplit` | `[ConsumptionSplitInput]` |  | TOU split breakdown. Pass an empty list to clear, omit to keep existing. |
| `identifier` | `String!` |  | The unique identifier of the forecast consumption entry to update. |
| `touName` | `String` |  | Unique identifier of the time-of-use scheme for this entry. |
| `unit` | `String` |  | Unit of the consumption value. |
| `validFrom` | `DateTime` |  | Start of the period this entry covers. |
| `validTo` | `DateTime` |  | End of the period this entry covers. |
| `value` | `Decimal` |  | Forecast consumption value. |

## `FormSubmissionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |
| `content` | `JSONString!` |  | Form content. |
| `formType` | `FormType` | `null` | Form type. |

## `GasFiltersInput`

Filter measurements by gas parameters.

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String` |  | The identifier of the specific device associated to this reading. |
| `marketSupplyPointId` | `String` |  | The identifier of the market supply point associated to this reading. |
| `readingFrequencyType` | `ReadingFrequencyType` | `RAW_INTERVAL` | The frequency of the reading. |
| `registerId` | `String` |  | The identifier of the register associated to this reading. |

## `GasSelfReadingDocumentRecordInput`

A document supporting the self-reading, e.g. a photo of the meter.

| Field | Type | Default | Description |
|---|---|---|---|
| `date` | `Date!` |  | The date of the document. |
| `documentType` | `GasSelfReadingAttachedDocumentType!` |  | The kind of document being supplied. |
| `extraInfo` | `String` |  | Free text describing the document, at most 255 characters. |
| `url` | `String!` |  | Where the distributor can retrieve the document, at most 255 characters. |

## `GasSelfReadingSubmissionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `cups` | `String!` |  | The CUPS identifier for the supply point. |
| `documentRecords` | `[GasSelfReadingDocumentRecordInput]` |  | Documents supporting the reading, sent to the distributor, at most 10. |
| `extraInfo` | `String` |  | Optional additional information about the reading. |
| `readingDate` | `Date!` |  | Date when the reading was taken. |
| `readingValue` | `Decimal!` |  | The meter reading value. |

## `GasTerminationInput`

Input required to initiate a LeaveSupplier journey for the gas market.

| Field | Type | Default | Description |
|---|---|---|---|
| `additionalInformation` | `String` |  | The declared additional information for the request. |
| `contactTelephoneNumber` | `String!` |  | The contact phone number for the request. |
| `cutReason` | `CutReason!` |  | The declared reason for the request. |
| `desiredEffectiveDate` | `Date` |  | The requested last day of supply. |
| `desiredEffectiveDateType` | `RequestedDateType!` |  | The requested supply end date type for the leave supplier. |
| `desiredEffectiveTime` | `Time` | `null` | The requested suppy end time for the leave supplier. |
| `sourceType` | `Complainant` |  | The type of requester of the A144 suspension. Required for the SUSPENSION cut reason. |
| `supplyPointIdentifier` | `String!` |  | The market supply point identification number. |
| `typeOfPerson` | `PersonType` | `null` | The declared reason for the request. |

## `GenerateAffiliatesAudioRecordingPreSignedUrlInput`

Input fields to generate a pre-signed upload URL for an affiliates audio recording.

| Field | Type | Default | Description |
|---|---|---|---|
| `filename` | `String!` |  | The name of the file to be uploaded. |

## `GenerateExternalMessagingUploadUrlInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `filename` | `String!` |  | The name of the file to be uploaded. |

## `GenerateInkPresignedUrlInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `channel` | `InkCommunicationChannel!` |  | The channel of the contact. |
| `filename` | `String!` |  | The name of the file. |

## `GenerateLeadsFileAttachmentDownloadPreSignedUrlInput`

Input fields to generate a pre-signed download URL for a leads file attachment.

| Field | Type | Default | Description |
|---|---|---|---|
| `attachmentId` | `ID!` |  | The ID of the opportunity file attachment. |
| `opportunityNumber` | `String!` |  | The unique opportunity number to which the file attachment belongs. |

## `GenerateLeadsFileAttachmentPreSignedUrlInput`

Input fields to generate a pre-signed upload URL for a leads file attachment.

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `OpportunityAttachmentCategory!` |  | The category of the file. The list of allowed values is specified by the client. |
| `filename` | `String!` |  | The name of the file to be uploaded. |
| `opportunityNumber` | `String!` |  | The unique opportunity number to which the file is related. |

## `GenerateOrganisationFileUploadPreSignedUrlInput`

Input fields to generate a pre-signed upload URL for an organisation file.

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `String!` |  | The category of the file. Allowed values are configured for the client. |
| `filename` | `String!` |  | The name of the file to be uploaded. |

## `GetEmbeddedSecretForNewPaymentInstructionInput`

The input for getting the client secret for an embedded new card payment method form.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `instructionType` | `PaymentType!` |  | The type of the new payment instruction. |
| `ledgerNumber` | `String` |  | **WARNING: Will be mandatory in future versions** The number of the ledger. |

## `GetEmbeddedSecretForNewPaymentInstructionWithoutAccountInput`

The input for getting the client secret for an embedded new stored payment method form.

| Field | Type | Default | Description |
|---|---|---|---|
| `instructionType` | `PaymentType!` |  | The type of the new payment instruction. |

## `GetHostedUrlForNewPaymentInstructionInput`

The input needed for getting the external URL for setting up a payment instruction.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `instructionType` | `PaymentType!` |  | The type of the new payment instruction. |
| `ledgerNumber` | `String` |  | The ledger number. |
| `returnUrlCancel` | `String` |  | The URL to redirect the user to after the action was cancelled. |
| `returnUrlError` | `String` |  | The URL to redirect the user to after the action resulted in an error. |
| `returnUrlFailure` | `String` |  | The URL to redirect the user to after the action resulted in a failure. |
| `returnUrlSuccess` | `String` |  | The URL to redirect the user to after the action was completed successfuly. |

## `GetOrCreateRetentionRolloverAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementRolloverNumber` | `String!` |  | Number of the retention agreement rollover to get or create the agreement for. |

## `GrantUserAccessToBusinessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `businessId` | `ID!` |  | The ID of the business that will grant access. |
| `roleCode` | `String!` |  | The code of the role that will be granted. |
| `userNumber` | `String!` |  | The number of the user that will gain access. |

## `GuaranteeOfOriginConfigurationInput`

Input type for the GuaranteeOfOriginConfigurationTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `guaranteeOfOriginPercentageValue` | `Int` |  | The whole percentage, from 0 to 100, of the guarantee of origin. Takes precedence over 'guaranteeOfOriginPercentage'. |
| `isVariable` | `Boolean` |  | Whether the term is variable. |

## `HistoricalCallInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `direction` | `CallDirection!` |  | The direction of the call. |
| `duration` | `Int` |  | The duration of the call in seconds. |
| `fromPhoneNumber` | `String!` |  | The phone number the call was made from. |
| `groupNames` | `[String!]` |  | Names of call groups to associate with the call. |
| `id` | `UUID!` |  | UUID identifying the call, also used as an idempotency key. |
| `occurredAt` | `DateTime!` |  | The datetime the call occurred. |
| `tagNames` | `[String!]` |  | Names of call tags to associate with the call. |
| `terminationReason` | `CallTerminationReason` |  | The reason the call was terminated. Defaults to COMPLETED. |
| `toPhoneNumber` | `String!` |  | The phone number the call was made to. |
| `vendor` | `String!` |  | The telephony vendor or system the call originated from. |

## `HistoricalCallParticipantInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `callId` | `UUID!` |  | UUID identifying the call this participant belongs to. |
| `createdAt` | `DateTime!` |  | The datetime the participant was created. |
| `joinedAt` | `DateTime` |  | The datetime the participant joined the call. If omitted the participant is recorded as having not answered. |
| `leftAt` | `DateTime!` |  | The datetime the participant left the call. |
| `participantType` | `HistoricalCallParticipantTypeEnum!` |  | The type of participant. |
| `phoneNumber` | `String` |  | The phone number of the participant. Required for PHONE_NUMBER participants. |
| `vendorCallLegId` | `String!` |  | The call system's identifier for this call leg. Duplicate entries for the same vendor and call leg ID will be skipped. |
| `vendorUserId` | `String` |  | The call system's identifier for the agent. Required for SUPPORT_USER participants. |

## `HistoricalCallRecordingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `callId` | `UUID!` |  | UUID identifying the call this recording belongs to. |
| `duration` | `Int!` |  | The duration of the recording, in seconds. |
| `sourceS3Url` | `String!` |  | The S3 URL of the recording in the client's own S3 bucket. |
| `startedAt` | `DateTime!` |  | The datetime the recording started. |
| `vendorRecordingId` | `String` |  | The call system's identifier for this recording. Recommended, to prevent duplicate recordings being added for a given call if the same data is reimported. |

## `HistoricalCallTranscriptionFileInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `isRedacted` | `Boolean!` |  | Whether this file is the redacted version of the transcript. |
| `sourceS3Url` | `String!` |  | The S3 URL of the transcript file in the client's own S3 bucket. |

## `HistoricalCallTranscriptionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `files` | `[HistoricalCallTranscriptionFileInput!]!` |  | The transcript files. At least one is required, with at most one redacted and one unredacted file. |
| `recordingId` | `UUID!` |  | UUID identifying the recording this transcription belongs to. |
| `transcribedAt` | `DateTime!` |  | The datetime the transcription was produced. |
| `vendor` | `String!` |  | A label for the system that produced the transcription. Stored as given. |

## `ISO20022AmountInput`

A monetary amount expressed as an ISO 20022 structured value.

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `Decimal!` |  | The amount as a decimal string in the major unit of the currency (e.g. '3.14'). It must convert to a whole number of minor units. |
| `currency` | `String` |  | The ISO 4217 currency code of the amount (e.g. GBP). If omitted, the currency of this Kraken instance is used. If provided, it must match the currency of this Kraken instance. |

## `ImportTrancheRateInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `calculatedAt` | `DateTime!` |  | Date at which the rate was calculated. |
| `costOfEnergyReport` | `String` |  | S3 path to the document that breaks the tranche rate down into individual components (e.g. Cost of Energy report). |
| `marketName` | `TrancheMarketName!` |  | Market name for the tranche target. |
| `periodFrom` | `DateTime!` |  | Start of the period for which the rate was calculated. |
| `periodTo` | `DateTime!` |  | End of the period for which the rate was calculated. |
| `pricePerUnit` | `String!` |  | Price per unit (e.g. 5 pence per KWh). |
| `targetIdentifier` | `ID` |  | ID linked to the contract or contract group. |
| `targetType` | `TargetType` |  | Type of the target for the rate (e.g: BUSINESS_CONTRACT, CONTRACT_GROUP). |
| `unit` | `TrancheRateUnit!` |  | Unit by which the rate is paid by (e.g: pence/KWh or pence/MWh). The API will work out the minor unit of the local currency (.e.g: pence, cents, ...). |

## `IndexationOptionsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `escalationStartAt` | `DateTime` |  | The escalation start date for the product rate override configuration. |
| `indexCode` | `String` |  | The index code for the product rate override configuration. |

## `InitiateAgreementRescissionInput`

Required information for initiating an agreement rescission.

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementId` | `ID!` |  | The ID of the agreement to rescind. |
| `reason` | `String` |  | The reason for rescinding the agreement. |

## `InitiateHostedStandalonePaymentInput`

Input fields for initiating a hosted standalone payment. The amount should always be provided in the minor unit of currency (e.g., pence not pounds, cents not dollars, etc.). A standalone payment can be made against a specific ledger (e.g., a debt ledger) by providing the ledger number (or ledger id, please see deprecated fields).

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `amount` | `Int!` |  | The amount to be collected in the minor unit of currency. |
| `collectionMethod` | `CollectionMethod!` |  | The method by which the payment is being collected. |
| `description` | `String!` |  | A description of the purpose of the payment. |
| `ledgerNumber` | `String` |  | The number of the specific ledger against which this payment should be applied. |
| `returnUrlCancel` | `String` |  | The URL to redirect the user to after the action was cancelled. |
| `returnUrlError` | `String` |  | The URL to redirect the user to after the action resulted in an error. |
| `returnUrlExpired` | `String` |  | The URL to redirect the user to if the url is not longer valid. |
| `returnUrlFailure` | `String` |  | The URL to redirect the user to after the action resulted in a failure. |
| `returnUrlPending` | `String` |  | The URL to redirect the user to after the action was completed but the payment is still being processed. |
| `returnUrlSuccess` | `String` |  | The URL to redirect the user to after the action was completed successfuly. |

## `InitiateProductSwitchInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Identification of the account that requesting the product switch. |
| `offerIdentifier` | `ID` |  | Identifier of the Commercial Offer to accept. Provide either this or quotedProductId, not both. |
| `quotedProductId` | `ID` |  | ID of the selected quoted product, obtained from quoting that supply point. Provide either this or offerIdentifier, not both. |
| `suppressCommunications` | `Boolean` | `true` | Suppress Product Switch communications. |
| `switchDate` | `Date!` |  | The date at which the product switch becomes effective. |
| `userId` | `ID` |  | The user for whom to perform the update. This is only needed when using an Organisation role. |

## `InitiateStandalonePaymentInput`

Input fields for initiating a standalone payment. The amount should always be provided in the minor unit of currency (e.g., pence not pounds, cents not dollars, etc.). A standalone payment can be made against a specific ledger (e.g., a debt ledger) by providing the ledger number. Accounts have a default ledger that will be used if not provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `amount` | `Int!` |  | The amount to be collected in the minor unit of currency. |
| `collectionMethod` | `CollectionMethod` | `null` | The method by which the payment is being collected. |
| `description` | `String!` |  | A description of the purpose of the payment. |
| `isTelephoneInitiated` | `Boolean` |  | Whether the authorisation to initiate the payment was given over the phone. |
| `ledgerNumber` | `String` |  | The number of the specific ledger against which this payment should be applied. |
| `returnUrl` | `String` |  | The URL to return to after a redirect during the embedded flow. |

## `InitiatedPaymentDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PaymentUUIDOnlyActionIntentInput!` |  | The payment action intent containing Kraken-assigned UUID that identifies this payment. |
| `amount` | `Int!` |  | The payment amount in the minor unit of currency. |
| `customerReference` | `String` |  | The description of the payment, as shown to the customer. |
| `initiatedAt` | `DateTime!` |  | The timezone aware datetime when the payment was initiated with the vendor. |
| `paymentDate` | `Date!` |  | The date when the payment was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payment. |
| `reference` | `String!` |  | The reference used to uniquely identify this payment. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment entered the reported state. |

## `InitiatedPayoutDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PayoutActionIntentInput!` |  | The payout action intent details that identify the target for this payout. |
| `amount` | `Int!` |  | The payout amount in the minor unit of currency. |
| `customerReference` | `String!` |  | The description of the payout, as shown to the customer. |
| `initiatedAt` | `DateTime!` |  | The timezone aware datetime when the payout was initiated at the vendor. |
| `paymentDate` | `Date!` |  | The date when the payout was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payout. |
| `paymentUuid` | `String` |  | If this payout is a refund, the Kraken-assigned UUID of the payment being refunded. |
| `reference` | `String!` |  | The reference used to uniquely identify this payout. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payout entered the reported state. |

## `InkEmailMessageInput`

This type is used to create an email.

| Field | Type | Default | Description |
|---|---|---|---|
| `attachments` | `[InkGenericMessageAttachmentInput!]` |  | Message attachments. |
| `ccAddresses` | `[Email!]` |  | The carbon copy (cc) email addresses the message was sent to. |
| `fromAddress` | `Email!` |  | The email address the message was sent from. |
| `plainTextContent` | `String!` |  | The content of the message, as plain text. |
| `s3Bucket` | `String` |  | The S3 bucket in which the original email is stored. |
| `s3Key` | `String` |  | The S3 key of the original email. |
| `subject` | `String!` |  | The email subject/title. |
| `toAddresses` | `[Email!]!` |  | The email addresses the message was sent to. |

## `InkGenericMessageAttachmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `s3Bucket` | `String!` |  | The S3 bucket of the attachment. |
| `s3Key` | `String!` |  | The S3 key of the attachment. |

## `InkGenericMessageInput`

This type is used to create an generic message.

| Field | Type | Default | Description |
|---|---|---|---|
| `attachments` | `[InkGenericMessageAttachmentInput!]` |  | Message attachments. |
| `fromHandle` | `String!` |  | The identity the message was sent from. |
| `plainTextContent` | `String!` |  | The content of the message, as plain text. |
| `toHandle` | `String!` |  | The identity the message was sent to. |

## `InkLiveChatMessageInput`

This type is used to create a live chat message.

| Field | Type | Default | Description |
|---|---|---|---|
| `attachments` | `[InkGenericMessageAttachmentInput!]` |  | Message attachments. |
| `fromHandle` | `String!` |  | The identity the message was sent from. |
| `plainTextContent` | `String!` |  | The content of the message, as plain text. |

## `InkMessageInput`

An Ink message used as an input. This is intended to be morally equivalent to a tagged union; exactly one of the properties provided here is expected to be provided. At current, only a few channels are provided. This is intended to be a backwards-compatible extension point to allow other message input types to be added in the future.

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `InkEmailMessageInput` |  | Input for Email type messages. |
| `generic` | `InkGenericMessageInput` |  | Input for Generic type messages. |
| `liveChat` | `InkLiveChatMessageInput` |  | Input for Live Chat type messages. |
| `post` | `InkPostMessageInput` |  | Input for Post type messages. |

## `InkPostMessageInput`

This type is used to create an inbound post.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number that the letter was sent from. |
| `attachments` | `[InkGenericMessageAttachmentInput!]` |  | Message attachments. |
| `notes` | `String` |  | Notes on the letter. |
| `plainTextContent` | `String!` |  | The content of the message, as plain text. |

## `InkSendMessageInput`

A message that is to be sent. Exactly one of the properties is expected to be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `InkEmailMessageInput` |  | Input for email type message. |
| `whatsapp` | `InkSendWhatsAppMessageInput` |  | Input for WhatsApp type message. `replyToMessageRelayId` must be an inbound WhatsApp message. |

## `InkSendWhatsAppMessageInput`

A free-form WhatsApp message. It can only be sent as a reply to a message the customer sent, and only while WhatsApp's 24-hour customer service window for that customer is open.

| Field | Type | Default | Description |
|---|---|---|---|
| `plainTextContent` | `String!` |  | The content of the message, as plain text. It can be at most 4096 characters when the reply is sent on WhatsApp, and 1600 when it is sent on Twilio WhatsApp. Longer content is rejected with `KT-CT-7671`. |

## `InkStorylineAnalyzerResultInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `analyzerType` | `StorylineAnalyzerTypeChoices!` |  | The type of analyzer that produced this result. |
| `data` | `JSONString!` |  | The analyzer result data, structure depends on analyzer_type and schema_version. |
| `schemaVersion` | `String!` |  | The schema version of the analyzer result data (e.g., 'v1'). |

## `InkStorylineEntryInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `content` | `String!` |  | The content of the storyline entry. |
| `contentId` | `BigInt` |  | The optional related object ID of the entry. |
| `entryType` | `StorylineEntryTypes!` |  | The type of the storyline entry. |
| `isRootCause` | `Boolean` | `false` | Whether this entry is identified as the root cause of the issue. |
| `occurredAt` | `DateTime!` |  | The datetime when the storyline entry occurred. |
| `url` | `String` |  | Optional URL related to the storyline entry. |

## `InstalmentScheduleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `endDate` | `Date` |  | The date on which the instalment schedule will end. |
| `frequency` | `InstalmentPeriodEnum` | `MONTHLY` | The based unit of frequency at which payments are to be taken. |
| `frequencyMultiplier` | `Int` | `1` | The multiple of the frequency at which payment are taken; should be between 1 and 11. |
| `numberOfInstalments` | `Int` |  | The number of instalments the schedule should have. |
| `paymentDay` | `Int` | `1` | The day of the month/week at which to take payment; allowed values: -28 to 28 (excl. 0) for 'MONTHLY', -7 to 7 (excl. 0) for 'WEEKLY'. Negative values count backwards from the end of the month/week. |

## `InstigateLeaveSupplierForCollectionProcessInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `collectionProcessNumber` | `String!` |  | The collection process record number to instigate a leave supplier for. |
| `disconnectionAction` | `CollectionProcessDisconnectionAction` | `TERMINATE` | The disconnection action. Defaults to final termination. |
| `requestedSupplyEndDate` | `Date` |  | The requested last day of supply for the disconnection. Omit or pass null to request disconnection as soon as possible. |

## `InstructionDetailsInput`

Input type for instruction details that was created using the embedded process. This means it was set up in the vendor system, and we only need to store a representation of the instruction in Kraken, but not make any calls to the vendor. This method of instruction creation must always be used for creating card instructions.

| Field | Type | Default | Description |
|---|---|---|---|
| `instructionType` | `PaymentType!` |  | The type of the payment instruction. |
| `validFrom` | `DateTime!` |  | The datetime from which the instruction is vaild. |
| `vendorName` | `Vendor!` |  | The name of the vendor the payment instruction was set up with. |
| `vendorReference` | `String!` |  | The vendor's reference for this payment instruction. |

## `InvalidatePaymentInstructionInput`

Input for invalidating an arbitrary payment instruction.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number associated with the payment instruction. |
| `id` | `String!` |  | The id of the payment instruction to be invalidated. |

## `InvalidatePreSignedTokenInput`

Input type for the InvalidatePreSignedToken mutation.

| Field | Type | Default | Description |
|---|---|---|---|
| `token` | `String!` |  |  |

## `InvalidatePreSignedTokensForUserInput`

Input type for the InvalidatePreSignedTokensForUser mutation.

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String!` |  | The email address of the user whose tokens should be invalidated. |
| `scope` | `PreSignedTokenScope` | `null` | The scope of the token to invalidate. If this argument is not specified, all pre-signed tokens issued to the user are invalidated. |

## `InvalidateRefreshTokenInput`

Input type for the InvalidateRefreshToken mutation.

| Field | Type | Default | Description |
|---|---|---|---|
| `refreshToken` | `String!` |  |  |

## `InvalidateRefreshTokensForUserInput`

Input type for the InvalidateRefreshTokensForUser mutation.

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String!` |  | The email address of the user whose tokens should be invalidated. |

## `InverterPreferencesInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String!` |  | UUID of the device. |
| `isSolarCurtailmentEnabled` | `Boolean!` |  | Whether solar curtailment is enabled for this integrated inverter device. |

## `JPNDirectDebitDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `bankCode` | `String` |  | The code of the bank. |
| `bankName` | `String` |  | The name of the bank. |
| `branchCode` | `String` |  | The branch code of the bank account. |
| `lastFourDigits` | `String!` |  | The last four digits of the account number. |

## `JoinSupplierAcceptTermsAndConditionsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number of the join supplier process (e.g. A-12345678). |
| `joinSupplierProcessNumber` | `NonEmptyID` |  | The JoinSupplierProcess number. |

## `LatePaymentFeesInput`

Input type for the LatePaymentFeesTerm. This type is used to create or update late payment fees terms in contracts. If `percentage_fee` is provided, `percentage_interval_days` must also be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `flatFeeAmount` | `Int` |  | The flat fee amount for late payment. |
| `interestPolicyName` | `String` |  | The interest policy to use for late payment fee calculations. |
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `percentageFee` | `Decimal` |  | The percentage fee for late payment. |
| `percentageIntervalDays` | `Int` |  | The interval in days for the percentage fee (1=daily, 7=weekly, 30=monthly, 365=yearly). |

## `LeadBlockListValidationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `emailDomain` | `String` |  |  |
| `iban` | `String` |  |  |
| `nameKeyword` | `String` |  |  |

## `LeadByContactInfoSearchInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `searchIdentifier` | `String!` |  | A piece of contact information to search for the lead by (e.g., email, phone number, national ID, or business number). |

## `LeadContactDetailsFiltersInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `role` | `LeadContactRoles` | `null` | The role of the contact. |

## `LeadContactDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `consents` | `[ConsentTypeInput]` |  | Consents to be associated with this contact. |
| `contactAddress` | `RichAddressInput` |  | The address of the contact. |
| `email` | `String` |  | The email address of the contact. |
| `extraDetailItems` | `[ExtraDetailsItem]` |  | Extra details for the contact as key/value pairs. |
| `familyName` | `String` |  | The family name of the contact. |
| `givenName` | `String` |  | The given name of the contact. |
| `landlineNumber` | `String` |  | The landline phone number of the contact. |
| `nationalId` | `String` |  | The national ID. |
| `phoneNumber` | `String` |  | The mobile phone number of the contact. |
| `preferredLanguage` | `String` |  | The preferred language of the contact as an ISO code (e.g. 'es-es'). |
| `roles` | `[LeadContactRoles]` | `null` | The roles of the contact. An empty list is invalid; a new contact requires at least one role. |

## `LeadExistingLegalEntityInput`

An existing legal entity to link to a lead. Find it with the `legalEntitiesByName` query.

| Field | Type | Default | Description |
|---|---|---|---|
| `details` | `DraftLegalEntityDetailsInput` |  | Details to update the legal entity with before linking it. Only a draft legal entity can be updated: omit this to link an active one. |
| `id` | `ID!` |  | The ID of the legal entity. |

## `LeadPaymentDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bankDetails` | `BankDetailsInput!` |  | The bank account details to store. |
| `paymentCommsDeliveryPreference` | `PaymentCommsDeliveryPreferenceChoices` |  | The preferred delivery method for payment communications. |

## `LeadSupplyPoint`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The supply point ID. |
| `industryData` | `[SupplyPointIndustryDataInput!]` |  | Industry data for the supply point. Each code must be a field configured for the supply point's market. |
| `marketName` | `String!` |  | The product's market name. |

## `LeadSupplyPointFiltersInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `marketCodes` | `[SupplyPointMarketNameEnum]` |  | Supply points market codes to filter opportunities. |

## `LeadsQueryInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `freeText` | `String` | `null` | Free text field that will search against different identifiers of the lead. Currently supported include: lead number, phone number, email, name. |
| `leadType` | `LeadTypeChoices` | `null` | Filter leads by type. |
| `stageCode` | `String` | `null` | Filter leads by stage code. |

## `LeaveSupplierMarketInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `electricitySupplyPointData` | `[ElectricityTerminationInput]` |  | A list of Electricity leave supplier details. |
| `gasSupplyPointData` | `[GasTerminationInput]` |  | A list of Gas leave supplier details. |

## `LegalEntityLookupInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `ID` |  | The legal entity ID. |

## `LegalEntitySearchInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `displayableNumber` | `String` |  | Search legal entities by displayable number. |
| `name` | `String` |  | Search legal entities by name. |

## `LifecycleAddressInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `countryCode` | `String` |  | Country code. |
| `line1` | `String!` |  | Line 1 of address. |
| `line2` | `String` | `""` | Line 2 of address. |
| `line3` | `String` | `""` | Line 3 of address. |
| `line4` | `String` | `""` | Line 4 of address. |
| `line5` | `String` | `""` | Line 5 of address. |
| `postalCode` | `String!` |  | Postal code. |

## `LinkAccountToBusinessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountId` | `ID!` |  | The account ID. |
| `businessId` | `ID!` |  | The business ID. |
| `roleCode` | `BusinessRoleString` | `null` | The business role code of the linked account (default to OWNER). |
| `shouldOverwrite` | `Boolean` |  | Whether the business should be overwritten (default to false). |

## `LinkCustomerBusinessToLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `customerBusinessId` | `ID!` |  | The customer business identifier. |
| `legalEntityId` | `ID!` |  | The legal entity identifier. |
| `shouldOverwrite` | `Boolean` | `false` | Whether an existing link from the legal entity to a different customer business should be overwritten. |

## `LinkInternalCompanyToLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `internalCompanyId` | `ID!` |  | The internal company identifier. |
| `legalEntityId` | `ID!` |  | The legal entity identifier. |
| `shouldOverwrite` | `Boolean` | `false` | Whether an existing link from the legal entity to a different internal company should be overwritten. |

## `LinkPartnerToLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `legalEntityId` | `ID!` |  | The legal entity identifier. |
| `partnerBusinessId` | `ID!` |  | The partner identifier. |
| `shouldOverwrite` | `Boolean` | `false` | Whether an existing link from the legal entity to a different partner should be overwritten. |

## `LinkUserToLineInput`

Link an AccountUser to a LINE account.

| Field | Type | Default | Description |
|---|---|---|---|
| `linkToken` | `String!` |  |  |

## `LoyaltyPointLedgerEntryInput`

The input type for retrieving a loyalty point ledger entry.

| Field | Type | Default | Description |
|---|---|---|---|
| `idempotencyKey` | `UUID!` |  | The unique idempotency key for the ledger entry. |

## `LoyaltyPointLedgersInput`

The input type for retrieving a loyalty point ledger entry.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountUserId` | `ID!` |  | The account user id. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `LoyaltyPointsBalanceInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `accountUserId` | `String` |  | Optional account user id for more granular balance. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `LoyaltyPointsMembershipFieldInput`

A value for one of a loyalty scheme's third-party membership fields.

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The code of the field, as returned by `loyaltyPointsMembershipFields`. |
| `value` | `String!` |  | The value. Send integers as digits, and booleans as `true` or `false`. |

## `LoyaltyPointsMembershipFieldsInput`

The input type for getting a loyalty scheme's third-party membership fields.

| Field | Type | Default | Description |
|---|---|---|---|
| `schemeCode` | `String!` |  | The loyalty scheme to get the membership fields of. |

## `LoyaltyPointsProgramEligibilityInput`

The input type for checking eligibility to join the loyalty points program.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to check. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `LoyaltySettlementDetailInput`

A partner-specific detail of a loyalty settlement.

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `String!` |  | The name of the detail, e.g. fileKey. |
| `value` | `String!` |  | The value of the detail, e.g. settlements/1.csv. |

## `ManagingPartyInput`

Input type for specifying a managing party for a contract group.

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `NonEmptyString!` |  | The identifier of the managing party. |
| `partyType` | `NonEmptyString!` |  | The type of the managing party. |

## `MembershipEndInput`

Input type for ending a contract group membership at a specified date.

| Field | Type | Default | Description |
|---|---|---|---|
| `contractIdentifier` | `NonEmptyString!` |  | The identifier of the contract whose membership ends. |
| `validTo` | `IndustryMidnightAlignedDateField!` |  | The exclusive end date of the contract's membership. |

## `MembershipInput`

Input type for specifying a membership of a contract group.

| Field | Type | Default | Description |
|---|---|---|---|
| `contractIdentifier` | `NonEmptyString!` |  | The identifier of the contract. |
| `validFrom` | `IndustryMidnightAlignedDateField!` |  | The date on which the contract's membership starts. |
| `validTo` | `IndustryMidnightAlignedDateField` |  | The date on which the contract's membership ends. |

## `MetadataInput`

The metadata input type for mutations.

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String!` |  | An identifier for the associated object, e.g. account_number for the Account linked object type or email for the Account User linked object type. |
| `key` | `String!` |  | The key for the metadata. |
| `linkedObjectType` | `LinkedObjectType!` |  | The object that the metadata is associated with. |
| `useExternalReference` | `Boolean` |  | When true, interpret identifier as an external reference rather than the object's native identifier. |
| `value` | `JSONString!` |  | The metadata value which should be a valid JSON string. |

## `MinimumContractLengthInput`

Input type for the MinimumContractLengthTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `length` | `Int!` |  | The minimum length of the contract. |
| `unitOfTime` | `String!` |  | The unit of time for the contract length. |

## `MinorUnitAmountInput`

A monetary amount expressed in the minor units of a currency.

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `BigInt!` |  | The amount in the smallest denomination of the currency (e.g. pence for GBP, cents for USD), for example 314 for 3.14 USD. |
| `iso4217CurrencyCode` | `String` |  | The ISO 4217 currency code of the amount (e.g. GBP). If omitted, the currency of this Kraken instance is used. If provided, it must match the currency of this Kraken instance. |

## `MoneyInput`

A monetary amount. Exactly one of `amountAsMinorUnits` or `amountAsISO20022` must be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `amountAsISO20022` | `ISO20022AmountInput` |  | The amount as an ISO 20022 structured value. |
| `amountAsMinorUnits` | `MinorUnitAmountInput` |  | The amount in the minor units of the currency (e.g. pence for GBP). |

## `MoveToBucketInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bucketName` | `String!` |  | The name of the bucket to move the conversation to. |
| `conversationRelayId` | `ID!` |  | The relay id of the conversation that will be moved to the bucket. |
| `unassignFromUsers` | `Boolean` | `false` | Whether to unassign from user buckets. Defaults to False (only unassign from team buckets). |

## `NonAccountRecipient`

| Field | Type | Default | Description |
|---|---|---|---|
| `brandCode` | `String` |  | The brand code of the company/entity sending the comm. If provided as empty string or the field is not included, it will default to the 'primary' brand. |
| `email` | `Email` |  | The email address of the recipient. |
| `familyName` | `String` |  | The family name of the recipient. |
| `givenName` | `String` |  | The given name of the recipient. |
| `mobile` | `String` |  | The mobile phone number of the recipient. |

## `NzlBECSDirectDebitDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `bankName` | `String` |  | The name of the bank. |
| `branchCode` | `String` |  | The branch code of the bank account. |
| `fingerprint` | `String` |  | The unique digital identifier of this bank account. |
| `lastFourDigits` | `String!` |  | The last four digits of the account number. |

## `OCPPAuthenticationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `details` | `String!` |  | The OCPP authentication details. |

## `ObtainJSONWebTokenInput`

The input type for obtaining a Kraken Token (JWT). The currently supported inputs are: - account user email/password combination - account user API key - organization live secret key - pre-signed key - refresh token

| Field | Type | Default | Description |
|---|---|---|---|
| `APIKey` | `String` |  | API key of the account user. Use standalone, don't provide a second input field. |
| `captchaResponse` | `String` |  | The response from the CAPTCHA challenge. Use with 'email' and 'password' fields. |
| `organizationSecretKey` | `String` |  | Live secret key of an third-party organization. Use standalone, don't provide a second input field. |
| `preSignedKey` | `String` |  | Short-lived, temporary key (that's pre-signed). Use standalone, don't provide a second input field. |
| `refreshToken` | `String` |  | The refresh token that can be used to extend the expiry claim of a Kraken token. Use standalone, don't provide a second input field. |

## `ObtainLongLivedRefreshTokenInput`

The input type for obtaining a long-lived refresh token.

| Field | Type | Default | Description |
|---|---|---|---|
| `krakenToken` | `String!` |  | The Kraken Token that will be used to generate the long-lived refresh token. |

## `OfferQuoteSummaryInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `offerGroupIdentifier` | `ID!` |  | Offer group identifier. |

## `OfferingForQuotingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `productComponents` | `[ProductComponentForQuotingInput]!` |  | Product components. |
| `productOfferingIdentifier` | `ID!` |  | Product offering identifier. |
| `quotePeriodEndDatetime` | `DateTime` |  | End datetime for the quote period for all products in this offering. Defaults to 1 year from start if not provided. |
| `quotePeriodStartDatetime` | `DateTime` |  | Start datetime for the quote period for all products in this offering. Defaults to current datetime if not provided. |

## `OnSiteJobsAppointmentBookingDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `comments` | `String` |  | The comments for this appointment. |
| `commsStrategy` | `OnSiteJobsCommsStrategy!` |  | The communication strategy for this appointment. |
| `jobType` | `NonEmptyString!` |  | The type of job being booked for the appointment. |

## `OnSiteJobsAssetInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `additionalDetails` | `JSONString` |  | Additional details about the asset. |
| `externalIdentifier` | `NonEmptyString` |  | Asset external identifier. |
| `fuelType` | `OnSiteJobsAssetFuelType` |  | The current asset fuel type. |
| `kind` | `OnSiteJobsAssetKind!` |  | Asset kind. |
| `status` | `OnSiteJobsAssetStatus!` |  | Asset status. |
| `supplyPointIdentifierToMarketNameMapping` | `SupplyPointIdentifierToMarketNameMappingInput` |  | Supply point external identifier to market name mapping to associate with the asset. If this is provided, `supply_point_internal_id` cannot be provided. |
| `supplyPointInternalId` | `Int` |  | Internal ID of the supply point to associate with the asset. If this is provided, `supply_point_identifier_to_market_name_mapping` cannot be provided. |

## `OnSiteJobsCreateAppointmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `alignRequestStatusWithAppointment` | `Boolean` | `true` | When true, automatically updates the request status to match its appointments. Defaults to true. |
| `appointmentStatus` | `OnSiteJobsAppointmentStatus!` |  | The current status of the appointment. |
| `assets` | `[OnSiteJobsAssetInput!]` |  | List of assets associated with the appointment. |
| `cancellationCategory` | `OnSiteJobsAppointmentCancellationCategory` | `null` | The cancellation reason for this appointment. |
| `comments` | `String` |  | Appointment related comments. |
| `commsStrategy` | `OnSiteJobsCommsStrategy!` |  | The comms strategy. |
| `endAt` | `DateTime` |  | The end date/time of this appointment. |
| `externalReference` | `String!` |  | The external reference provided by the vendor/contractor for the appointment. |
| `jobNotes` | `JSONString` |  | The job notes. |
| `jobType` | `NonEmptyString!` |  | The type of job this appointment is for. |
| `requestId` | `UUID!` |  | The UUID of the On-Site Jobs request appointment is for. |
| `resolutionReasonCode` | `String` |  | The resolution reason code for the appointment status. |
| `runActionsBasedOnStatus` | `Boolean` | `true` | Whether to run the side-effect action based on the new appointment status. Only applicable if a value was provided in the `status` field. Defaults to true. |
| `startAt` | `DateTime!` |  | The start date/time of this appointment. |

## `OnSiteJobsRequestBookingDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `comment` | `String` |  | Comment for the request. |
| `isEmergency` | `Boolean` | `false` | Is emergency. |
| `reporter` | `ReporterInput` | `null` | Request reporter. |
| `supplyPointIdentifierToMarketNameMapping` | `[SupplyPointIdentifierToMarketNameMappingInput!]` |  | Supply point external identifier to market name mappings to associate with the request. If this is provided, `supply_point_internal_ids` cannot be provided. |
| `supplyPointInternalIds` | `[Int!]` |  | List of internal IDs of supply points to associate with the request. If this is provided, `supply_point_identifier_to_market_name_mapping` cannot be provided. |

## `OnSiteJobsUpdateAppointmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `alignRequestStatusWithAppointment` | `Boolean` | `true` | When true, automatically updates the request status to match its appointments. Defaults to true. |
| `appointmentId` | `UUID!` |  | The Kraken ID of the appointment to update. |
| `appointmentOn` | `Date` |  | The date of a full-day appointment. |
| `assets` | `[OnSiteJobsAssetInput!]` |  | List of assets associated with the appointment. |
| `bypassTerminalAppointmentStatus` | `Boolean` | `false` | When true, allows updating an appointment that is already in a terminal status. Defaults to false. |
| `cancellationCategory` | `OnSiteJobsAppointmentCancellationCategory` |  | The cancellation category, if applicable. |
| `comments` | `String` |  | Optional comments about the appointment. |
| `commsStrategy` | `OnSiteJobsCommsStrategy` |  | The communication strategy to apply to this appointment. |
| `endAt` | `DateTime` |  | The new end datetime for the appointment. For open-ended appointments, set to None. |
| `externalReference` | `NonEmptyString` |  | The external reference provided by the vendor/contractor for the appointment. Only vendor/contractor may set this field. |
| `jobNotes` | `JSONString` |  | Optional job notes as a JSON object. |
| `resolutionReasonCode` | `String` |  | The resolution reason code for the appointment status update. |
| `runActionsBasedOnStatus` | `Boolean` | `true` | Whether to run the side-effect action based on the new appointment status. Only applicable if a value was provided in the `status` field. Defaults to true. |
| `startAt` | `DateTime` |  | The new start datetime for the appointment. |
| `status` | `OnSiteJobsAppointmentStatus` |  | The new status for the appointment. |

## `OnSiteJobsUpdateRequestInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `assets` | `[OnSiteJobsAssetInput!]` |  | List of assets associated with the request. |
| `comment` | `String` |  | Comment for the request. |
| `requestId` | `UUID!` |  | The UUID of the OnSite Jobs request to update. |
| `status` | `OnSiteJobsRequestStatus` |  | Request status. |

## `OneOfTermInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bespokerateconfiguration` | `BespokeRateConfigurationInput` | `null` | Input type for contract term. |
| `billduedate` | `BillDueDateInput` | `null` | Input type for contract term. |
| `billingdocumentissuancefrequency` | `BillingDocumentIssuanceFrequencyInput` | `null` | Input type for contract term. |
| `characteristicoverrideconfiguration` | `CharacteristicOverrideConfigurationInput` | `null` | Input type for contract term. |
| `collateralrequired` | `CollateralRequiredInput` | `null` | Input type for contract term. |
| `contractedvolumeconfiguration` | `ContractedVolumeConfigurationInput` | `null` | Input type for contract term. |
| `contractmetadata` | `ContractMetaDataInput` | `null` | Input type for contract term. |
| `correctiveperiod` | `CorrectivePeriodInput` | `null` | Input type for contract term. |
| `delayerdays` | `DelayerDaysInput` | `null` | Input type for contract term. |
| `guaranteeoforiginconfiguration` | `GuaranteeOfOriginConfigurationInput` | `null` | Input type for contract term. |
| `latepaymentfees` | `LatePaymentFeesInput` | `null` | Input type for contract term. |
| `minimumcontractlength` | `MinimumContractLengthInput` | `null` | Input type for contract term. |
| `partnercommission` | `PartnerCommissionInput` | `null` | Input type for contract term. |
| `paysbydirectdebit` | `PaysByDirectDebitInput` | `null` | Input type for contract term. |
| `productrateoverrideconfiguration` | `ProductRateOverrideConfigurationInput` | `null` | Input type for contract term. |
| `promotionassignmentterm` | `PromotionAssignmentTermInput` | `null` | Input type for contract term. |
| `rategroupeligibilityconfiguration` | `RateGroupEligibilityConfigurationInput` | `null` | Input type for contract term. |
| `taxadjustmentconfiguration` | `TaxAdjustmentConfigurationInput` | `null` | Input type for contract term. |
| `terminationfee` | `TerminationFeeInput` | `null` | Input type for contract term. |
| `timeofuseoverride` | `TimeOfUseOverrideInput` | `null` | Input type for contract term. |
| `tranchetargetconfiguration` | `TrancheTargetConfigurationInput` | `null` | Input type for contract term. |
| `tranchetargetfee` | `TrancheTargetFeeInput` | `null` | Input type for contract term. |

## `OneOfTraitInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `contractedVolumeConfigurationTrait` | `ContractedVolumeConfigurationTraitInput` |  | Input type for a contract-group trait. |
| `trancheTargetConfigurationTrait` | `TrancheTargetConfigurationTraitInput` |  | Input type for a contract-group trait. |
| `trancheTargetFeeTrait` | `TrancheTargetFeeTraitInput` |  | Input type for a contract-group trait. |

## `OpenedInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `ipAddress` | `String` |  | The IP address of the device that opened the message. |
| `machineOpen` | `Boolean` |  | Whether the open was triggered by an automated system or bot, null if unknown. |
| `userAgent` | `String` |  | The browser or client user agent string. |

## `OpportunitiesQueryInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `assignedToAffiliateNumber` | `String` | `null` | Filter opportunities by assigned to affiliate number. |
| `assignedToTeamIdentifier` | `String` |  | The identifier of the team the leads are assigned to. |
| `assignedToUserIdentifier` | `String` |  | The identifier of the user the leads are assigned to. |
| `createdAfter` | `DateTime` |  | Filter opportunities created at or after this datetime (inclusive). |
| `createdBefore` | `DateTime` |  | Filter opportunities created before this datetime (exclusive). Together, createdAfter and createdBefore represent the [createdAfter, createdBefore) interval. |
| `email` | `String` |  | Filter opportunities by contact email address. This filter is ignored when freeText is a valid email. |
| `freeText` | `String` | `null` | Search opportunities by opportunity number, customer name, email, phone number, or national ID. If freeText is a valid email and email is also provided, the email from freeText takes precedence. |
| `funnelCode` | `String` | `null` | Filter opportunities by funnel code. |
| `landlineNumber` | `String` |  | Filter opportunities by contact landline number. |
| `leadNumber` | `String` | `null` | Filter opportunities by lead number. |
| `phoneNumber` | `String` |  | Filter opportunities by contact phone number. |
| `productOfferingId` | `String` | `null` | Filter opportunities by product offering identifier. |
| `salesChannel` | `String` | `null` | Filter opportunities by sales channel. |
| `stageCode` | `String` | `null` | Filter opportunities by stage. |
| `supplyPointMarkets` | `[SupplyPointMarketNameEnum]` |  | Filter opportunities by supply point markets. |

## `OpportunityEventsQueryInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `opportunityNumber` | `String!` |  | Return the events recorded against the opportunity with this number. |

## `OpportunityLookupInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number linked to the opportunity. |
| `joinSupplierProcessNumber` | `String` |  | The number of the join supplier process associated with the opportunity. |
| `opportunityNumber` | `String` |  | The unique number of the opportunity. |

## `OptionsLanguagePreferenceInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number of the account to update. |
| `optionsLanguagePreference` | `OptionsLanguagePreferenceChoices!` |  | The language preference to set for the account, from the available options. |

## `OrganisationReferenceInput`

A namespaced external reference for a partner organisation.

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace` | `String!` |  | The namespace that qualifies this reference. |
| `value` | `String!` |  | The reference value within the namespace. |

## `OutcomeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `AppSessionOutcomeCategories!` |  | Outcome category. |
| `reason` | `String` | `""` | Optional reason for the outcome. |
| `type` | `AppSessionTypeChoices!` |  | Type of the app session. |

## `OwnerInput`

Input object type representing a payment method owner. Note, this is based on exposing the db primary key of the underlying owner entity. This approach has since been superseded - please use `PaymentMethodOwnerInput` instead.

| Field | Type | Default | Description |
|---|---|---|---|
| `ownerId` | `ID` |  | The ID of the owner. |
| `ownerType` | `PaymentInstructionOwnerTypeChoices` | `null` | The type of owner entity. |

## `PartnerCommissionContractConfigInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `applyUplift` | `Boolean` |  | Whether to apply uplift to the partner commission. |
| `displayOnBill` | `Boolean` |  | Whether the partner commission uplift is displayed as a line item on the bill. |
| `overrideFixedAmount` | `Decimal` |  | Override for the fixed amount of the partner commission. |
| `overrideTrailingPercentage` | `Decimal` |  | Override for the trailing commission percentage (1-100). |
| `overrideUnitAmount` | `Decimal` |  | Override for the unit amount of the partner commission. |
| `partnerCommissionNumber` | `String!` |  | The unique number identifying the partner commission. |

## `PartnerCommissionInput`

Input type for the PartnerCommission term.

| Field | Type | Default | Description |
|---|---|---|---|
| `configurations` | `[PartnerCommissionContractConfigInput]!` |  | The set of partner commission configurations for this term. |
| `isVariable` | `Boolean` |  | Whether the term is variable. |

## `PartnerTeamInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | The partner team number. |

## `PartyInput`

Input type for specifying a contract party, either an account or a business.

| Field | Type | Default | Description |
|---|---|---|---|
| `account` | `NonEmptyString` |  | The account number. |
| `business` | `Int` |  | The business identifier. |

## `PauseCollectionProcessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | Collection process number to pause. |
| `pauseLength` | `Int` |  | Number of calendar days to pause the collection process, with a minimum of 1 day. The current maximum is read from the dynamic setting COLLECTION_PROCESS_MANUAL_PAUSE_MAX_LENGTH_DAYS; if unset, the deployed client default applies (shared default: 90 days). If omitted or null, the process remains paused until manually resumed. |
| `pauseStartAt` | `DateTime!` |  | Start datetime for pause. |
| `reason` | `String!` |  | Reason for pausing collection process. |

## `PauseDunningInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number for which to pause the dunning process. |
| `note` | `String` |  | An optional note for the pause. |
| `pathName` | `String!` |  | The dunning process path name to pause. |
| `startDate` | `Date!` |  | The date from which the pause to take effect. |
| `stopDate` | `Date!` |  | The date at which the pause should stop. |

## `PaymentActionIntentOneOfInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `options` | `PaymentActionIntentOptionsInput` |  | Ad-hoc details of a payment action intent. |
| `paymentUuid` | `String` |  | The Kraken-assigned UUID of the existing payment. |
| `token` | `String` |  | The token of an existing payment action intent. |

## `PaymentActionIntentOptionsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `targetIdentifier` | `String!` |  | The unique identifier for the target the payment should be associated with. |
| `targetType` | `PaymentActionIntentTargetType!` |  | The type of target the payment should be associated with. |

## `PaymentDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PaymentActionIntentOneOfInput!` |  | The payment action intent details that identify the target for this payment. |
| `amount` | `Int!` |  | The payment amount in the minor unit of currency. |
| `customerReference` | `String` |  | The description of the payment, as shown to the customer. |
| `paymentDate` | `Date!` |  | The date when the payment was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payment. |
| `reference` | `String!` |  | The reference used to uniquely identify this payment. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment entered the reported state. |

## `PaymentMethodActionIntentOneOfInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `options` | `PaymentMethodActionIntentOptionsInput` |  | Ad-hoc details of a payment method action intent. |
| `token` | `String` |  | The token of an existing payment method action intent. |

## `PaymentMethodActionIntentOptionsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `owners` | `[PaymentMethodOwnerInput]` |  | The owners of the financial account this instruction represents. |
| `targetIdentifier` | `String!` |  | The unique identifier for the target the payment method should be associated with. |
| `targetType` | `PaymentMethodActionIntentTargetType!` |  | The type of target the payment method should be associated with. |

## `PaymentMethodInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `reference` | `String` |  | If a payment method is associated with this payment, the reference of that payment method. |
| `type` | `String!` |  | The code of the payment method type used for this payment. |

## `PaymentMethodOwnerInput`

Input object type representing a payment method owner. Note, this is similar to the `OwnerInput` above but is based on non primary db key identifier.

| Field | Type | Default | Description |
|---|---|---|---|
| `ownerIdentifier` | `String` |  | The unique identifier of the owner. |
| `ownerType` | `PaymentInstructionOwnerTypeChoices` |  | The type of owner entity. |

## `PaymentScheduleDetailsInput`

Input type for payment schedule details. This enables us to collect information to create 5 different types of schedules during enrollment: - Payment on receipt of bill - Payment at a fixed day of the month once a receipt of bill has been issued - Payment when a ledger balance drops below a certain value - Payment at regular intervals for a fixed amount - Planned payments This is intended to be morally equivalent to a "union" input type.

| Field | Type | Default | Description |
|---|---|---|---|
| `balanceTriggered` | `BalanceTriggeredScheduleInput` |  | Balance triggered schedule details. |
| `billTriggered` | `BillTriggeredScheduleInput` |  | Bill triggered schedule details. |
| `billTriggeredBalanceTarget` | `BillTriggeredBalanceTargetScheduleInput` |  | Schedule details for bill triggered schedule with a target balance. |
| `instalment` | `InstalmentScheduleInput` |  | Schedule details for instalment schedule. |
| `regularTriggered` | `RegularTriggeredScheduleInput` |  | Regular triggered schedule details. |

## `PaymentSlipDetailsInput`

Input type for payment slip details. This is used to set up a new payment instruction in the vendor's system as part of the enrollment process.

| Field | Type | Default | Description |
|---|---|---|---|
| `payerIsCustomer` | `Boolean!` |  | True if the customer also the payer. |

## `PaymentUUIDOnlyActionIntentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `paymentUuid` | `String!` |  | The Kraken-assigned UUID of the existing payment. |

## `PayoutActionIntentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `payoutUuid` | `String!` |  | The Kraken-assigned UUID of the existing payout. |

## `PayoutReferralForAccountInput`

Required information for paying out a referral for an account

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number of the referring/referred account. |
| `note` | `String` |  | Optional custom note to override the default display note and private note on the account credit. |
| `referralId` | `Int!` |  | The ID of the referral to payout. |

## `PaysByDirectDebitInput`

Input type for the PaysByDirectDebitTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `paysByDirectDebit` | `Boolean!` |  | Whether the account is paying by direct debit or not. |

## `PersonCreditCheckDataInput`

Input identifying the person to return credit check data for.

| Field | Type | Default | Description |
|---|---|---|---|
| `entityReference` | `EntityReferenceInput!` |  | The person to return credit check data for. |

## `PhotoInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `contentType` | `String!` |  | Content type of the photo. |
| `fileSize` | `Int!` |  | Size of the file in bytes. |
| `id` | `UUID!` |  | UUID for the photo. |
| `s3Bucket` | `String!` |  | S3 bucket where the photo is stored. |
| `s3Key` | `String!` |  | S3 key for the photo. |

## `PortfolioReferenceInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `namespace` | `String!` |  | The namespace of the portfolio reference. |
| `value` | `String!` |  | The value of the portfolio reference. |

## `PossibleErrorsInputType`

Information about the query/mutation for which one wants to know the possible errors.

| Field | Type | Default | Description |
|---|---|---|---|
| `authErrors` | `Boolean` |  | Whether to include possible authentication errors. |
| `name` | `String!` |  | Name of the query/mutation for which to get the possible errors. |
| `type` | `query_type!` |  | Type of the query (query or mutation). |

## `PostCreditInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `displayNote` | `String` |  | Optional short note about the credit, to be displayed to the user. |
| `idempotencyKey` | `UUID` |  | An optional unique key that makes the request safe to retry. If a credit has already been posted with this key, no new credit is posted and an error is returned. |
| `ledgerNumber` | `String` |  | The number of the ledger where the credit will be posted. |
| `netAmount` | `Int!` |  | The net amount of the credit to be posted. Amount should be posted in the smallest unit of currency. |
| `note` | `String` |  | Optional short note about the credit, to be displayed to internal systems. |
| `postedDate` | `Date` |  | The posted date of the credit to be posted. Defaults to today. Credits cannot be posted before the end of the latest closed statement on the ledger. |
| `reason` | `String!` |  | The reason why the credit is posted. This should be a valid credit reason code. |
| `taxAmount` | `Int!` |  | The tax amount of the credit to be posted. Amount should be posted in the smallest unit of currency. |

## `PostEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `String!` |  | Explanation or context for the event. |
| `eventId` | `String` |  | Unique identifier for this event from the external vendor, if provided. Used for deduplication so that requests can be safely retried without creating duplicate events. |
| `eventType` | `String!` |  | Type of post event (ie. 'delivered', 'returned', 'failed'). |
| `messageId` | `String!` |  | Unique ID of the message (ie. letter or document) that this post event relates to. |
| `timestamp` | `DateTime!` |  | The date/time that the post event occurred, if provided. |

## `PreferencesScheduleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `dayOfWeek` | `DayOfWeek!` |  | The day of the week. |
| `max` | `Decimal!` |  | The maximum value. |
| `min` | `Decimal` |  | The minimum value. |
| `time` | `Time!` |  | Time of day this change should apply. Format: HH:MM. |

## `PrepareAccountInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountType` | `AccountTypeChoices` | `DOMESTIC` | The type of account to create. |
| `billingAddress` | `LifecycleAddressInput!` |  | The billing address. |
| `billingName` | `String!` |  | The billing name. |
| `brandCode` | `String!` |  | The brand of the created account. |
| `chosenPaymentDay` | `Int` |  | The chosen payment day. |
| `customerDetails` | `CustomerDetailsInput!` |  | The customer's details. |
| `dateOfSale` | `Date` |  | The date of sale, defaults to today if not provided. |
| `preferredSsd` | `Date` |  | The preferred supply start date. |
| `salesInfo` | `SalesInformationInput!` |  | Sales information. |
| `supplyPointInfoList` | `[PrepareAccountSupplyPointInput]` |  | Information of the supply points that the customer is intending to sign up for supply. |

## `PrepareAccountSupplyPointInput`

Input that can be provided to prepare account in order to identify previous accounts. This can be either the id of an actual supply point, or its market name and external_identifier. Only one of these should be provided. If both are present we give preference to the object id.

| Field | Type | Default | Description |
|---|---|---|---|
| `supplyPointId` | `ID` |  | The ID of the supply point to be enrolled. |
| `supplyPointInfo` | `SupplyPointInfoInput` |  | The details of the supply point to be enrolled. |

## `PriceForStreamInput`

Rate group prices for a product.

| Field | Type | Default | Description |
|---|---|---|---|
| `characteristicMapping` | `JSONString!` |  | The characteristic mapping for the price. |
| `price` | `Decimal!` |  | The price per unit. |
| `schemeLabels` | `JSONString` |  | The scheme labels for the price. |

## `ProductComponentForQuotingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `productCode` | `ID!` |  | Product code. |
| `quotingParams` | `[_QuotingParam]!` |  | Quoting parameter list for this product. |

## `ProductInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The product code. |
| `monthlyEstimate` | `Int!` |  | The estimated cost per month in cents. |

## `ProductPriceInput`

A price for a single rate group, with its own validity period and variant.

| Field | Type | Default | Description |
|---|---|---|---|
| `periodEnd` | `DateTime` |  | The end of validity for this price. |
| `periodStart` | `DateTime!` |  | The start of validity for this price. |
| `price` | `Decimal!` |  | The price per unit. |
| `rateGroup` | `String!` |  | The rate group code. |
| `variant` | `ProductPriceVariantInput!` |  | The variant that this price applies to. |

## `ProductPriceVariantInput`

The characteristics and schemes that define a variant of a rate.

| Field | Type | Default | Description |
|---|---|---|---|
| `characteristics` | `GenericScalar!` |  | The characteristic values for the variant. |
| `schemes` | `GenericScalar` |  | The scheme labels for the variant. |

## `ProductRateOverrideConfigurationInput`

Input type for the ProductRateOverrideConfigurationTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `indexationOptions` | `IndexationOptionsInput` | `null` | The indexation options for the product rate override configuration. |
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `schedules` | `[ProductRateOverrideScheduleInput]` | `null` | The schedules for the product rate override configuration. |

## `ProductRateOverrideItemBandInput`

Item input for Product Rate Override Configuration term by rate band.

| Field | Type | Default | Description |
|---|---|---|---|
| `band` | `String` |  | The rate band for the product rate override item. |
| `characteristicValues` | `[CharacteristicValueInput]` |  | The characteristic values for the product rate override item. |
| `rateSpecificationCode` | `String` |  | The rate specification code for the product rate override item. |
| `schemeLabels` | `[SchemeLabelInput]` |  | The scheme label mapping for the given rate override item. |

## `ProductRateOverrideItemInput`

Item input for Product Rate Override Configuration term.

| Field | Type | Default | Description |
|---|---|---|---|
| `pricePerUnit` | `Decimal` |  | The price per unit for the product rate override item. |
| `productCode` | `String` |  | The product code for the product rate override item. |
| `rate` | `ProductRateOverrideItemBandInput` | `null` | The rate band for the product rate override item. |

## `ProductRateOverrideScheduleInput`

Schedule for Product Rate Override Configuration term.

| Field | Type | Default | Description |
|---|---|---|---|
| `effectiveFrom` | `DateTime` |  | The effective from date for the product rate override schedule. |
| `items` | `[ProductRateOverrideItemInput]` | `null` | The items for the product rate override schedule. |

## `ProductToPurchaseInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `numberOfUnits` | `Int!` |  | Number of units. |
| `pricePerUnit` | `Int` |  | Price per unit in smallest sub-unit of the currency. Only used if the product accepts arbitrary prices. |
| `productCode` | `String!` |  | Products code to purchase. |

## `ProductToQuoteInput`

Represents a product and the quantity to quote for a customer.

| Field | Type | Default | Description |
|---|---|---|---|
| `currency` | `String!` |  | Currency. |
| `numberOfUnits` | `Int!` |  | Number of units. |
| `pricePerUnit` | `Int` |  | Price per unit in smallest sub-unit of the currency. |
| `productId` | `ID!` |  | ID of the product to quote. |

## `PromotionAssignmentScheduleInput`

Input type for defining a promotion assignment schedule.

| Field | Type | Default | Description |
|---|---|---|---|
| `discountTargets` | `JSONString!` |  | A mapping from discount codes to lists of targets. Each target is represented as: { 'target_type': {'domain': ..., 'type': ...}, 'identifier': ..., 'displayed_on_bill': ..., 'eligibility_window': {'window_type': ..., 'window_data': ...} } Eligibility_window is optional. Supported window_type values are: 'FIXED_PERIOD' (window_data: {'period': {'start': <ISO datetime>, 'end': <ISO datetime>}}) and 'RELATIVE_DURATION' (window_data: {'calendar_unit': 'day'\|'week'\|'month'\|'year', 'count': <int>}). |
| `promotionCode` | `String!` |  | The promotion code for this schedule. |

## `PromotionAssignmentTermInput`

Input type for the PromotionAssignmentTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `schedules` | `[PromotionAssignmentScheduleInput]!` |  | A list of promotion assignment schedules to be associated with the contract. |

## `PublishTransactionalMessagingExternalTriggerInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number of the recipient of this trigger. |
| `accountUserNumber` | `String` |  | Account user number of the recipient of this trigger. |
| `idempotencyKey` | `String` |  | An optional unique identifier for the trigger. If provided and there is an existing trigger with the same idempotency key, a new trigger will not be created. |
| `recipient` | `NonAccountRecipient` | `null` | The non-account recipient of this trigger. Cannot be used in combination with account_number or account_user_number. |
| `templateVariables` | `GenericScalar!` |  | The variables that will be passed through to message templates. |
| `triggerTypeCode` | `String!` |  | The code of the trigger type to be published. |

## `PublishTransactionalMessagingTriggerInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `params` | `JSONString!` |  | The params of the trigger type, as a JSON string. These are defined in the Params class for a trigger type. |
| `triggerTypeCode` | `String!` |  | The code of the trigger type to be published. |

## `PurchaseVoucherInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The account to purchase a voucher for. |
| `availableFrom` | `Date!` |  | When the voucher becomes available to be redeemed. |
| `chargeAmountInCents` | `Int` |  | How much to charge the account for in cents. Excludes tax. |
| `chargeAmountInCentsWithTax` | `Int` |  | How much to charge the account for in cents. Includes tax. |
| `clientParams` | `JSONString` | `"{}"` | Additional metadata from client sources to be stored against the voucher. This data is not structural and won't be relied on by Kraken internally. |
| `displayName` | `String!` |  | Display name for the voucher purchase. Maximum length is 255 characters. |
| `paymentId` | `ID` |  | The ID of the payment, if any. |
| `purchasedAt` | `DateTime!` |  | When the purchase was performed. |
| `transferChargeLedgerNumber` | `ID` |  | The ledger number of the ledger to transfer the charge to, if any. |
| `voucherType` | `String!` |  | The type of voucher. |
| `voucherValueInCents` | `Int!` |  | How much to credit the account for this voucher in cents. |

## `QuestionSlugAndAnswerValueInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `answer` | `String!` |  | The answer value to record for this question slug. |
| `slug` | `String!` |  | Slug that uniquely identifies the question within the questionnaire. |

## `QuoteShareInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | Account for which the quote was created. |
| `quoteCode` | `String!` |  | Quote code. |
| `recipient` | `Recipient!` |  | Recipient information. |

## `QuotingRateCharacteristicValueInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The code of the characteristic. |
| `value` | `String!` |  | The value of the characteristic the rate applies to. |

## `QuotingRateDataInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `characteristicValues` | `[QuotingRateCharacteristicValueInput!]` |  | The value the rate applies to for each of the rate's characteristics. |
| `pricePerUnit` | `Decimal!` |  | The price per unit for the rate. |
| `rateSpecificationCode` | `String!` |  | The code of the rate specification or shared rate this rate prices. |
| `schemeLabels` | `[QuotingRateSchemeLabelInput!]` |  | The label the rate applies to on each of the rate's schemes. |

## `QuotingRateScheduleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `items` | `[QuotingRateDataInput!]!` |  | The rates to quote over the period. |
| `validFrom` | `DateTime` |  | When the rates start to apply. Defaults to the start of the quote period. |
| `validTo` | `DateTime` |  | When the rates stop applying. Defaults to the end of the quote period. |

## `QuotingRateSchemeLabelInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `label` | `String!` |  | The label the rate applies to, for example a time of use such as 'Day'. |
| `schemeType` | `QuotingRateSchemeType!` |  | The type of the scheme the label belongs to. The rate has at most one scheme of each type. |

## `QuotingTermInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `partnercommission` | `PartnerCommissionInput` |  | Input type for the PartnerCommission term. |

## `RateGroupEligibilityConfigurationInput`

Input type for the RateGroupEligibilityTerm. Callers must provide at least one schedule (schedules / timeSeriesSpecificationSchedules).

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `schedules` | `[RateGroupEligibilityScheduleInput]` |  | A list of rate group eligibility schedules to be associated with the contract. |
| `timeSeriesSpecificationSchedules` | `[TimeSeriesSpecificationEligibilityScheduleInput]` |  | A list of time series specification eligibility schedules to be associated with the contract. |

## `RateGroupEligibilityPeriodInput`

Input type representing a period with optional start and end dates.

| Field | Type | Default | Description |
|---|---|---|---|
| `end` | `DateTime` |  | The end date and time of the period. |
| `start` | `DateTime!` |  | The start date and time of the period. |

## `RateGroupEligibilityScheduleInput`

Input type for defining a rate group eligibility schedule. This input type is used to specify the details of a rate group eligibility schedule, including the associated product code, rate group code, eligibility status, and effective period.

| Field | Type | Default | Description |
|---|---|---|---|
| `effectivePeriod` | `RateGroupEligibilityPeriodInput!` |  | The period during which this eligibility is effective. |
| `isEligible` | `Boolean!` |  | Indicates if the rate group is eligible. |
| `productCode` | `String!` |  | The product code associated with the rate group. |
| `rateGroupCode` | `String!` |  | The rate group code. |
| `supplyPointIdentifier` | `String` |  | The external identifier of the supply point this schedule targets. When omitted, the schedule targets all agreements for the product. |

## `RateGroupPricesInput`

Rate group prices for a product.

| Field | Type | Default | Description |
|---|---|---|---|
| `prices` | `[PriceForStreamInput!]!` |  | The prices for the rate group. |
| `rateGroup` | `String!` |  | The rate group code. |

## `RateRequestedErrorInput`

A rate request error to store against a rates request.

| Field | Type | Default | Description |
|---|---|---|---|
| `errorCode` | `String!` |  | The error code. |
| `errorDescription` | `String!` |  | A description of the error. |
| `errorType` | `RateRequestedErrorType!` |  | The type of error. |

## `ReactivateCollectionProcessRecordInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | The Collection Process Record Number. |

## `Recipient`

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String` |  | Email address of the recipient. |
| `familyName` | `String` |  | Family name of the recipient. |
| `givenName` | `String` |  | Given name of the recipient. |
| `mobile` | `String` |  | Mobile number of the recipient. |

## `RecordActivatedPaymentMethodInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PaymentMethodActionIntentOneOfInput!` |  | The payment method action intent details or token. |
| `financialAccountDetails` | `FinancialAccountDetailsOneOfInput` |  | The financial account details for this payment method. The details type must match what's configured for the provided payment method type. Not required if the payment method has no associated financial details. |
| `paymentMethodType` | `String!` |  | The code of the payment method type this payment method should be associated with. |
| `reference` | `String!` |  | The non-blank reference used to uniquely identify this payment method. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment method entered the reported state. |
| `usableFrom` | `DateTime!` |  | The timezone aware datetime, specifying when the payment method is usable from. |
| `usableTo` | `DateTime` |  | The timezone aware datetime, specifying when the payment method is usable to. |

## `RecordCancelledPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payments` | `[CancelledPaymentDetailsInput]!` |  | A list of payments that have been cancelled. The list may contain at most 250 items. |

## `RecordChargedBackPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payments` | `[ChargedBackPaymentDetailsInput]!` |  | A list of payments that have been charged back. The list may contain at most 250 items. |

## `RecordFailedPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payments` | `[FailedPaymentDetailsInput]!` |  | A list of payments that have failed. The list may contain at most 250 items. |

## `RecordFailedPayoutInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payouts` | `[FailedPayoutDetailsInput]!` |  | A list of payouts that have failed. The list may contain at most 250 items. |

## `RecordInitiatedPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payments` | `[InitiatedPaymentDetailsInput]!` |  | A list of payments that have been initiated. The list may contain at most 250 items. |

## `RecordInitiatedPayoutInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payouts` | `[InitiatedPayoutDetailsInput]!` |  | A list of payouts that have been initiated. The list may contain at most 250 items. |

## `RecordInvalidatedPaymentMethodInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `invalidationReason` | `InvalidationReason!` |  | The reason the payment method was invalidated. |
| `paymentMethodType` | `String!` |  | The code of the payment method type this payment method is associated with. |
| `reference` | `String!` |  | The reference used to uniquely identify this payment method. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment method entered the invalidated state. |
| `usableTo` | `DateTime` |  | The timezone aware datetime specifying when the payment method was usable to. |

## `RecordLoyaltySettlementInput`

Input fields for recording the outcome of a loyalty settlement.

| Field | Type | Default | Description |
|---|---|---|---|
| `batchReference` | `String!` |  | The third party's own reference for the settlement. |
| `details` | `[LoyaltySettlementDetailInput!]` |  | Partner-specific details of the settlement, as key/value pairs. For example: [{key: "fileKey", value: "settlements/1.csv"}]. |
| `settlementId` | `UUID!` |  | The ID of the loyalty settlement, as given to the third party. |
| `status` | `LoyaltySettlementOutcome!` |  | The outcome of the settlement. |

## `RecordPendingPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payments` | `[PaymentDetailsInput]!` |  | A list of payments that are pending. |

## `RecordSalesInteractionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number, if known. |
| `additionalContactDetails` | `SalesInteractionAdditionalContactDetailsInput` |  | A contact to add to the new lead alongside the account holder, with the given role. It's stored the same way as a contact added with `updateLeadContacts`. It can only be set when the sale creates a new lead: the sale is rejected when it matches an existing lead. Leave it out when the account holder also holds the role. |
| `assignedToAffiliateNumber` | `String` | `null` | The number of the affiliate organisation the opportunity is assigned to. |
| `assignedToTeamIdentifier` | `String` |  | The identifier of the team to assign the opportunity to. |
| `assignedToUserIdentifier` | `String` |  | The identifier of the user to assign the opportunity to. |
| `businessNumber` | `String` |  | The number of the business the lead belongs to, if known. |
| `extraDetailsItems` | `[_CreateOpportunityExtraDetailsItem]` |  | The extra details for the opportunity. |
| `funnelCode` | `String` |  | The code of the funnel. |
| `leadContactDetails` | `LeadContactDetailsInput!` |  | The contact details for the lead. |
| `leadType` | `String!` |  | The type of the lead. It must be one of the available lead types and can't be changed after the lead is created. It can only be empty when a single lead type is available, and a new lead then gets that type. |
| `legalEntity` | `ActiveLegalEntityInput` |  | The legal entity to link to the business lead, replacing any it already has. It's found by its name, type and legal address. An active one is linked as it is. A draft one is activated, after it's completed with these details if it's missing data. If there's none, a new active one is created with these details. |
| `loaReference` | `String` |  | The id of a letter-of-authority file already stored on the broker's affiliate organisation. Business sales are rejected when this does not match an attachment on that organisation. Other lead types ignore it. |
| `notes` | `String!` |  | Notes about the opportunity. |
| `opportunityAddress` | `RichAddressInput` |  | The address for the opportunity. |
| `paymentDetails` | `LeadPaymentDetailsInput` |  | The payment details to store for the lead. Equivalent to calling `storeBankDetailsForLead` separately. |
| `productOfferingCode` | `String` |  | The code of the product offering, which every version of the offering shares. The opportunity gets the version of the offering that is active when the sales interaction is recorded. Only offerings sold on their own can be given by code, not offering fragments or add-ons. It can be given instead of productOfferingId, but not with it. |
| `productOfferingId` | `String` |  | The ID of the product offering stored on the opportunity. When quotingParameters is present, this is also the offering the quote is for. It can't be given with productOfferingCode. |
| `quotingParameters` | `SalesInteractionQuotingParametersInput` |  | Quoting parameters for the offering. When present, an offer is generated from them and that offer is accepted. |
| `salesChannel` | `String` |  | The sales channel of the opportunity. |
| `supplyPoints` | `[SalesInteractionSupplyPointInput]` |  | Supply points for the opportunity. |
| `useSameAddressAsBilling` | `Boolean` | `false` | Whether to use the same address for billing. |

## `RecordSuccessfulPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payments` | `[SuccessfulPaymentDetailsInput]!` |  | A list of payments that have succeeded. The list may contain at most 250 items. |

## `RecordSuccessfulPayoutInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `noticePriority` | `NoticePriority!` |  | The priority with which this information needs to be resolved. |
| `payouts` | `[SuccessfulPayoutDetailsInput]!` |  | A list of payouts that have succeeded. The list may contain at most 250 items. |

## `RedeemLoyaltyPointsInput`

The input type for redeeming Loyalty Points.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `accountUserId` | `ID` |  | The account user id. |
| `points` | `Int!` |  | The number of Loyalty Points to redeem. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `RedeemReferralClaimCodeInput`

Required payload to redeem the benefit for partner reward referral scheme

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number for the referred account. |
| `code` | `String!` |  | Referral scheme claim code value. |

## `RefundPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The account number. |
| `amountInMinorUnit` | `Int!` |  | The amount to be repaid. |
| `idempotencyKey` | `String!` |  | Unique constraint to prevent duplicate requests. |
| `paymentId` | `ID!` |  | The ID of the payment to refund. |
| `reason` | `String!` |  | Reason for refunding the payment. |

## `RefundVoucherInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `voucherPurchaseId` | `ID!` |  | The ID of the voucher purchase to refund. |

## `RegisterCustomerAssetInput`

Input for registering a new customer asset

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `name` | `String!` |  | Device name. |
| `organisationDeviceId` | `String!` |  | Organisation-specific device ID. |
| `physicalId` | `String!` |  | Physical device ID (e.g., VIN). |
| `propertyId` | `Int!` |  | Property ID. |
| `supplyPointId` | `Int` |  | Supply point ID. |
| `type` | `CustomerAssetTypeEnum` |  | Device type (one of: EV, EVSE, HEAT_PUMP, INVERTER, SMART_METER, STORAGE_HEATER, THERMOSTAT). |

## `RegisterLeadFlowStatusEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `String` |  | A descriptive text about the flow event. |
| `flowId` | `String!` |  | The ID of the flow. |
| `leadNumber` | `String!` |  | The unique number of the lead. |
| `name` | `String!` |  | The name of the flow event. It will be the label to show. |
| `status` | `String!` |  | The status of the flow. |

## `RegisterOpportunityFlowStatusEventInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `description` | `String` |  | A descriptive text about the flow event. |
| `flowId` | `String!` |  | The ID of the flow. |
| `name` | `String!` |  | The name of the flow event. It will be the label to show. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity. |
| `status` | `String!` |  | The status of the flow. |

## `RegisterPushNotificationBindingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bundleId` | `String!` |  | Register a push notification binding. A push notification binding connects an account user to a specific application running on a specific device through a 'registration token' (Android) or 'device token' (iOS). Using this binding we can send push notifications to the account user's devices. |
| `expiresAt` | `DateTime` |  | The time at which the push notification binding expires. |
| `externalProvider` | `NotifiableApplicationExternalProvider` |  | The provider that delivers push notifications for the application: `PINPOINT` for AWS Pinpoint / `FCM` for Firebase Cloud Messaging. Disambiguates apps that share a bundle ID and service but use different providers. Defaults to `PINPOINT` when omitted. |
| `service` | `String` |  | The push notification service the application is registered with. Pinpoint: `'GCM'` for Android / `'APNS'` for iOS / `'APNS_SANDBOX'` for iOS Sandbox applications. Firebase: `'ANDROID_FCM'` for Android / `'IOS_FCM'` for iOS applications. Must belong to the given `externalProvider`, which defaults to `PINPOINT` when omitted. |
| `token` | `String!` |  | Device push notification token. |

## `RegularTriggeredScheduleInput`

A payment schedule which triggers a payment at regular intervals.

| Field | Type | Default | Description |
|---|---|---|---|
| `frequency` | `ScheduleFrequencyEnum` | `MONTHLY` | The based unit of frequency at which payments are to be taken. |
| `frequencyMultiplier` | `Int` | `1` | The multiple of the frequency at which payment are taken; should be between 1 and 11. |
| `paymentDay` | `Int` | `1` | The day of the month/week at which to take payment; allowed values: -28 to 28 (excl. 0) for 'MONTHLY', -7 to 7 (excl. 0) for 'WEEKLY'. Negative values count backwards from the end of the month/week. |

## `RemoveBankDetailsForLeadInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `leadNumber` | `String!` |  | The unique number of the lead to remove bank details for. |
| `paymentMethodReference` | `ID!` |  | The uuid that references the bank details to remove. |

## `RemoveCampaignFromAccountInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `campaignName` | `String!` |  | The name of the campaign to be removed. |
| `expireAt` | `Date` |  | The expiry date of the campaign to be removed if prior to today's date. Defaults to today. |

## `RemoveCampaignItemsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `campaignId` | `String!` |  | The campaign ID. |
| `campaignItemIds` | `[String]!` |  | The IDs of the items to remove. |

## `RemovePartnerUserFromTeamInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `partnerTeamNumber` | `String!` |  | The number of the partner team to remove the user from. |
| `partnerUserNumber` | `String!` |  | The number of the partner user to remove from the team. |

## `RemovePropertyFromHierarchyInput`

Input for removing a property from a hierarchy.

| Field | Type | Default | Description |
|---|---|---|---|
| `hierarchyName` | `String` | `"default"` | The name of the hierarchy to remove the property from. |
| `propertyId` | `ID!` |  | The ID of the property to remove from the hierarchy. |

## `RepaymentInput`

Input fields for Repayment Intervention.

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `String` |  | The Repayment Intervention reason. |
| `repaymentId` | `ID!` |  | The repayment ID. |

## `ReplacePartnerReferencesInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `partnerNumber` | `String!` |  | The partner to set references for. |
| `references` | `[OrganisationReferenceInput]!` |  | External references attached to the organisation, keyed by namespace. Supplying an empty list clears all references. Supplying a non-empty list replaces the full set of references. |

## `ReporterInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `category` | `OnSiteJobsReporterCategory!` |  | Reporter category. |
| `email` | `String` |  | Reporter email address. Must be blank if category='customer'. |
| `name` | `String` |  | Reporter name. Must be blank if category='customer'. |
| `phoneNumber` | `String` |  | Reporter phone number. Must be blank if category='customer'. |

## `RequestPasswordResetInput`

Input type for the RequestPasswordReset mutation.

| Field | Type | Default | Description |
|---|---|---|---|
| `baseUrl` | `String` |  | The URL from which the reset was requested. If supported, it is used as the base URL to generate the reset link in the email sent to the user. |
| `email` | `String` |  | The email requesting a password reset email. Provide either this or the userNumber. |
| `userNumber` | `String` |  | The number of the user requesting a password reset email. Provide either this or the email. |

## `RequestPrintedBillInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `billingDocumentId` | `ID!` |  | The ID of the billing document to request a printed bill for. |

## `RequestRepaymentInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number for the requested ledger's account. |
| `amountInMinorUnit` | `Int!` |  | The amount to be repaid. |
| `idempotencyKey` | `String!` |  | Unique constraint to prevent duplicate requests. |
| `instructionReference` | `String` |  | The instruction that should be used for transferring money to the customer. This field is required if method is not provided. If both are specified, this will be preferred over the method input. |
| `ledgerNumber` | `String` |  | The ledger number from which the repayment will be requested. |
| `method` | `RequestableRepaymentMethod` | `null` | The method by which the money will be transferred to the customer. This field is required if instruction_reference is not provided. |
| `reason` | `String` |  | The reason for the repayment. |
| `reasonCode` | `RepaymentReason` |  | The reason code classifying the repayment request. Defaults to PARTIAL_CREDIT_REFUND if not provided. |

## `RescindContractInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `NonEmptyString!` |  | The unique identifier of the contract to rescind. |

## `ResetPasswordMutationInput`

Input for resetting a password.

| Field | Type | Default | Description |
|---|---|---|---|
| `password` | `String!` |  |  |
| `token` | `String!` |  |  |
| `userId` | `String!` |  |  |

## `ResetUserPasswordInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `newPassword` | `String!` |  | The new password. |
| `token` | `String!` |  | The token from the presigned url. |
| `userId` | `String!` |  | A base64 bytestring representing the user's unique id. |

## `RestorePreviousAgreementInput`

Required information for restoring the agreement that was in place before a rescinded agreement.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `ID!` |  | The number of the account that the agreement rescission belongs to. |
| `number` | `ID!` |  | The number of the agreement rescission whose previous agreement should be restored. |
| `reason` | `String` |  | The reason for restoring the previous agreement. At most 512 characters. |

## `ResumeCollectionProcessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | Collection process number to resume. |
| `reason` | `String!` |  | Reason for resuming collection process. |

## `RetireCustomerAssetInput`

Input for retiring a customer asset

| Field | Type | Default | Description |
|---|---|---|---|
| `customerAssetId` | `ID!` |  | Customer asset ID. |
| `retiredAt` | `DateTime` |  | The date and time when the asset was retired (defaults to now if not provided). |

## `RetrieveSupplyAccountByCupsIdentifierInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `cups` | `String!` |  | The CUPS to look up. 22-character CUPS are accepted and normalised. |
| `marketType` | `CupsMarketType` |  | The market the CUPS is expected to belong to. When given, the lookup only matches a supply point in that market - a CUPS on supply in the other market returns null. |

## `ReverseEnrollmentInput`

Input required to reverse an enrollment (Join Supplier process).

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | The identifier of the enrollment process to reverse. |
| `reversalReason` | `String` |  | The reason for the reversal. |

## `ReverseLeaveSupplierInput`

Input required to reverse a LeaveSupplier journey.

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `NonEmptyID` |  | The ID of the LeaveSupplier process to reverse. |
| `reversalReason` | `String` |  | The reason for the reversal. |

## `RevokeAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `agreementId` | `ID!` |  | The ID of the agreement to be revoked. |
| `reason` | `String` |  | The reason for revoking the agreement. |

## `RevokeContractInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `NonEmptyString!` |  | The unique identifier of the contract to revoke. |

## `RevokePartnerUserAccessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `partnerUserNumber` | `String!` |  | The number of the partner user to delete. |

## `RevokeUserAccessFromBusinessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `businessId` | `ID!` |  | The ID of the business that will revoke access. |
| `roleCode` | `String!` |  | The code of the role that will be revoked. |
| `userNumber` | `String!` |  | The number of the user that will lose access. |

## `RichAddressInput`

A postal address. This data model is based on the structure used by Google's [libaddressinput library](https://github.com/google/libaddressinput)&mdash;so you can use it, or other libraries that use its data model and reference data, to accept input. All fields can be blank, except for ``country`` which must always be supplied. This type is the input equivalent of `RichAddressType`; all the fields here are semantically equivalent to fields there, except where documented.

| Field | Type | Default | Description |
|---|---|---|---|
| `administrativeArea` | `String` |  | Top-level administrative subdivision, e.g. US state, AU state/territory, NZ region, IT region, JP prefecture. |
| `country` | `String` |  | ISO 3166-1 alpha-2 code of the country this address belongs to, e.g. `AU`, `GB`, `JP`, `NZ`. |
| `deliveryPointIdentifier` | `String` |  | Identifier used by the local postal service for this address, e.g. AU DPID, GB postcode + Delivery Point Suffix, US Zip-9 + Delivery Point. This is the value that gets encoded in the barcode printed on the envelope by large-volume bulk mail providers. |
| `dependentLocality` | `String` |  | UK dependent localities, or neighbourhoods or boroughs in some other locations. |
| `geographicalId` | `String` |  | Identifier for this address in its territory's official address register, e.g. DAR ID in DK, UPRN in GB, G-NAF ID in AU. |
| `locality` | `String` |  | City or town portion of an address, e.g. US city, AU suburb/town, NZ suburb and city/town, IT comune, UK post town. |
| `name` | `String` |  | A personal name. |
| `organization` | `String` |  | The name of a business or organisation. |
| `postalCode` | `String` |  | Postal code (ZIP code in the US). |
| `sortingCode` | `String` |  | Sorting code, e.g. FR CEDEX code. This field is not used in many countries. |
| `streetAddress` | `String` |  | At most one of this field and `structured_street_address` can be supplied. This is a divergence from `RichAddressType.street_address`, where the field is always supplied; if `structured_street_address` is present, it's generated from that. |
| `structuredStreetAddress` | `GenericScalar` |  | At most one of this field and `street_address` can be supplied. ### `AU`: Australia The following keys may be present; all are optional. All keys have string values, and their meaning is the same as their aseXML counterparts. (Note that, unlike aseXML, all keys are provided at the top level, rather than being nested.) - `flat_or_unit_type` - `flat_or_unit_number` - `floor_or_level_type` - `floor_or_level_number` - `building_or_property_name` - `location_descriptor` - `lot_number` - `house_number_1` - `house_number_suffix_1` - `house_number_2` - `house_number_suffix_2` - `street_name` - `street_type` - `street_suffix` - `postal_delivery_type` - `postal_delivery_number_prefix` - `postal_delivery_number_value` - `postal_delivery_number_suffix` ### `IT`: Italy Unlike the countries above, these keys are not individually optional: if you supply a structured street address you must provide all three, otherwise use the single-line `street_address` field instead. - `street_type`: e.g. `Via`, `Corso`, `Piazza` - `street_name`: e.g. `Garibaldi` - `street_number`: e.g. `67` ### `JP`: Japan The following keys may be present; all are optional. If keys are empty, they may be omitted from the response entirely. - `chome` - `banchi` - `go` - `edaban` - `kana_building_name` - `kanji_building_name` - `building_number` - `room_number` - `address_code` - `physical_location_identifier` - `kana_company_name` - `kanji_company_name` ### `NZ`: New Zealand The following keys may be present; all are optional. If keys are empty, they may be omitted from the response entirely. - `flat_or_unit_type` - `flat_or_unit_number` - `floor_or_level_type` - `floor_or_level_number` - `property_name` - `building_name` - `house_number_1` - `house_number_suffix_1` - `house_number_2` - `house_number_suffix_2` - `street_prefix` - `street_name` - `street_type` - `street_suffix` - `rural_delivery_number` - `mailtown` - `postal_delivery_type` - `postal_delivery_location` - `postal_delivery_number_prefix` - `postal_delivery_number_value` - `postal_delivery_number_suffix` ### `US`: United States The following keys may be present; all are optional. If keys are empty, they may be omitted from the response entirely. - `primary_number` - `primary_name_prefix_dir` - `primary_name` - `primary_name_suffix` - `primary_name_suffix_dir` - `secondary_name` - `secondary_number` |
| `subAdministrativeArea` | `String` |  | Second-level administrative subdivision, e.g. US county. Only populated for addresses in countries where this concept is relevant. For all other countries this field will be blank. |

## `RiskListItemInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `identifierTypeName` | `String!` |  | The type of the risk identifier to be added or removed from the risk list. |
| `identifierValue` | `String!` |  | The value of the risk identifier to be added or removed from the risk list. |
| `reason` | `String` |  | The reason the risk identifier is being added to the risk list. Ignored when removing items from the risk list. |
| `validTo` | `DateTime` |  | The date and time until which the risk identifier is valid. If not provided, the risk identifier will be valid indefinitely. |

## `RunAgreementRolloverInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementRolloverNumber` | `String!` |  | Number of the agreement rollover that is going to be executed. |

## `SEPADirectDebitDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountHolder` | `String!` |  | The name of the account holder. |
| `bankCode` | `String!` |  | The bank code of the bank account. |
| `branchCode` | `String!` |  | The branch code of the bank account. |
| `countryCode` | `String!` |  | The country code of the bank account. |
| `fingerprint` | `String` |  | The unique digital identifier of this bank account. |
| `lastFourDigits` | `String!` |  | The last four digits of the IBAN. |

## `SMSContentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `body` | `String!` |  | The SMS message body. |
| `fromNumber` | `String!` |  | The sender phone number. |
| `toNumber` | `String!` |  | The recipient phone number. |

## `SalesChannelByCodeInput`

Input for retrieving a sales channel by its code.

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The code of the sales channel to retrieve. |

## `SalesDetailsInput`

Input type for specifying sales details.

| Field | Type | Default | Description |
|---|---|---|---|
| `salesRecord` | `SalesRecordInput!` |  | The sales record associated with the contract. |

## `SalesFunnelInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `funnelCode` | `String!` |  | The code of the funnel to get the schema for. |

## `SalesFunnelsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `funnelType` | `FunnelTypeChoices!` |  | The type of the funnels to get the schema for. |
| `includeDeprecated` | `Boolean` | `false` | Whether to include deprecated fields in the schema. |

## `SalesInformationInput`

Information about the sale to associate with the account.

| Field | Type | Default | Description |
|---|---|---|---|
| `affiliateSessionId` | `String` |  | Optional ID of the affiliate session. |
| `offerGroupIdentifier` | `NonEmptyString` |  | Unique identifier for the offer group. |
| `organisationNumber` | `String` |  | Optional number of the affiliate organisation. |
| `referralCode` | `String` |  | The referral code used by the customer when signing up. |
| `salesChannel` | `String` |  | Sales channel. |
| `salesRecordIdentifier` | `UUID` |  | Optional identifier of an existing sales record. When provided, the other sales information fields are ignored. |
| `urn` | `String` |  | Unique reference number. |

## `SalesInteractionAdditionalContactDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String` |  | The email address of the contact. An email address or a phone number is required. |
| `familyName` | `String!` |  | The family name of the contact. |
| `givenName` | `String!` |  | The given name of the contact. |
| `nationalId` | `String` |  | The national ID of the contact. Some clients require it. It must differ from the account holder's national ID. |
| `phoneNumber` | `String` |  | The mobile phone number of the contact. An email address or a phone number is required. |
| `role` | `SalesInteractionAdditionalContactRole!` |  | The role of the contact. It must be one of the lead contact roles available to this client. |

## `SalesInteractionProductComponentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `productCode` | `ID!` |  | Product code. |
| `quotingParams` | `[SalesInteractionProductFieldValueInput!]!` |  | Product field answers for this product. Omit a checkbox that was left unticked, and omit a field whose only allowed value is already fixed. |

## `SalesInteractionProductFieldValueInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | Quoting parameter code. |
| `value` | `String!` |  | The field's value, as entered. |

## `SalesInteractionQuotingParametersInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `productComponents` | `[SalesInteractionProductComponentInput!]!` |  | Product components and the quoting parameters used to price them. |
| `quotePeriodEndDatetime` | `DateTime` |  | End of the quote period for every product in this offering. Defaults to one year after the start when omitted. |
| `quotePeriodStartDatetime` | `DateTime` |  | Start of the quote period for every product in this offering. Defaults to the start of the current day when omitted. |
| `terms` | `[QuotingTermInput!]` |  | The contract terms to apply to the quote. |

## `SalesInteractionSupplyPointInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The supply point ID. |
| `industryData` | `[SupplyPointIndustryDataInput!]` |  | Submitted industry data for the supply point, which skips the industry fetch entirely. Each code must be a field configured for the supply point's market, and together they must cover every field the market requires. |
| `marketName` | `String!` |  | The product's market name. |
| `quotingRates` | `[QuotingRateScheduleInput!]` |  | The rates to quote for this supply point, grouped by the period they apply over. |

## `SalesRecordInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `affiliateOrganisationName` | `String` |  | The name of the affiliate organisation associated with the sales record. |
| `opportunityNumber` | `String` |  | The opportunity code associated with the sales record. |
| `salesChannel` | `String` |  | The sales channel associated with the sales record. |

## `SaveCreditCheckOutcomeInput`

The credit check outcome to validate and persist.

| Field | Type | Default | Description |
|---|---|---|---|
| `entityReference` | `EntityReferenceInput!` |  | Reference identifying the Kraken entity an outcome belongs to. |
| `financialParameters` | `FinancialParametersInput` |  | Optional financial parameters derived from the outcome. |
| `metadata` | `CreditCheckMetadataInput!` |  | Metadata about the credit check: agency, type, timing, and identifiers. |
| `outcome` | `CreditCheckOutcomeDataInput!` |  | Decision and risk classification returned by the agency. |
| `rawPayload` | `CreditCheckRawPayloadInput` |  | Optional raw request and response payloads for audit purposes. |
| `scores` | `CreditScoresInput` |  | Optional numeric scores returned by the agency. |

## `SaveLeadLegalEntityInput`

The legal entity to link to a business lead: either an existing one, or a new draft one to create. Exactly one of `existingLegalEntity` and `newLegalEntity` must be given.

| Field | Type | Default | Description |
|---|---|---|---|
| `existingLegalEntity` | `LeadExistingLegalEntityInput` |  | An existing legal entity to link, updating it first if details are given. |
| `leadNumber` | `String!` |  | The number of the lead to link the legal entity to. |
| `newLegalEntity` | `DraftLegalEntityDetailsInput` |  | The details of a new draft legal entity to create and link. |

## `SchemeLabelInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `reference` | `String!` |  | The unique reference to the scheme. |
| `value` | `String!` |  | The value for the scheme. |

## `SearchCriteriaInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `ID` |  | The ID of the internal company to retrieve. |

## `SearchExternalReferralsInput`

Filters for searching external referrals. Give at least one filter. Only referrals that match every given filter are returned. A list filter matches referrals with any of its values, and can hold at most 100 values.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumbers` | `[String!]` |  | The numbers of the accounts of the party held in Kraken. At most 100. |
| `createdAfter` | `DateTime` |  | Only return referrals created after this time (exclusive). A time without a timezone is read as local time. |
| `externalReferences` | `[String!]` |  | The identifiers of the party held in the external system. At most 100. |
| `externalStatus` | `ReferralStatus` |  | The status of the referral for the external party. |
| `referralSchemeCodes` | `[String!]` |  | The codes of the referral schemes. At most 100. |
| `referralUuids` | `[UUID!]` |  | The UUIDs of the external referrals. At most 100. |
| `status` | `ReferralStatus` |  | The status of the referral for the party held in Kraken. |

## `SearchLeadFilters`

| Field | Type | Default | Description |
|---|---|---|---|
| `email` | `String` |  | The email address to be used for the lead. |
| `nationalId` | `String` |  | The national ID of the lead. |
| `telephone` | `String` |  | The telephone number to be used for the lead. |

## `SecurityDepositInput`

Input type for security deposit details. This is used to set up a security deposit as part of the enrollment process.

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `Int!` |  | The amount of the security deposit. |
| `key` | `NonEmptyString!` |  | The idempotency key used to identify the security deposit. |
| `reason` | `NonEmptyString!` |  | The reason for the security deposit. |

## `SelectChargePointMakeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectChargePointVariantInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectDeviceTypeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectFromListInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectInverterMakeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectProductsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `partial` | `Boolean` |  | Whether the `selectedQuotedProductIds` only contain a subset of all quoted supply points for the given `quoteCode`. Defaults to `false`, i.e. `selectedQuotedProductIds` must contain a quoted product ID for every quoted supply point in the quote. |
| `quoteCode` | `String!` |  | Quote code. |
| `selectedQuotedProductIds` | `[ID!]!` |  | IDs of the quoted products to be selected. |

## `SelectUserVehicleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectVehicleMakeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectVehicleOrChargePointInput`

Options for selecting the user's vehicle or charge point.

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedIntegration` | `SelectIntegrationChoices` | `null` | User selected integration option. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SelectVehicleVariantInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `selectedOption` | `ID!` |  | The ID of the selected option from the list. |
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `SendAgreementRescissionMessageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `ID!` |  | The number of the agreement rescission for which the message will be sent. |

## `SendInkOutboundMessageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `newMessage` | `InkSendMessageInput!` |  | The message to send. |
| `replyToMessageRelayId` | `ID` |  | The relay ID of the message we want to reply to. Required for WhatsApp messages. |
| `shouldCloseConversation` | `Boolean` |  | Whether to close the conversation. |
| `useFullReplyThread` | `Boolean` | `false` | Whether to attach the full reply thread to an email reply. |

## `SendRetentionOfferGroupInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementRolloverNumber` | `String!` |  | Number of the agreement rollover to send the retention offer group for. |

## `SendTrustpilotReviewInvitationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the account the review invitation relates to. |
| `sendAt` | `DateTime` |  | The datetime at which Trustpilot should send the invitation. If omitted, the invite will be sent at 8am the following day. |
| `templateId` | `String` |  | The id of the Trustpilot template to use for the invitation. If omitted, Trustpilot will fall back to a default template for the client's language (not the account user's preferred language. If the template id is wrong, Trustpilot will not send the email, and you won't be notified of an error. |
| `userId` | `ID!` |  | The id of the account user to send the review invitation to. |

## `SendVerificationEmailInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number associated with the email address. |
| `accountUserNumber` | `String` |  | The account user whose email address is being verified. |
| `email` | `String!` |  | The email address to be verified. |

## `SetLoyaltyPointsUserInput`

The input type for setting the Loyalty Points user.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `newLoyaltyPointsUserId` | `String!` |  | The account user receiving the points. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `SetOpportunityOutcomeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `opportunityNumber` | `ID` |  | The unique number of the opportunity. |
| `outcome` | `OpportunityOutcome` | `null` | The opportunity final outcome. |

## `SetPaymentPreferenceInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `fromDate` | `Date!` |  | The date from which this method is preferred. |
| `ledgerNumbers` | `[String]!` |  | The ledgers for which this is the preference. |
| `paymentMethod` | `String!` |  | The ID of the preferred payment method for automatic preferences. |

## `SetQuoteConfigurationRatesRequestErrorsInput`

Input for setting errors on a quote configuration rates request.

| Field | Type | Default | Description |
|---|---|---|---|
| `errors` | `[RateRequestedErrorInput]!` |  | The list of rate request errors to store. Pass an empty list for a successful response. |
| `ratesRequestIdentifier` | `UUID!` |  | The identifier of the rates request to update. |

## `SetScheduleCollectionMethodInput`

Input type for setting a payment schedule's collection method. Requires an `account_number`, `schedule_id`, `payment_method_id` and `from_date`.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number the schedule belongs to. |
| `fromDate` | `Date!` |  | The date from which the payment method should take effect. |
| `paymentMethodId` | `ID!` |  | The ID of the payment method to use for collection. |
| `scheduleId` | `ID!` |  | The ID of the schedule whose collection method will be updated. |

## `SetUpDirectDebitInstructionForBusinessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bankDetails` | `BankDetailsInput!` |  | The details with which to set up the instruction (these will be sent to the vendor). |
| `businessId` | `ID!` |  | The business ID. |
| `validFrom` | `DateTime!` |  | The date-time that the instruction is valid from. |

## `SetUpDirectDebitInstructionFromStoredDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the account. |
| `ledgerNumber` | `String!` |  | The number of the ledger on which the instruction should be created. |
| `owners` | `[OwnerInput]` |  | The owners of the financial account this instruction represents. |
| `storedPaymentMethodDetailsReference` | `String!` |  | Reference returned when storing bank details (StoredPaymentMethodDetails.reference). |
| `validFrom` | `DateTime!` |  | The date-time that the instruction is valid from. |

## `SetUpDirectDebitInstructionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the account. |
| `bankDetails` | `BankDetailsInput!` |  | The details with which to set up the instruction (these will be sent to the vendor). |
| `ledgerNumber` | `String` |  | The number of the ledger on which the instruction should be created. |
| `owners` | `[OwnerInput]` |  | The owners of the financial account this instruction represents. |
| `useForAutomatedPayments` | `Boolean` |  | Set newly created payment instruction as the active payment preference. |
| `validFrom` | `DateTime!` |  | The date-time that the instruction is valid from. |

## `SmartControlInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `action` | `SmartControlAction!` |  | The smart control action, i.e. suspend or unsuspend. |
| `deviceId` | `ID!` |  | The ID of the device. |

## `SmartFlexDevicePreferencesInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `ID!` |  | The ID of the device. |
| `mode` | `PreferencesModeChoices!` |  | The mode of the schedule. |
| `schedules` | `[PreferencesScheduleInput]!` |  | The schedule with the preference details. |
| `unit` | `PreferencesUnitChoices!` |  | The unit of the min and max values in the preferences schedule. |

## `SolarSimulatorDirectSaleDirectSaleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `cups` | `String` |  | CUPS of the direct sale as saved in Chipiron. |
| `dni` | `String` |  | DNI of the direct sale as saved in Chipiron. |
| `financedYears` | `Int` |  | Financed years of the direct sale as saved in Chipiron. Required if payment_type is 'financed'. |

## `SolarSimulatorDirectSaleInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `address` | `SolarSimulatorLeadAddressInput` | `null` | Address of the lead saved in chipiron. |
| `details` | `SolarSimulatorLeadDetailsInput` | `null` | Details of the lead saved in chipiron. |
| `directSale` | `SolarSimulatorDirectSaleDirectSaleInput` | `null` | Direct sale details saved in chipiron. |
| `email` | `String` |  | Email of the lead as saved in Chipiron. |
| `firstName` | `String` |  | Name of the lead as saved in Chipiron. |
| `lastName` | `String` |  | Surname of the lead as saved in Chipiron. |
| `phone` | `String` |  | Phone number of the lead as saved in Chipiron. |

## `SolarSimulatorLeadAddressInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `fullAddress` | `String` |  | Street of the lead as saved in Chipiron. |
| `houseType` | `String` |  | House type of the lead as saved in Chipiron. |

## `SolarSimulatorLeadDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `battery` | `String` |  | Battery of the lead as saved in Chipiron. |
| `consumption` | `Int` |  | Consumption of the lead as saved in Chipiron. |
| `numberOfPanels` | `Int` |  | Number of panels of the lead as saved in Chipiron. |
| `paymentType` | `String` |  | Payment type of the lead as saved in Chipiron. |
| `roofSize` | `Float` |  | Roof size of the lead as saved in Chipiron. |
| `solarWallet` | `String` |  | Solar wallet of the lead as saved in Chipiron. |
| `vehicleCharger` | `String` |  | Vehicle charger of the lead as saved in Chipiron. |

## `SolarSimulatorLeadInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `address` | `SolarSimulatorLeadAddressInput` | `null` | Address of the lead saved in chipiron. |
| `details` | `SolarSimulatorLeadDetailsInput` | `null` | Details of the lead saved in chipiron. |
| `email` | `String` |  | Email of the lead as saved in Chipiron. |
| `firstName` | `String` |  | Name of the lead as saved in Chipiron. |
| `lastName` | `String` |  | Surname of the lead as saved in Chipiron. |
| `phone` | `String` |  | Phone number of the lead as saved in Chipiron. |

## `StartCollectionProcessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number for the collection process. |
| `billingDocumentIdentifier` | `String` |  | Identifier for billing document, required only for billing document level collection process. |
| `configCode` | `String!` |  | Collection process config code. |
| `ledgerNumber` | `String` |  | Ledger number, required only for ledger level collection process. |

## `StartCustomerVerificationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `brandCode` | `String!` |  | The code for the brand that transactional trigger will use. |
| `userNumber` | `String!` |  | The number of the user that needs verification. |
| `verificationType` | `CustomerVerificationType!` |  | The type of verification to start. |

## `StartGroupedCollectionProcessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number that the previous collection process must belong to. |
| `configCode` | `String!` |  | Collection process config code. |
| `previousCollectionProcessNumber` | `String!` |  | Number of an existing collection process to group with the newly created one. |

## `StartReAuthenticationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number associated with the device. |
| `deviceId` | `String!` |  | The ID of the device to re-authenticate. |
| `propertyId` | `Int!` |  | The property where the device is located/charged. |

## `StartSmartFlexOnboardingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account to which the device should be registered. |
| `propertyId` | `Int!` |  | The property where the device is located/charged. |

## `StopAutomatedPaymentsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `fromDate` | `Date!` |  | The date from which automated payments should not be collected. |
| `ledgerNumbers` | `[String]!` |  | The ledgers for which this is the preference. |

## `StoreBankDetailsForLeadInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bankDetails` | `BankDetailsInput!` |  | The bank account details to store. |
| `leadNumber` | `String!` |  | The unique number of the lead to store bank details for. |
| `paymentCommsDeliveryPreference` | `PaymentCommsDeliveryPreferenceChoices` |  | The preferred delivery method for payment communications. |

## `StoreDirectDebitPaymentMethodDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `bankDetails` | `BankDetailsInput!` |  | The details with which to set up the instruction (these will be sent to the vendor). |
| `ledgerNumber` | `String` |  | The number of the ledger on which the instruction should be created. |

## `StorePaymentInstructionInput`

The input for storing a new payment instruction created through the embedded process.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `instructionType` | `PaymentType!` |  | The type of the new payment instruction. |
| `ledgerNumber` | `String` |  | **WARNING: Will be mandatory in future versions** The number of the ledger to which the instructions will be linked. |
| `setupChannel` | `SetupChannel` |  | The channel the payment method was set up through. |
| `useForAutomatedPayments` | `Boolean` |  | Set newly created payment instruction as the active payment preference. |
| `validFrom` | `DateTime` |  | The datetime from which the instruction is vaild. If not specified, defaults to the current datetime. |
| `vendorReference` | `String!` |  | The vendor's reference for this payment method. |

## `SubjectAdditionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `NonEmptyString!` |  | The account number of the account to add as a subject. |
| `effectiveFrom` | `Date!` |  | The date from which the account becomes a subject. A date on or before today is only accepted if the membership does not overlap a period when the contract had terms. |
| `effectiveTo` | `Date` |  | The date on which the account's subject membership ends. Defaults to the contract's end date when omitted. |

## `SubjectRemovalInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `NonEmptyString!` |  | The account number of the subject account to remove. |

## `SubjectUpdateInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `NonEmptyString!` |  | The account number of the subject account to update. |
| `effectiveFrom` | `Date!` |  | The start date of the account's subject membership. When it differs from the existing date and either is on or before today, the period between them must not overlap a period when the contract had terms. |
| `effectiveTo` | `Date` |  | The new end date of the account's subject membership. Omit to keep the existing end date (or default to the contract's end date). When it differs from the existing end and either is on or before today, the period between them must not overlap a period when the contract had terms. |

## `SubmitSupplyPointReadingsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `ID!` |  | The market-specific supply point identifier. |
| `marketName` | `String!` |  | The market in which the supply point exists. |
| `readingType` | `ReadingTypes!` |  | The type of readings being submitted. |
| `readings` | `[SupplyPointReadingInput]!` |  | Readings to submit to Amphio. |

## `SuccessfulPaymentDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PaymentActionIntentOneOfInput!` |  | The payment action intent details that identify the target for this payment. |
| `amount` | `Int!` |  | The payment amount in the minor unit of currency. |
| `customerReference` | `String` |  | The description of the payment, as shown to the customer. |
| `paymentDate` | `Date!` |  | The date when the payment was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payment. |
| `reference` | `String!` |  | The reference used to uniquely identify this payment. |
| `succeededAt` | `DateTime!` |  | The timezone aware datetime when the payment succeeded. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payment entered the reported state. |

## `SuccessfulPayoutDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `actionIntent` | `PayoutActionIntentInput!` |  | The payout action intent details that identify the target for this payout. |
| `amount` | `Int!` |  | The payout amount in the minor unit of currency. |
| `customerReference` | `String!` |  | The description of the payout, as shown to the customer. |
| `paymentDate` | `Date!` |  | The date when the payout was made. |
| `paymentMethod` | `PaymentMethodInput!` |  | The details of the payment method used for this payout. |
| `paymentUuid` | `String` |  | If this payout is a refund, the Kraken-assigned UUID of the payment being refunded. |
| `reference` | `String!` |  | The reference used to uniquely identify this payout. |
| `succeededAt` | `DateTime!` |  | The timezone aware datetime when the payout succeeded. |
| `timestamp` | `DateTime!` |  | The timezone aware datetime when the payout entered the reported state. |

## `SupplyPoint`

| Field | Type | Default | Description |
|---|---|---|---|
| `annualConsumption` | `Float` |  | Last year energy consumption. |
| `contractualMaxPower` | `[Decimal]` |  | List max power values per each period. |
| `cups` | `String` |  | Supply point CUD code. |
| `productId` | `Int` |  | Chosen product id. |
| `type` | `String` |  | Whether supply point is gas or electricity. |

## `SupplyPointIdentifierInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The external identifier of the supply point. |
| `marketName` | `SupplyPointMarketName!` |  | The market the supply point belongs to. |

## `SupplyPointIdentifierToMarketNameMappingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `marketName` | `NonEmptyString!` |  | Name of the market (GBR_ELECTRICITY, AUS_ELECTRICITY, etc...). |
| `supplyPointExternalIdentifier` | `NonEmptyString!` |  | Supply point identifier (NMI, MPAN, MPRN, etc...). |

## `SupplyPointIndustryDataInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | Field code from the client supply-point field configuration. Nested fields use a dotted path, for example 'contracted_powers.period_1'. |
| `value` | `String!` |  | Stored value for the field. Choice fields take the configured value, not the display label. Omitted fields keep the value fetched from industry. |

## `SupplyPointIndustryDataItemInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `code` | `String!` |  | The field definition code, as returned by `supplyPointFieldDefinitions`. Dotted codes such as 'contracted_powers.period_1' are sent flat; the server nests them. |
| `value` | `String` |  | The value for the field, in the same form `SupplyPointIndustryDataItemType.rawValue` returns: the stored value of a choice rather than its label, `true` / `false` for a boolean, and an ISO date. Omit or send null to store no value. |

## `SupplyPointInfoInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The supply points external identifier. |
| `marketName` | `String!` |  | The market of the supply point. |

## `SupplyPointReadingInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String` |  | Optional device identifier. |
| `direction` | `Direction!` |  | Direction of utility flow. |
| `intervalEnd` | `DateTime!` |  | Exclusive end of the reading interval. |
| `intervalStart` | `DateTime!` |  | Inclusive start of the reading interval. |
| `quality` | `Quality!` | `ESTIMATE` | Quality of the reading. |
| `registerId` | `String` |  | Optional register identifier. |
| `source` | `ManualMeterReadingSource!` | `CLIENT` | How the reading was obtained. |
| `units` | `Units!` |  | Units for the reading value. |
| `value` | `Decimal!` |  | The reading value. |

## `SupplyPointSecurityDepositInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `depositInput` | `SecurityDepositInput!` |  | The security deposit input for the supply point. |
| `externalIdentifier` | `NonEmptyString!` |  | The external identifier number of the supply point. |
| `marketName` | `NonEmptyString!` |  | The name of the market of the supply point. |

## `SupplyPointTaxAdjustmentInput`

Input type for a supply point tax adjustment.

| Field | Type | Default | Description |
|---|---|---|---|
| `adjustmentType` | `String!` |  | The type of tax adjustment (e.g., EXEMPTION, REDUCTION). |
| `effectiveFrom` | `DateTime!` |  | When this adjustment becomes effective. |
| `effectiveTo` | `DateTime` |  | When this adjustment ends (null if open-ended). |
| `qualifyingUsage` | `Decimal!` |  | The proportion of usage that qualifies for the adjustment (0-1). |
| `supplyPointId` | `ID!` |  | The ID of the supply point. |
| `taxCategory` | `String!` |  | The tax category for this adjustment. |
| `taxSubcategory` | `String` |  | The tax subcategory for this adjustment. |

## `SwitchAccountToVariablePaymentScheduleInput`

Input type for switching an account to a variable payment schedule. Requires an `account_number` and `ledger_number` to be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Number of the account for which to update the schedule. |
| `cancelConflictingSchedules` | `Boolean` | `false` | If true, any conflicting future payment schedules on the ledger will be deleted before creating the new variable schedule. |
| `ledgerNumber` | `String!` |  | Number of the ledger associated with the current payment schedule. |
| `note` | `String` |  | A note to be added to the payment schedule to explain the change. |
| `targetChangeDate` | `Date` |  | The date from which the variable payment schedule should start. Defaults to today. |

## `TargetInput`

Input for specifying which target to query billing configurations for. Exactly one of account_number, portfolio_number, or ledger_id must be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | Account number. |
| `ledgerId` | `ID` |  | Supplementary ledger ID. |
| `portfolioNumber` | `String` |  | Portfolio number. |

## `TaxAdjustmentConfigurationInput`

Input type for the TaxAdjustmentConfiguration term.

| Field | Type | Default | Description |
|---|---|---|---|
| `adjustments` | `[SupplyPointTaxAdjustmentInput]` |  | List of supply point tax adjustments. |
| `isVariable` | `Boolean` |  | Whether the term is variable. |

## `TelephoneLeadType`

| Field | Type | Default | Description |
|---|---|---|---|
| `partnerReference` | `String` |  | the partner reference. |
| `source` | `String` |  | the name of the partner sending the lead. |
| `telephoneLead` | `String` |  | the telephone lead. |

## `TerminateAgreementInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementId` | `ID!` |  | The ID of the agreement to be terminated. |
| `reason` | `String` |  | The reason for terminating the agreement. |
| `terminateAt` | `DateTime!` |  | The date and time when the agreement should be terminated. |
| `terminatedAt` | `DateTime` |  | The datetime when the request to terminate was filed. Defaults to 'now'. |

## `TerminateContractInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `contractNote` | `ContractNoteInput` |  | Optional note to capture at the point of termination. |
| `identifier` | `NonEmptyString!` |  | The unique identifier of the contract to terminate. |
| `validToDate` | `IndustryMidnightAlignedDateField!` |  | The date until the contract remains valid. Must not be beyond the current contract end date. |
| `waiveExitFee` | `Boolean` | `false` | Whether to waive any exit fees associated with the contract or not. |

## `TerminateCreditTransferPermissionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `activeAt` | `DateTime` |  | Datetime when the credit transfer permission is valid. |
| `sourceLedgerNumber` | `String!` |  | Source ledger number of the credit transfer permission. |
| `targetLedgerNumber` | `String!` |  | Target ledger number of the credit transfer permission. |

## `TerminateSolarWalletRelationshipType`

| Field | Type | Default | Description |
|---|---|---|---|
| `sourceAccountNumber` | `String` |  | Source account number of the solar wallet ledger. |
| `targetAccountNumber` | `String` |  | Target account number of the electricity ledger. |
| `validTo` | `DateTime!` |  | Datetime when the solar wallet credit sharing ledger ends. |

## `TerminationFeeInput`

Input type for the TerminationFeeTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `marketConfigs` | `[TerminationFeeMarketConfigInput]` |  | Per-market fee configurations. Required unless the deprecated 'amount', 'feeType' and 'marketName' fields are provided instead. |

## `TerminationFeeMarketConfigInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `Decimal!` |  | The fee amount (in lowest currency unit). |
| `feeType` | `NonEmptyString!` |  | The type of termination fee. |
| `marketName` | `NonEmptyString!` |  | The market associated with this fee configuration. |

## `TimeOfUseOverrideInput`

Input type for the TimeOfUseOverrideTerm.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |

## `TimeSeriesEntryInput`

Input data to represent prices for particular moments and characteristics values.

| Field | Type | Default | Description |
|---|---|---|---|
| `params` | `JSONString` |  | All params that can be associated to the value. |
| `periodEnd` | `DateTime` |  | The value end of validity. Omit or set to null for an open-ended period. |
| `periodStart` | `DateTime!` |  | The value start of validity. |
| `recordedAt` | `DateTime` |  | When the time series entry was recorded, this value is only required if the parent time series' fixing strategy explicitly requires the input. In all other cases this field should be left null and let the backend set the value the timestamp of the mutation submissions. |
| `value` | `Decimal!` |  | The time series value. |
| `variant` | `VariantProfileInput` |  | All characteristics and schemes that can be associated to the value. |

## `TimeSeriesSpecificationEligibilityScheduleInput`

Input type for defining a time series specification eligibility schedule. This input type is used to specify the details of a time series specification eligibility schedule, including the associated product code, time series specification code, eligibility status, and effective period.

| Field | Type | Default | Description |
|---|---|---|---|
| `effectivePeriod` | `RateGroupEligibilityPeriodInput!` |  | The period during which this eligibility is effective. |
| `isEligible` | `Boolean!` |  | Indicates if the time series specification is eligible. |
| `productCode` | `String!` |  | The product code associated with the time series specification. |
| `supplyPointIdentifier` | `String` |  | The external identifier of the supply point this schedule targets. When omitted, the schedule targets all agreements for the product. |
| `timeSeriesSpecificationCode` | `String!` |  | The time series specification code. |

## `TrancheTargetConfigurationInput`

Input type for the TrancheTargetConfigurationType.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `targetMarketConfiguration` | `[TrancheTargetMarketConfigurationInput]` |  | The target market configurations for this tranche. |

## `TrancheTargetConfigurationTraitInput`

Input type for the TrancheTargetConfiguration trait.

| Field | Type | Default | Description |
|---|---|---|---|
| `targetMarketConfiguration` | `[TrancheTargetMarketConfigurationInput]` |  | The target market configurations for this tranche. |

## `TrancheTargetFeeInput`

Input type for creating a TrancheTargetFee contract term.

| Field | Type | Default | Description |
|---|---|---|---|
| `isVariable` | `Boolean` |  | Whether the term is variable. |
| `markets` | `[TrancheTargetFeeMarketInput]` |  | The per-market residual fees. |

## `TrancheTargetFeeMarketInput`

Input type for a single market's residual fee configuration.

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `Decimal` |  | The residual fee amount for this market. |
| `feeType` | `FeeType!` | `RESIDUAL_FEE` | The type of fee applied to this market. Defaults to RESIDUAL_FEE. |
| `marketIndexCode` | `String!` |  | The market index code associated with a fee type. |
| `marketName` | `String` |  | The name of the market this residual fee configuration applies to. |
| `unit` | `String` |  | The unit for the residual fee amount (e.g. '£/MWh'). |

## `TrancheTargetFeeTraitInput`

Input type for the TrancheTargetFee trait.

| Field | Type | Default | Description |
|---|---|---|---|
| `markets` | `[TrancheTargetFeeMarketInput]` |  | The per-market residual fees. |

## `TrancheTargetMarketConfigurationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `calculationPeriodFrequency` | `CalculationPeriodFrequency` |  | The frequency at which the calculation period is assessed. |
| `consumptionComparisonInterval` | `ConsumptionComparisonInterval` | `SINGLE` | The granularity at which metered consumption is compared against the base volume in the rate calculation. |
| `marketName` | `String` |  | The name of the market this target configuration applies to. |
| `useConsumptionForRate` | `Boolean` | `false` | Whether actual consumption should be used in the rate calculation. |
| `useResidualVolumeForRate` | `Boolean` | `false` | Whether residual volume should be used in the rate calculation. |

## `TransferLeadOpportunitiesInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `destinationLeadNumber` | `String!` |  | The number of the destination lead. |
| `sourceLeadNumber` | `String!` |  | The number of the source lead. |

## `TransferLedgerBalanceInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `amount` | `Int!` |  | The amount ( in lowest unit ) to transfer. If the amount is negative,the effect is reversed (the source ledger's balance increases and the destination ledger's balance decreases). |
| `note` | `String` |  | Optional short note about transfer reason. |
| `sourceAccountLedger` | `AccountLedgerInput!` |  | Account's ledger from which the requested amount is debited. |
| `targetAccountLedger` | `AccountLedgerInput!` |  | Account's ledger to which the requested amount is credited. |

## `TransferLoyaltyPointsBetweenUsersInput`

The input type for transferring Loyalty Points.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `points` | `Int!` |  | The number of Loyalty Points to transfer. |
| `receivingUserId` | `String!` |  | The account user receiving the points. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |
| `sendingUserId` | `String` |  | The account user sending the points. If not provided, the current viewer will be used. |

## `TriggerCollectionProcessMessageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `collectionProcessNumber` | `String!` |  | The unique number of the collection process. |
| `requiredChannel` | `CollectionProcessCommChannel` |  | When supplied, the channel that the comms step must be dispatched on. Persisted on the first call; a repeat call with a different value is logged but the persisted value wins. |
| `runAssessments` | `Boolean!` |  | Whether to run withdrawal and pause assessments just before sending. |
| `stepIdentifier` | `String!` |  | The identifier for the specific communication step. |

## `TriggerStandalonePaymentRequestInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `additionalData` | `JSONString` |  | Additional data to be included in the standalone payment request. |
| `adhocRecipient` | `AdHocRecipientInput` |  | AdHoc recipient detail to send standalone payment request to. |
| `billingDueDateOverride` | `Date` |  | Optional override for the bill due date on the billing document linked to the requested payment. |
| `expirationDate` | `Date` |  | Optional expiration date for the payment slip. If omitted, the request method's default expiration date is used. |
| `idempotencyKey` | `String!` |  | Unique identifier for triggering standalone payment request. |
| `recipientAccountUserNumber` | `String` |  | Kraken Account User number to send standalone payment request to. |
| `requestMethodCode` | `String!` |  | Code for standalone payment request method to use. |
| `requestedPaymentIdentifier` | `UUID!` |  | Requested payment unique identifier. |

## `UnarchiveKnowledgeDatabaseArticleInput`

Required information for unarchiving a Knowledge Database article.

| Field | Type | Default | Description |
|---|---|---|---|
| `articleId` | `Int!` |  | The ID of the article to unarchive. |

## `UnenrollAccountFromLoyaltyProgramInput`

The input type used to unenroll an account from the loyalty program.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to enroll. |
| `schemeCode` | `String` |  | The loyalty scheme to act on. Defaults to the only configured scheme. |

## `UnlinkInternalCompanyFromLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `internalCompanyId` | `ID!` |  | The internal company identifier. |
| `legalEntityId` | `ID!` |  | The legal entity identifier. |

## `UnlinkPartnerFromLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `legalEntityId` | `ID!` |  | The legal entity identifier. |
| `partnerBusinessId` | `ID!` |  | The partner identifier. |

## `UpdateAPIExceptionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number associated with this exception. If none is provided, the field won't be updated. |
| `assignedUserId` | `Int` |  | The ID of the user assigned to handle this exception.If no user is provided, no user will be assigned to the exception. |
| `category` | `APIExceptionCategories` | `null` | The new category. If none is provided, the field won't be updated. |
| `context` | `JSONString` |  | The new context. If none is provided, the field won't be updated. This will completely replace the existing context by the new one. |
| `id` | `Int!` |  | The ID of the API Exception that will be updated. |
| `keyDate` | `Date` |  | The new key date. If none is provided, the field won't be updated. |
| `operationsTeamId` | `Int` |  | The ID of an operations team to handle this exception. If no team is provided, no team will be assigned to the exception. |
| `priority` | `APIExceptionPriority` | `null` | The new priority. If none is provided, the field won't be updated. |
| `resolutionStatus` | `APIExceptionResolutionStatus` | `null` | The new resolution status. If none is provided, the field won't be updated. |
| `resolutionType` | `APIExceptionResolutionType` | `null` | The new resolution type. If none is provided, the field won't be updated. |
| `tags` | `[APIExceptionTags]` |  | The updated list of tags. If none is provided, the field won't be updated. |

## `UpdateAPIExceptionNoteInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `apiExceptionNoteId` | `ID!` |  | The ID of the API Exception note being updated. |
| `body` | `String!` |  | The body of the note. |

## `UpdateAccountBillingAddressInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number to be updated. |
| `billingInfo` | `CreateBillingAddress` | `null` | Billing details. |

## `UpdateAccountBillingDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number to be updated. |
| `billingInfo` | `CreateBillingDetailsInput` | `null` | Billing details. |

## `UpdateAccountBillingEmailInput`

Input fields for updating billing email for an account.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number for account. |
| `billingEmail` | `String` |  | The billing_email which can be up to 512 characters. Use null to unset billing_email. |

## `UpdateAccountBillingNameInput`

Input fields for updating the billing name for an account.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number for account. |
| `billingName` | `String` |  | The billing name for the account. If omitted, null, or empty, the existing billing name is preserved; this mutation cannot clear the name. |
| `billingSubName` | `String` |  | The billing sub name for the account, used when the name needs to be split across multiple lines. If omitted, null, or empty, the existing billing sub name is preserved; this mutation cannot clear the sub name. |

## `UpdateAccountPaymentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number to be updated. |
| `address1` | `String` |  | Billing address line 1. |
| `address2` | `String` |  | Billing address line 2. |
| `address3` | `String` |  | Billing address line 3. |
| `city` | `String` |  | Billing address city. |
| `electricityIban` | `String` |  | Electricity payment instruction IBAN details. |
| `gasIban` | `String` |  | Gas payment instruction IBAN details. |
| `holderName` | `String` |  | The payment instruction holder's name. |
| `postcode` | `String` |  | Billing address postcode. |

## `UpdateAccountReferralStatusInput`

Required information for updating the status of an account referral

| Field | Type | Default | Description |
|---|---|---|---|
| `note` | `String` |  | Optional note to store against the referral record. |
| `referralId` | `Int!` |  | The ID of the account referral to update. |
| `status` | `ReferralStatus!` |  | The new status for the account referral. Status can only move forward: Pending -> Paid or Cancelled. |

## `UpdateAccountUserCommsPreferencesInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `emailFormat` | `EmailFormats` |  |  |
| `fontSizeMultiplier` | `Float` |  |  |
| `isOptedInMeterReadingConfirmations` | `Boolean` |  |  |
| `isOptedInToClientMessages` | `Boolean` |  |  |
| `isOptedInToOfferMessages` | `Boolean` |  |  |
| `isOptedInToRecommendedMessages` | `Boolean` |  |  |
| `isOptedInToSmsMessages` | `Boolean` |  |  |
| `isOptedInToThirdPartyMessages` | `Boolean` |  |  |
| `isOptedInToUpdateMessages` | `Boolean` |  |  |
| `isUsingInvertedEmailColours` | `Boolean` |  |  |
| `preferredHoldMusic` | `Songs` |  |  |

## `UpdateAccountUserCommsPreferencesMutationInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `clientMutationId` | `String` |  |  |
| `emailFormat` | `String` |  |  |
| `fontSizeMultiplier` | `Float` |  |  |
| `isOptedInMeterReadingConfirmations` | `Boolean` |  |  |
| `isOptedInToClientMessages` | `Boolean` |  |  |
| `isOptedInToOfferMessages` | `Boolean` |  |  |
| `isOptedInToRecommendedMessages` | `Boolean` |  |  |
| `isOptedInToSmsMessages` | `Boolean` |  |  |
| `isOptedInToThirdPartyMessages` | `Boolean` |  |  |
| `isOptedInToUpdateMessages` | `Boolean` |  |  |
| `isUsingInvertedEmailColours` | `Boolean` |  |  |
| `preferredHoldMusic` | `String` |  |  |

## `UpdateAccountUserInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `contactEmail` | `ContactEmailInput` |  | Add, change or remove one of the account user's contact email addresses. |
| `dateOfBirth` | `Date` |  |  |
| `details` | `[DetailsInputType]` |  | User details. |
| `email` | `String` |  |  |
| `familyName` | `String` |  |  |
| `firstFamilyName` | `String` |  | Customer's first family name. |
| `givenName` | `String` |  |  |
| `label` | `String` |  | A free text field to help identifying the customer (e.g. for a job title). |
| `landline` | `String` |  | Because this field is clearable, null and the empty string are treated differently; passing null or omitting the field leaves the value as-is, but explicitly passing an empty string clears this value. |
| `mobile` | `String` |  | Because this field is clearable, null and the empty string are treated differently; passing null or omitting the field leaves the value as-is, but explicitly passing an empty string clears this value. |
| `nif` | `String` |  | Customer's national ID number. |
| `pronouns` | `String` |  | How the user would like us to address them (e.g. 'she/her', 'they/them'). Because this field is clearable, null and the empty string are treated differently; passing null or omitting the field leaves the value as-is, but explicitly passing an empty string clears this value. |
| `secondFamilyName` | `String` |  | Customer's second family name. |
| `title` | `String` |  | The user's title. |
| `userId` | `String` |  | The user for whom to perform the update. This is only needed when using an Organisation role. |

## `UpdateAffiliateLinkInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `contactEmail` | `String` |  | The contact email for the link. |
| `contactName` | `String` |  | The contact name for the link. |
| `isBusiness` | `Boolean` |  | Is this link for business customers. |
| `landingUrl` | `String` |  | The landing URL for the link. |
| `linkId` | `ID!` |  | The id of the affiliate link that is going to be edited. |
| `organisationId` | `ID` |  | The organisation for whom to update the affiliate link for. |
| `subdomain` | `String` |  | Will be validated as follows: - should be at least two characters - should only contain (letters, numbers, and Hyphen) - should not contain bad words - should not contain any of the reserved words including: affiliates, api, business, click, consul, developer, friends, kraken, mail, sendgrid, tech, webhooks, www, www2 |
| `trainingStatus` | `String` |  | The training status for the link. |

## `UpdateAffiliateOrganisationInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `allowAlternativePaymentMethods` | `Boolean` |  | Is this partner allowed to specify payment methods other than Direct Debit in the import csv or API. |
| `canRegisterBusinessMeterPoints` | `Boolean` |  | Are meter point registrations limited for profile classes 1 and 2 for registrations from csv or API. |
| `canRegisterCustomersWithoutEmailAddress` | `Boolean` |  | Allow registration requests with customers without an email address. |
| `canRegisterPortfolioAccounts` | `Boolean` |  | Allow registration requests with exiting account user emails to add to the portfolio belonging to the account user. |
| `canRenewTariffs` | `Boolean` |  | Allow performing tariff renewals via API. |
| `canUseIvrSupportApi` | `Boolean` |  | Allow this partner access to the IVR support API (modify their own IVR handling through third party 'IVR Flow Editor'). |
| `contactEmail` | `String` |  | The primary contact email for the organisation, used to send notifications about API usage such as authentication and permissions. |
| `defaultAccountType` | `AccountTypeChoices` | `null` | Default Account Type. |
| `isFieldSalesOnlyProduct` | `Boolean` |  | Restrict to field-sales-only products? This is only allowed for the 'field-sales' and 'events' sales channels. |
| `name` | `String` |  | The name of the organisation. |
| `organisationId` | `ID!` |  | The organisation that is going to be edited. |
| `salesChannelCode` | `String` | `null` | Sales Channel Code. |
| `skipMeterPointAddressValidation` | `Boolean` |  | Allow this partner to skip validation that ensures all meter points belong to the same address. |

## `UpdateAgentAuxiliaryStatusInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `auxiliaryStatus` | `String!` |  | The auxiliary status string. |
| `supportUserEmail` | `String!` |  | The email address of the support user. |

## `UpdateAgreementPeriodInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | A code that uniquely identifies the account. |
| `agreementId` | `ID!` |  | A code that uniquely identifies the agreement. |
| `reason` | `String` |  | The reason for the change. |
| `validFrom` | `Date!` |  | The start date of the agreement. |
| `validTo` | `Date` |  | The end date of the agreement (exclusive). The agreement will end on midnight of this date, such that the previous day is the last day covered by this agreement. |

## `UpdateAgreementRescissionInput`

Required information for updating an agreement rescission.

| Field | Type | Default | Description |
|---|---|---|---|
| `failureReason` | `String` |  | The reason for failure if the rescission failed. |
| `number` | `ID!` |  | The number of the agreement rescission to update. |
| `status` | `AgreementRescissionStatus` |  | The new status for the agreement rescission. |

## `UpdateAgreementRolloverInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementRolloverNumber` | `String!` |  | Number of the agreement rollover that is going to be updated. |
| `expectedSendDate` | `Date` |  | The new expected send date for the agreement rollover. |
| `params` | `GenericScalar` |  | A JSON object containing additional parameters for the agreement rollover. Ensure it's properly encoded. |
| `renewProductCode` | `String` |  | The new product code for the agreement rollover. |
| `rolloverDate` | `Date` |  | The new rollover date for the agreement rollover. |
| `status` | `RolloverStatus` |  | The new status for the agreement rollover. |
| `suppressComms` | `Boolean` |  | Suppress Agreement Rollover communications. |
| `tags` | `[String]` |  | List of comma-separated tags to be set on the rollover. |

## `UpdateAutoTopUpAmountInput`

Input type for updating the schedule auto top up amount for for an account. Requires an `account_number`, `ledger_id` or `ledger_number`, and `payment_amount` to be provided.

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number to update the schedule auto top up amount for. |
| `ledgerNumber` | `String` |  | Specifies the ledger number associated with the current schedule for updates. |
| `paymentAmount` | `Int!` |  | The new auto-top-up amount for the payment schedule. |

## `UpdateBespokeRateItemInput`

Input for updating a bespoke rate item's price within a quote configuration.

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String!` |  | The unique identifier for the bespoke rate item to update. |
| `pricePerUnit` | `Decimal!` |  | The new price per unit for the bespoke rate item. |

## `UpdateBespokeRateScheduleInput`

Input for updating a bespoke rate schedule within a quote configuration.

| Field | Type | Default | Description |
|---|---|---|---|
| `identifier` | `String!` |  | The unique identifier for the bespoke rate schedule to update. |
| `items` | `[UpdateBespokeRateItemInput]!` |  | The items to update within this schedule. |

## `UpdateBoostChargeInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `action` | `UpdateBoostChargeAction!` |  | The boost action. |
| `deviceId` | `String!` |  | Device ID. |
| `endTime` | `DateTime` |  | When the boost charge should end. Must include a timezone offset, be a whole minute, be at least a minute in the future and be within 14 days. Ignored unless the action is `BOOST`. If combined with `targetSocPercentage`, the boost charge is refused with the `BC_ONLY_ONE_OF_END_TIME_OR_TARGET_SOC` reason. |
| `targetSocPercentage` | `Int` |  | The state of charge percentage (1-100) at which the boost charge should end. Ignored unless the action is `BOOST`, and cannot be combined with `endTime`. If it is not above the device's current state of charge, the boost charge is refused with the `BC_TARGET_SOC_NOT_ABOVE_CURRENT` reason. |

## `UpdateBusinessInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `businessBillingAddress` | `RichAddressInput` |  | The billing address for the business. A country must be supplied, and the address must be valid for that country. If omitted, the existing billing address is left unchanged. |
| `businessDetails` | `[BusinessDetailInput]` |  | Details for the business. |
| `businessId` | `ID!` |  | The business ID. |
| `businessLegalAddress` | `RichAddressInput` |  | The legal address for the business. A country must be supplied, and the address must be valid for that country. If omitted, the existing legal address is left unchanged. |
| `businessName` | `String` |  | The business' name. |
| `businessNumber` | `String` |  | The business' number. |
| `businessType` | `BusinessTypeOptions` |  | The company type of a business account. |

## `UpdateCampaignAccountExpiryDateInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `campaignSlug` | `String!` |  | The slug of the campaign to update. |
| `expiryDate` | `Date!` |  | The new expiry date for the active campaign account. |
| `note` | `String` |  | An optional note explaining why the expiry date is being updated. If not provided, a default note will be generated. |

## `UpdateCollectionProcessRecordLatestStepInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `String!` |  | The Collection Process Record Number. |
| `status` | `CollectionProcessStepStatus!` |  | The status of the step. |
| `stepIdentifier` | `String!` |  | The step identifier. |

## `UpdateCollectionProcessRecordToActiveInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalReference` | `String` |  | The reference code for the active flow. |
| `externalSourceName` | `String` |  | External system name. Defaults to KRAKEN_FLOW when omitted or null. |
| `number` | `String!` |  | The Collection Process Record Number. |

## `UpdateCollectionProcessRecordToCompleteInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `completionDetails` | `String` |  | The Completion details for the Collection Process. |
| `completionReason` | `CollectionProcessRecordCompletionTypeChoices` |  | The Completion reason for the Collection Process. |
| `number` | `String!` |  | The Collection Process Record Number. |

## `UpdateCommsDeliveryPreferenceInput`

Input fields for updating comms delivery preferences for an account

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  |  |
| `commsDeliveryPreference` | `CommsDeliveryPreference!` |  |  |

## `UpdateDCAProceedingInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `amount` | `Int` |  | Amount of debt. |
| `campaign` | `String` |  | The campaign. |
| `notes` | `String` |  | Notes for the commencement. |

## `UpdateDeviceGridExportInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String!` |  | Device ID. |
| `enabled` | `Boolean!` |  | Whether or not the device grid export is enabled. |

## `UpdateDocumentAccessibilityPreferenceInput`

Input fields for updating document accessibility preference for an account

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number for account. |
| `documentAccessibilityPreference` | `DocumentAccessibilityChoices` |  | Document accessibility preference option. Use null to reset to standard format. |

## `UpdateEnrollmentGroupHeaderInput`

The address or property that a supply point of a JoinSupplier process was enrolled with. Give the same value that was given for the supply point group at enrollment.

| Field | Type | Default | Description |
|---|---|---|---|
| `addressDetails` | `LifecycleAddressInput` |  | The address where the supply points to be supplied are located. |
| `property` | `ID` |  | The ID of the property where the supply points are located. |

## `UpdateEnrollmentInput`

Input required to update the supply points of a JoinSupplier process.

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `NonEmptyID!` |  | The unique number of the JoinSupplier process to update. |
| `supplyPointContextPayload` | `[UpdateEnrollmentSupplyPointInput!]!` |  | The changes to make, one for each supply point to update. |

## `UpdateEnrollmentSupplyPointInput`

The change to make to one supply point of a JoinSupplier process. The supply point is identified by `marketName` together with `externalIdentifier`. When the supply point has no external identifier yet, give an empty `externalIdentifier` and identify it by `marketName` together with `groupHeader`.

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The market identifier of the supply point. Give an empty string if the supply point has no external identifier yet. |
| `groupHeader` | `UpdateEnrollmentGroupHeaderInput` |  | The address or property the supply point was enrolled with. Needed only when `externalIdentifier` is empty. |
| `marketName` | `String!` |  | The market of the supply point. |
| `requestedSupplyStartDate` | `Date` |  | The new requested first day of supply. If not given, no change is made to the supply point. |

## `UpdateExternalReferralInput`

Required information for updating the statuses, params and note of an external referral

| Field | Type | Default | Description |
|---|---|---|---|
| `externalStatus` | `ReferralStatus` |  | The new status for the party held in the external system. Leave it out to keep the current status. Status can only move forward: Pending -> Paid or Cancelled. |
| `note` | `String` |  | A note to store against the referral. Leave it out to keep the current note, or give an empty string to clear it. |
| `params` | `ExternalReferralParamsInput` |  | Client-specific parameters to update. Each given parameter replaces its current value, and parameters that are left out or null keep their current values. |
| `referralUuid` | `UUID!` |  | The UUID of the external referral to update. |
| `status` | `ReferralStatus` |  | The new status for the party held in Kraken. Leave it out to keep the current status. Status can only move forward: Pending -> Paid or Cancelled. |

## `UpdateExtraDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `items` | `[ExtraDetailsItem]` |  | The keys and values to be updated. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update. |

## `UpdateIsChargingDurationCappedInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `deviceId` | `String!` |  | The ID of the device to update. |
| `enabled` | `Boolean!` |  | Whether to enable charging duration capping. |

## `UpdateKnowledgeDatabaseArticleFromTextInput`

Input fields for updating a text-based Knowledge Database article.

| Field | Type | Default | Description |
|---|---|---|---|
| `articleId` | `Int!` |  | The ID of the article to update. |
| `audience` | `ArticleAudience` |  | Whether the article is for internal or external consumption. Omit to leave the article's audience unchanged. |
| `brandCodes` | `[String!]` |  | The codes of the brands to associate with the article, replacing any existing ones. Omit to leave the article's brands unchanged, or provide an empty list to clear them. |
| `domainCodes` | `[String!]` |  | The codes of the domains to associate with the article, replacing any existing ones. Omit to leave the article's domains unchanged, or provide an empty list to clear them. |
| `tags` | `[String!]` |  | Metadata tags to attach to the article, replacing any existing ones. Omit to leave the article's tags unchanged, or provide an empty list to clear them. |
| `text` | `String` |  | The body text of the article. Omit to leave the article's body unchanged. |

## `UpdateLeadContactDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `consents` | `[ConsentTypeInput]` |  | Consents to be associated with this contact. |
| `contactAddress` | `RichAddressInput` |  | The address of the contact. |
| `email` | `String` |  | The email address of the contact. |
| `extraDetailItems` | `[ExtraDetailsItem]` |  | Extra details for the contact as key/value pairs. |
| `familyName` | `String` |  | The family name of the contact. |
| `givenName` | `String` |  | The given name of the contact. |
| `landlineNumber` | `String` |  | The landline phone number of the contact. |
| `nationalId` | `String` |  | The national ID. |
| `number` | `String` |  | The unique number of an existing contact to update. Omitted, null, or empty creates a new contact instead. |
| `phoneNumber` | `String` |  | The mobile phone number of the contact. |
| `preferredLanguage` | `String` |  | The preferred language of the contact as an ISO code (e.g. 'es-es'). |
| `roles` | `[LeadContactRoles]` | `null` | The roles of the contact. An empty list is invalid; a new contact requires at least one role. |

## `UpdateLeadContactsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `leadContacts` | `[UpdateLeadContactDetailsInput]!` |  | The contact changes to apply, one item per contact. Each item is processed independently: provide number to update an existing contact, or omit it to create a contact. |
| `leadNumber` | `String!` |  | The unique number of the lead whose contacts will be partially updated. |

## `UpdateLeadDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String` |  | The account number for the lead. |
| `businessNumber` | `String` |  | The number of the business the lead belongs to. Pass an empty string to unlink it. |
| `extraDetails` | `[ExtraDetailsItem]` |  | The funnel fields for the lead. |
| `leadNumber` | `String!` |  | The unique number of the lead to update. |

## `UpdateLeadStageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `currentStage` | `NonEmptyString!` |  | The current stage of the lead to validate the transition. |
| `leadNumber` | `String!` |  | The unique number of the lead to update. |
| `stage` | `String!` |  | The stage that the lead should be updated to. |

## `UpdateLeaveSupplierInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `futureBillingAddress` | `RichAddressInput` | `null` | Future billing address. |
| `idempotencyKey` | `String` |  | Optional idempotency key to prevent duplicate journey creation on retry. |
| `isHouseMove` | `Boolean` | `false` | Whether this leave supplier is part of a house move. |
| `marketData` | `LeaveSupplierMarketInputType` | `null` |  |
| `number` | `NonEmptyID` |  | The number of the LeaveSupplier process to update. |
| `subtype` | `LeaveSupplierSubType` | `null` | The type of leave supplier process to initiate. |

## `UpdateLeaveSupplierProcessInput`

Input required to update the supply points of a LeaveSupplier process.

| Field | Type | Default | Description |
|---|---|---|---|
| `number` | `NonEmptyID!` |  | The unique number of the LeaveSupplier process to update. |
| `supplyPointContextPayload` | `[UpdateLeaveSupplierProcessSupplyPointInput]!` |  | The changes to make, one for each supply point to update. |

## `UpdateLeaveSupplierProcessSupplyPointInput`

The change to make to one supply point of a LeaveSupplier process. The supply point is identified by `marketName` together with `externalIdentifier`.

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `NonEmptyID!` |  | The market identifier of the supply point. |
| `marketName` | `String!` |  | The market of the supply point. |
| `requestedSupplyEndDate` | `Date` |  | The new requested last day of supply. If not given, no change is made to the supply point. |

## `UpdateLegalEntityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `industryClassificationCodes` | `[String!]` |  | Full replacement of the industry classification codes for the legal entity. Mutually exclusive with industryClassificationCodesToAdd/ToRemove. |
| `industryClassificationCodesToAdd` | `[String!]` |  | Industry classification codes to add to the legal entity, incrementally. Mutually exclusive with industryClassificationCodes. |
| `industryClassificationCodesToRemove` | `[String!]` |  | Industry classification codes to remove from the legal entity, incrementally. Mutually exclusive with industryClassificationCodes. |
| `legalAddress` | `RichAddressInput` |  | The new legal address of the legal entity. |
| `legalEntityId` | `ID!` |  | The legal entity identifier. |
| `legalEntityType` | `LegalEntityTypeOptions` |  | The new type of legal entity. |
| `name` | `String` |  | The new name of the legal entity. |
| `primaryRegistrationNumber` | `String` |  | The new registration number deemed as primary for the legal entity. |
| `primaryTaxIdentifierNumber` | `String` |  | The new tax identifier number deemed as primary for the legal entity. |
| `secondaryRegistrationNumber` | `String` |  | The new registration number deemed as secondary for the legal entity. |
| `secondaryTaxIdentifierNumber` | `String` |  | The new tax identifier number deemed as secondary for the legal entity. |
| `tradingName` | `String` |  | The new trading name of the legal entity. |

## `UpdateMessageTagsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `messageRelayId` | `ID!` |  | The message to set the tags on. |
| `tagNames` | `[String!]!` |  | The tag names to set on the message. |
| `taggerCode` | `String!` |  | The tag code to set on the message. |
| `taggerVersion` | `String!` |  | The tag version to set on the message. |

## `UpdateNotesOnOpportunityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `notes` | `String!` |  | The note to update on the opportunity. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update the notes for. |

## `UpdateOfferGroupOnOpportunityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `offerGroupId` | `String!` |  | The identifier of the offer group for the opportunity. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity. |

## `UpdateOnSiteJobsVendorComplaintInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `status` | `OnSiteJobsVendorComplaintStatus!` |  | The new status of the vendor complaint. |
| `vendorComplaintId` | `UUID!` |  | The UUID of the vendor complaint to update. |

## `UpdateOpportunityAddressInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `address` | `RichAddressInput` |  | Pass an address to set it, null to clear it, or omit it to leave it unchanged. Mutually exclusive with useSameAddressAsBilling. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update. |
| `useSameAddressAsBilling` | `Boolean` |  | Use the lead's billing address. If no billing address exists, the opportunity address is cleared. Mutually exclusive with address. |

## `UpdateOpportunityAssignmentInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `assignedToAffiliateNumber` | `String` |  | The number of the affiliate organisation the opportunity is assigned to. |
| `assignedToTeamIdentifier` | `String` |  | The identifier of the team to assign the opportunity to. |
| `assignedToUserIdentifier` | `String` |  | The identifier of the user to assign the opportunity to. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update. |

## `UpdateOpportunityDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `addSupplyPoints` | `[LeadSupplyPoint]` |  | New supply points on the opportunity. |
| `address` | `RichAddressInput` |  | The new address for the opportunity. Pass null to clear it or omit it to leave it unchanged. |
| `extraDetails` | `[ExtraDetailsItem]` |  | The funnel fields for the opportunity. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update. |
| `removeSupplyPoints` | `[LeadSupplyPoint]` |  | Remove supply points on the opportunity. |

## `UpdateOpportunityProductSelectionInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `funnelCode` | `String!` |  | The funnel code for the opportunity's product selection. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update. |
| `productOfferingIdentifier` | `String` |  | The product offering to assign to the opportunity. Pass an identifier to set it, or null to clear it. |

## `UpdateOpportunitySalesDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `assignedToAffiliateNumber` | `String` |  | The number of the affiliate organisation the opportunity is assigned to. |
| `assignedToTeamIdentifier` | `String` |  | The identifier of the team to assign the opportunity to. |
| `assignedToUserIdentifier` | `String` |  | The identifier of the user to assign the opportunity to. |
| `creationSalesChannel` | `String` |  | The sales channel through which the opportunity was created. If omitted or null, this is set to None. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update. |

## `UpdateOpportunityStageInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `contactUpdateConfirmed` | `Boolean` |  | Confirm the contact detail changes reported for this transition. |
| `currentStage` | `NonEmptyString!` |  | The current stage of the opportunity. |
| `opportunityNumber` | `String!` |  | The unique number of the opportunity to update. |
| `stage` | `String!` |  | The stage that the opportunity should be updated to. |

## `UpdateOpportunitySupplyPointInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `externalIdentifier` | `String!` |  | The identifier of the supply point. |
| `industryData` | `[SupplyPointIndustryDataItemInput!]` |  | The enrollment values for the supply point, whether reported by industry validation or entered by the agent. Omit the values of fields that are not currently shown. |
| `marketName` | `SupplyPointMarketNameEnum!` |  | The market of the supply point. |

## `UpdateOpportunitySupplyPointsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `opportunityNumber` | `String!` |  | The number of the opportunity to attach the supply points to. |
| `supplyPoints` | `[UpdateOpportunitySupplyPointInput!]!` |  | The full set of supply points for the opportunity. Any supply point currently attached and not listed here is removed. |

## `UpdatePasswordInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `newPassword` | `String!` |  | New password. |
| `newPasswordConfirmed` | `String!` |  | Confirm new password. |
| `oldPassword` | `String!` |  | Old password. |

## `UpdatePortfolioOperationsTeamInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `operationsTeamId` | `ID!` |  | The ID of the operations team to assign to this portfolio. |
| `portfolioNumber` | `String!` |  | The portfolio number to update. |

## `UpdateProductPricesInput`

Rate group prices for a product.

| Field | Type | Default | Description |
|---|---|---|---|
| `periodEnd` | `DateTime` |  | The period for the price. |
| `periodStart` | `DateTime!` |  | The period for the price. |
| `prices` | `[RateGroupPricesInput!]!` |  | The rate group prices. |
| `product` | `String!` |  | The product code. |

## `UpdatePropertyAddressInput`

Input type for updating the address of an existing property.

| Field | Type | Default | Description |
|---|---|---|---|
| `address` | `RichAddressInput!` |  | The new address of the property using the rich address format. |
| `propertyId` | `ID!` |  | The ID of the property whose address should be updated. |

## `UpdatePurchaseInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number. |
| `clientParams` | `JSONString` |  | A JSON object containing client parameters to store on the purchase. |
| `marketParams` | `JSONString` |  | A JSON object containing market parameters to store on the purchase. |
| `purchaseId` | `ID!` |  | The purchase ID. |
| `saleItems` | `[ProductToPurchaseInput]!` |  | Products being purchased. |

## `UpdateQuoteConfigurationInput`

Input for updating a quote configuration.

| Field | Type | Default | Description |
|---|---|---|---|
| `expiresAt` | `DateTime` |  | Optional new expiry datetime for the quote configuration. |
| `extraDetails` | `[ExtraDetailInput]` |  | Optional extra detail field updates. |
| `forecastConsumptionEntries` | `[ForecastConsumptionEntryInput]` |  | Optional forecast consumption entries to partially update. |
| `quoteConfigurationNumber` | `String!` |  | The unique number of the quote configuration to update. |
| `quoteConfigurationRatesRequestIdentifier` | `UUID` |  | Optional identifier of a rates request to mark as responded. When provided, the quote configuration will be transitioned to IN_REVIEW. |
| `terms` | `[BespokeRateTermInput]` |  | Optional updated bespoke rate terms. |

## `UpdateSiteworksRequestInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `UUID!` |  | ID of the request. |
| `status` | `RequestStatus!` |  | Status to update this request to. |

## `UpdateUserInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `contactEmail` | `ContactEmailInput` |  | Add, change or remove one of the account user's contact email addresses. |
| `dateOfBirth` | `Date` |  |  |
| `details` | `[DetailsInputType]` |  | User details. |
| `email` | `String` |  |  |
| `familyName` | `String` |  |  |
| `givenName` | `String` |  |  |
| `label` | `String` |  | A free text field to help identifying the customer (e.g. for a job title). |
| `landline` | `String` |  | Because this field is clearable, null and the empty string are treated differently; passing null or omitting the field leaves the value as-is, but explicitly passing an empty string clears this value. |
| `mobile` | `String` |  | Because this field is clearable, null and the empty string are treated differently; passing null or omitting the field leaves the value as-is, but explicitly passing an empty string clears this value. |
| `pronouns` | `String` |  | How the user would like us to address them (e.g. 'she/her', 'they/them'). Because this field is clearable, null and the empty string are treated differently; passing null or omitting the field leaves the value as-is, but explicitly passing an empty string clears this value. |
| `title` | `String` |  | The user's title. |
| `userId` | `String` |  | The user for whom to perform the update. This is only needed when using an Organisation role. |

## `UserInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `String!` |  | The key of the user input, matching the key of the requested input. |
| `value` | `String!` |  | The value provided by the user for this input. |

## `UserInputRequiredInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `stepId` | `ID!` |  | The ID of the SmartFlex onboarding step to complete. |
| `userInput` | `[UserInput!]!` |  | A list of user input key-value pairs where each key should match the key of the requested input. |
| `wizardId` | `ID!` |  | The ID of the SmartFlex onboarding wizard. |

## `UtilityFiltersInput`

Filter measurements by the given utility parameters.

| Field | Type | Default | Description |
|---|---|---|---|
| `electricityFilters` | `ElectricityFiltersInput` | `null` | Filter measurements by electricity parameters. |
| `gasFilters` | `GasFiltersInput` | `null` | Filter measurements by gas parameters. |

## `ValidateAddressInput`

Input for the validateAddress mutation.

| Field | Type | Default | Description |
|---|---|---|---|
| `addressFieldDescriptorId` | `String!` |  | The descriptor identifier (ISO 3166-1 alpha-2 country code or custom key) that was used to render the address form. |
| `fieldGroups` | `[AddressFieldGroupInput!]!` |  | The submitted field groups with their values. |

## `ValidateAgreementRolloverInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `agreementRolloverNumber` | `String!` |  | Number of the agreement rollover that is going to be validated. |

## `ValidateEmailInput`

Input required to validate email address via Kickbox

| Field | Type | Default | Description |
|---|---|---|---|
| `checkUniqueness` | `Boolean` | `false` | Check if an email is already in use. |
| `email` | `String!` |  | The user's email address. |

## `ValidatePhoneNumberInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `phoneNumber` | `String!` |  | The user's phone number. |

## `ValidateSupplyPointInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `leadNumber` | `String!` |  | The number of the lead the supply point is being enrolled for. |
| `marketName` | `SupplyPointMarketNameEnum!` |  | The market of the supply point being validated. |
| `opportunityNumber` | `String` |  | The number of the opportunity, when one exists. Omit to validate before the opportunity has been created. |
| `supplyPointIdentifier` | `String!` |  | The identifier of the supply point to validate. |

## `VariantProfileInput`

Object representing a variant profile.

| Field | Type | Default | Description |
|---|---|---|---|
| `characteristicValues` | `JSONString!` |  | The characteristic values for the variant. |
| `schemeLabels` | `JSONString` |  | The scheme labels for the variant. |

## `VaryContractTermsInput`

Input type for varying contract terms.

| Field | Type | Default | Description |
|---|---|---|---|
| `applicableAtDate` | `IndustryMidnightAlignedDateField` |  | The date from which the varied terms will apply. |
| `contractNote` | `ContractNoteInput` |  | Optional note to capture at the point of variation. |
| `identifier` | `NonEmptyString` |  | The unique identifier of the contract to vary. |
| `terms` | `[OneOfTermInput!]!` |  | The terms to be varied in the contract. |

## `VehicleChargingPreferencesInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number. |
| `targetType` | `String` |  |  |
| `weekdayTargetSoc` | `Int!` |  |  |
| `weekdayTargetTime` | `String!` |  |  |
| `weekendTargetSoc` | `Int!` |  |  |
| `weekendTargetTime` | `String!` |  |  |

## `VerifyCustomerInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `verificationCode` | `String!` |  | The verification code sent to the customer. |
| `verificationType` | `CustomerVerificationType!` |  | The type of verification to be checked. |

## `VerifyEmailInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `token` | `String!` |  | Token string that will be used to verify the email. |

## `VerifyEmailWithTokenPairInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `token` | `String!` |  | The secret token from the verification email. |
| `verificationId` | `UUID!` |  | The verification ID from the verification email. |

## `VerifyIdentityInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The number of the account belonging to the user (e.g. A-12345678). |
| `firstLineOfAddress` | `String!` |  | The first line of the user's address (this could be the energy supply property address or the billing address on the account). |
| `fullName` | `String!` |  | The user's full name. |
| `postcode` | `String!` |  | The user's postcode (this could be the postcode of the energy supply property address or of the billing address on the account). |

## `VerifyPayerBankAccountDetailsInput`

| Field | Type | Default | Description |
|---|---|---|---|
| `bankDetails` | `BankDetailsInput!` |  | The payer's bank account details to verify. |
| `paymentMethodType` | `String!` |  | The code of the payment method type used to perform the verification. |

## `WithdrawDunningInputType`

| Field | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | Account number for which to withdraw the dunning process. |
| `note` | `String` |  | An optional note for the withdraw. |
| `pathName` | `String!` |  | The dunning process path name to withdraw. |

## `_BooleanParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `Boolean!` |  | Quoting parameter value. |

## `_CreateOpportunityExtraDetailsItem`

| Field | Type | Default | Description |
|---|---|---|---|
| `key` | `String!` |  | The key of the extra detail item. |
| `value` | `GenericScalar!` |  | The value of the extra detail item. Can be a string or an integer. |

## `_DateTimeParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `DateTime!` |  | Quoting parameter value. |

## `_DecimalParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `Decimal!` |  | Quoting parameter value. |

## `_FloatParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `Float!` |  | Quoting parameter value. |

## `_IntegerParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `Int!` |  | Quoting parameter value. |

## `_ListParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `mappings` | `[JSONString]` |  | Quoting parameter value for a list of mappings. Each item is a JSON-encoded object whose values are strings, numbers or booleans that can be cast to the types declared for those keys, as for `values`. Exactly one of `values` and `mappings` must be provided. |
| `values` | `[GenericScalar]` |  | Quoting parameter value for a list of scalars. Each item is a JSON string, number or boolean that can be cast to the list's item type: an integer, float, decimal, boolean, string, or ISO 8601 datetime string. Strings are cast (e.g. `"12"`, `"true"`) and so are raw numbers and booleans; lists, objects and null are rejected. Exactly one of `values` and `mappings` must be provided. |

## `_MappingParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `JSONString!` |  | Quoting parameter value: a JSON-encoded object whose values are strings, numbers or booleans that can be cast to the types declared for those keys, as for list `values`. |

## `_QuotingParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `boolean` | `_BooleanParam` |  | Quoting parameter value of type Boolean. |
| `datetime` | `_DateTimeParam` |  | Quoting parameter value of type DateTime. |
| `decimal` | `_DecimalParam` |  | Quoting parameter value of type Decimal. |
| `integer` | `_IntegerParam` |  | Quoting parameter value of type Integer. |
| `list` | `_ListParam` |  | Quoting parameter value of type List of scalars or mappings. |
| `mapping` | `_MappingParam` |  | Quoting parameter value of type Mapping (JSON object). |
| `name` | `String!` |  | Quoting parameter name. |
| `null` | `Boolean` |  | Set to true to deliberately leave the quoting parameter empty. Only allowed for nullable quoting parameters. |
| `number` | `_FloatParam` |  | Quoting parameter value of type Float. |
| `string` | `_StringParam` |  | Quoting parameter value of type String. |

## `_StringParam`

| Field | Type | Default | Description |
|---|---|---|---|
| `value` | `String!` |  | Quoting parameter value. |

