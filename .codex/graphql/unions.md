# Unions

Total `UNION` types: **28**

## `A629Details`

- Possible types: `A629DetailsAcceptance`, `A629DetailsRejection`

## `AccountEvent`

- Possible types: `EmailEventType`, `PrintEventType`, `SMSEventType`, `PushNotificationEventType`

## `ActionType`

Actions are things to do upon a user interaction, such as tapping a button.

- Possible types: `DeeplinkActionType`, `LinkActionType`, `BackendScreenEventActionType`, `CloseActionType`, `ScreenActionType`, `ShowInputFieldErrorsActionType`

## `BackendScreenType`

A backend screen is the top-level container for mobile UI.

- Possible types: `ComponentListType`, `GenericBackendScreen`, `Dashboard`, `FormScreenType`

## `CardItemType`

Items are sections making up a card.

- Possible types: `TextType`, `ImageType`, `AnimationType`, `RectangularButtonType`, `PillButtonType`

## `CharacteristicValueUnion`

- Possible types: `StringCharacteristicValueType`, `IntegerCharacteristicValueType`

## `ChargeDetail`

Supporting information about a charge

- Possible types: `SupplyOrServiceCharge`

## `CollectionMethodUnion`

How payments are collected.

- Possible types: `AutomaticCollectionType`, `ManualCollectionType`

## `ContractParty`

Union type representing the subject that entered into a contract, either an Account or Business.

- Possible types: `Account`, `BusinessType`

## `EnrollmentProcess`

- Possible types: `JoinSupplierProcessType`, `OccupyPropertyProcessType`

## `ErrorTypeUnion`

- Possible types: `SerializerErrorType`, `SerializerFieldErrorsType`

## `InkConversationEvent`

- Possible types: `InkNewMessage`

## `InkMessage`

- Possible types: `InkEmail`, `InkSMS`, `InkLine`, `InkWhatsApp`, `InkTwilioWhatsApp`, `InkPost`, `InkGenericMessage`, `InkLiveChatMessage`

## `ItemSizeType`

- Possible types: `FractionSizeType`, `PointsSizeType`

## `ItemType`

Items are sections making up a screen. They can be different types, hence Union.

- Possible types: `TextType`, `ImageType`, `AnimationType`, `RectangularButtonType`, `PillButtonType`, `CardComponentType`

## `KnowledgeDatabaseIngestionSource`

The source system that produced a Knowledge Database article.

- Possible types: `KnowledgeDatabaseWebCrawlerIngestionSource`, `KnowledgeDatabaseKnowledgeOwlIngestionSource`, `KnowledgeDatabaseInkSnippetIngestionSource`, `KnowledgeDatabaseGitbookIngestionSource`, `KnowledgeDatabaseStoryblokIngestionSource`, `KnowledgeDatabaseApiIngestionSource`

## `LineMessage`

- Possible types: `LineTextMessage`, `LineStickerMessage`, `LineImageMessage`

## `LinkUserToLineResponse`

- Possible types: `LineLinkRedirectResponse`, `LinkTokenNotFound`, `AlreadyLinkedError`

## `P0Details`

- Possible types: `P0DetailsAcceptance`, `P0DetailsRejection`

## `PaymentPreferenceUnion`

One of PreferredInstructionType or UserManagedPaymentType

- Possible types: `PreferredInstruction`, `UserManagedPayment`

## `QuoteCostUnionType`

- Possible types: `DecimalType`, `FloatType`, `IntegerType`, `QuantityType`, `StringType`

## `SIPSData`

- Possible types: `SIPSElectricityData`, `SIPSGasData`

## `SectionContent`

- Possible types: `CardComponentType`, `CarouselItemType`

## `SmartFlexChargingProblem`

- Possible types: `SmartFlexChargingError`, `SmartFlexChargingTruncation`

## `SpecialCircumstanceRecordUnion`

- Possible types: `SpecialCircumstanceRecordType`, `TemporarySpecialCircumstanceRecordType`

## `StoredBankDetailsUnion`

Masked bank details stored for a payment method. Clients can override the member types.

- Possible types: `StoredIbanBankDetailsType`, `StoredSortCodeBankDetailsType`

## `UnlinkUserFromLineResponse`

- Possible types: `LineUnlinkedResponse`, `LinkTokenNotFound`, `LineCommonError`

## `UtilityFiltersOutput`

- Possible types: `ElectricityFiltersOutput`, `EmbeddedElectricityFiltersOutput`, `GasFiltersOutput`, `WaterFiltersOutput`

