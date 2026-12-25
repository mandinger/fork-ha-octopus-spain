# Mutations

Total `Mutation` operations: **416**

## `acceptGoodsQuote(input: AcceptGoodsQuoteInput!)`

- Return type: `AcceptGoodsQuote`
- Description: Accept a goods quote. The possible errors that can be raised are: - KT-CT-8223: Unauthorized. - KT-CT-8201: Received an invalid quoteId. - KT-CT-8224: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AcceptGoodsQuoteInput!` |  | Input fields for accepting a quote. |

## `acceptOfferForQuoting(input: AcceptOfferForQuotingInput!)`

- Return type: `AcceptOfferForQuoting`
- Description: Accept a quoting offer in an offer group. The possible errors that can be raised are: - KT-CT-12402: Unable to accept offer. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AcceptOfferForQuotingInput!` |  | Input fields for accepting a quoting offer. |

## `acceptRetentionOffer(input: AcceptRetentionOfferInput!)`

- Return type: `AcceptRetentionOffer`
- Description: Accept one of a retention agreement rollover's offers on the customer's behalf. Accepting an offer rejects the rest of its offer group. The possible errors that can be raised are: - KT-CT-13707: Agreement rollover has an invalid type for this operation. - KT-CT-13724: Retention offer not found. - KT-CT-13716: The retention offer group has been revoked. - KT-CT-13717: The retention offer group has already been accepted or rejected. - KT-CT-13718: The retention offer group has expired. - KT-CT-13719: Unable to accept the retention offer. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AcceptRetentionOfferInput!` |  | Input fields for accepting a retention offer. |

## `actualizeContract(input: ActualizeContractInput!)`

- Return type: `ActualizeContractOutput`
- Description: Actualize a contract for an account or business. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10007: Unable to terminate contract. - KT-CT-10008: The contract is currently undergoing an active journey. - KT-CT-10022: Contract already terminated. - KT-CT-10023: Contract is already revoked. - KT-CT-10024: Contract already expired. - KT-CT-10026: Contract actualization implies breach. - KT-CT-10041: Contract is already rescinded. - KT-CT-10045: Contract could not be actualized. - KT-CT-10074: Contract is already novated. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ActualizeContractInput!` |  |  |

## `addBusinessToSegment(input: AddBusinessToSegmentInput!)`

- Return type: `AddBusinessToSegmentMutation`
- Description: Add a business to a segment. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11107: Unauthorized. - KT-CT-11111: Segment does not exist. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddBusinessToSegmentInput!` |  | Input fields for adding a business to a segment. |

## `addCampaignToAccount(input: AddCampaignToAccountInput!)`

- Return type: `AddCampaignToAccount`
- Description: The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4123: Unauthorized. - KT-CT-7427: No campaign found with given slug. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddCampaignToAccountInput!` |  | Input variables needed for adding a campaign to an account. |

## `addChildToProperty(input: AddChildToPropertyInput!)`

- Return type: `AddChildToProperty`
- Description: Add a child property to a parent property in a hierarchy. If the child is already in the hierarchy with a different parent, it will be reparented. If the child is already a child of the specified parent, this operation is idempotent and does nothing. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-6622: Unauthorized. - KT-CT-6634: Unable to add child to property. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddChildToPropertyInput!` |  | Input fields for adding a child to a parent property. |

## `addComplaintNote(input: AddComplaintNoteInput!)`

- Return type: `AddComplaintNote`
- Description: Add a note to a complaint. The possible errors that can be raised are: - KT-CT-12301: Complaint not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddComplaintNoteInput!` |  | Input fields for adding a note to a complaint. |

## `addHistoricalCallParticipants(input: AddHistoricalCallParticipantsInput!)`

- Return type: `AddHistoricalCallParticipants`
- Description: The possible errors that can be raised are: - KT-CT-11826: Invalid historical call participants input. - KT-CT-11827: Historical call participants batch size exceeded. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddHistoricalCallParticipantsInput!` |  | Input for adding participants to historical call records. |

## `addHistoricalCallRecordings(input: AddHistoricalCallRecordingsInput!)`

- Return type: `AddHistoricalCallRecordings`
- Description: The possible errors that can be raised are: - KT-CT-11828: Invalid historical call recordings input. - KT-CT-11829: Historical call recordings batch size exceeded. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddHistoricalCallRecordingsInput!` |  | Input for adding recordings to historical call records. |

## `addHistoricalCallTranscriptions(input: AddHistoricalCallTranscriptionsInput!)`

- Return type: `AddHistoricalCallTranscriptions`
- Description: The possible errors that can be raised are: - KT-CT-11830: Invalid historical call transcriptions input. - KT-CT-11831: Historical call transcriptions batch size exceeded. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddHistoricalCallTranscriptionsInput!` |  | Input for adding transcriptions to historical call recordings. |

## `addItemsToRiskList(input: [RiskListItemInputType]!)`

- Return type: `AddItemsToRiskList`
- Description: Add new items to the risk list. The possible errors that can be raised are: - KT-CT-12105: Risk list item addition failed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `[RiskListItemInputType]!` |  | A list of risk list items to add. |

## `addNoteToInkConversation(input: AddNoteToInkConversationInput)`

- Return type: `AddNoteToInkConversation`
- Description: The possible errors that can be raised are: - KT-CT-7612: The Ink conversation was not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddNoteToInkConversationInput` |  | Input for adding a note to a conversation. |

## `addOpportunityEvent(input: AddOpportunityEventInput!)`

- Return type: `AddOpportunityEvent`
- Description: Add an opportunity event. The event type is selected by which eventData branch is set (core or client-configured). The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-8962: Invalid opportunity event data. - KT-CT-8963: Invalid opportunity event type. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddOpportunityEventInput!` |  | Input fields for adding an opportunity event. |

## `addParentToProperty(input: AddParentToPropertyInput!)`

- Return type: `AddParentToProperty`
- Description: Add a parent property to a child property in a hierarchy. If the child is already in the hierarchy with a different parent, it will be reparented. If the child is already a child of the specified parent, this operation is idempotent and does nothing. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-6622: Unauthorized. - KT-CT-6635: Unable to add parent to property. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddParentToPropertyInput!` |  | Input fields for adding a parent to a child property. |

## `addPartnerUserToTeam(input: AddPartnerUserToTeamInput!)`

- Return type: `AddPartnerUserToTeam`
- Description: Add an existing partner user to a partner team. The possible errors that can be raised are: - KT-CT-7725: Unauthorized. - KT-CT-7726: Unauthorized. - KT-CT-7729: The partner user and team must belong to the same organisation. - KT-CT-7730: The partner user is already a member of this team. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddPartnerUserToTeamInput!` |  | Input fields for adding a partner user to a team. |

## `addPortfolioReference(input: AddPortfolioReferenceInput)`

- Return type: `AddPortfolioReference`
- Description: Add a reference to an existing portfolio. The possible errors that can be raised are: - KT-CT-9403: Received an invalid portfolioId. - KT-CT-9410: Conflicting portfolio reference. - KT-CT-9408: Invalid portfolio number format. - KT-CT-9409: Invalid portfolio reference. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddPortfolioReferenceInput` |  | Input fields for adding a reference to a portfolio. |

## `addProperty(input: AddPropertyInput!)`

- Return type: `AddProperty`
- Description: Add a property to an account. The possible errors that can be raised are: - KT-CT-6623: Unauthorized. - KT-CT-6629: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddPropertyInput!` |  | Input fields for adding a property to an account. |

## `addPropertyToHierarchy(input: AddPropertyToHierarchyInput!)`

- Return type: `AddPropertyToHierarchy`
- Description: Add a property to a hierarchy as a root node. If the property is already a root node in the hierarchy, this operation is idempotent. If the property is already in the hierarchy as a child, an error will be raised. The possible errors that can be raised are: - KT-CT-6622: Unauthorized. - KT-CT-6633: Property is already in the hierarchy as a child. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddPropertyToHierarchyInput!` |  | Input fields for adding a property to a hierarchy. |

## `addSignupReferralOnAccount(input: AddSignupReferralOnAccountInput!)`

- Return type: `AddSignupReferralOnAccount`
- Description: Add a one-way signup reward to a referral. The possible errors that can be raised are: - KT-CT-6723: Unauthorized. - KT-CT-6729: This scheme cannot be applied to given account. - KT-CT-6710: Unable to create referral. - KT-CT-6728: This referral scheme's usage is at capacity. - KT-CT-6712: Invalid reference. - KT-CT-6713: Referring and referred account brands do not match. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddSignupReferralOnAccountInput!` |  | Input fields for creating a signup reward for an organization. |

## `addStorylineToInkConversation(input: AddStorylineToInkConversationInput)`

- Return type: `AddStorylineToInkConversation`
- Description: The possible errors that can be raised are: - KT-CT-7612: The Ink conversation was not found. - KT-CT-7651: Only one storyline entry can be marked as the root cause. - KT-CT-7657: The provided analyzer result data is invalid. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddStorylineToInkConversationInput` |  | Input for adding a storyline to a conversation. |

## `addUserToPortfolio(input: AddUserToPortfolioInput!)`

- Return type: `AddUserToPortfolio`
- Description: Add an user to a portfolio with a specified role. The possible errors that can be raised are: - KT-CT-5461: Invalid role code. - KT-CT-5462: Invalid user number format. - KT-CT-5463: Unauthorized. - KT-CT-9407: Unauthorized. - KT-CT-9408: Invalid portfolio number format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AddUserToPortfolioInput!` |  | Input fields for adding a user to a portfolio. |

## `alignAnswersForQuestionnaire(input: AlignAnswersForQuestionnaireInput!)`

- Return type: `AlignAnswersForQuestionnaire`
- Description: Align the answers to a Questionnaire for a given Target ID. The possible errors that can be raised are: - KT-CT-15901: The questionnaire slug is not found. - KT-CT-15902: The questionnaire target type is not supported. - KT-CT-15903: The answers are being updated by another source. - KT-CT-15904: Question slugs in a response must be unique. - KT-CT-15905: Question slug not found in questionnaire. - KT-CT-15906: Unauthorized. - KT-CT-15907: Unauthorized. - KT-CT-15908: Target ID is invalid. - KT-CT-15909: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AlignAnswersForQuestionnaireInput!` |  | The align questionnaire answers input. |

## `allowRepaymentSubmission(input: RepaymentInput!)`

- Return type: `AllowRepaymentSubmission`
- Description: Allow a repayment to be submitted. The possible errors that can be raised are: - KT-CT-3944: Account repayment does not exist. - KT-CT-3945: Unable to allow a repayment to be submitted. - KT-CT-3950: The provided reason text is too long. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RepaymentInput!` |  | Input variable needed for allowing repayment submission. |

## `amendContractSubject(input: AmendContractSubjectInput!)`

- Return type: `AmendContractSubjectOutput`
- Description: Amend the subject group of a business contract by adding, removing, or updating account memberships. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10006: Account not found. - KT-CT-10045: Contract could not be actualized. - KT-CT-10046: Contract cannot be amended. - KT-CT-10047: Amendment reaches back into a period when the contract had terms. - KT-CT-10048: Subject period falls outside the contract envelope. - KT-CT-10049: Amendment would leave the contract end date uncovered. - KT-CT-10050: Account is not a subject of the contract. - KT-CT-10051: Account is already under an overlapping contract. - KT-CT-10052: No additions, updates, or removals provided for amending the contract subject. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AmendContractSubjectInput!` |  | Input for amending a contract subject. |

## `amendPayment(input: AmendPaymentInput!)`

- Return type: `AmendPayment`
- Description: Amend an existing payment. The possible errors that can be raised are: - KT-CT-3924: Unauthorized. - KT-CT-4123: Unauthorized. - KT-CT-3970: The account cannot amend payments. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AmendPaymentInput!` |  | Input fields for amending an existing payment. |

## `approveRepayment(input: ApproveRepaymentInput!)`

- Return type: `ApproveRepayment`
- Description: Approve a repayment. The possible errors that can be raised are: - KT-CT-3934: Repayment request already approved. - KT-CT-3935: Repayment request cannot be paid. - KT-CT-3959: Unauthorized. - KT-CT-3973: Repayment request is not in a state to be approved. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ApproveRepaymentInput!` |  | Input fields for approving a repayment. |

## `archiveKnowledgeDatabaseArticle(input: ArchiveKnowledgeDatabaseArticleInput!)`

- Return type: `ArchiveKnowledgeDatabaseArticle`
- Description: Archive an article in the Knowledge Database. Archived articles are not used by Kraken AI features. This operation is reversible by unarchiving the article. The possible errors that can be raised are: - KT-CT-15201: Article not found. - KT-CT-15212: Unable to archive the article. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ArchiveKnowledgeDatabaseArticleInput!` |  | Input fields for archiving a Knowledge Database article. |

## `assessCollectionProcessRecordForPause(input: AssessCollectionProcessRecordForPauseInputType!)`

- Return type: `AssessCollectionProcessRecordForPause`
- Description: Assess a collection process record for pause and pause or unpause it based on the assessment. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AssessCollectionProcessRecordForPauseInputType!` |  | Details of collection process to run the pause assessment. |

## `assessCollectionProcessRecordForWithdrawal(input: AssessCollectionProcessRecordForWithdrawalInputType!)`

- Return type: `AssessCollectionProcessRecordForWithdrawal`
- Description: Assess a collection process record for withdrawal and withdraw it based on the assessment. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AssessCollectionProcessRecordForWithdrawalInputType!` |  | Details of collection process to run the withdrawal assessment. |

## `assignInkBucket(input: AssignInkBucketInput)`

- Return type: `AssignInkBucket`
- Description: The possible errors that can be raised are: - KT-CT-7612: The Ink conversation was not found. - KT-CT-7613: The Ink bucket was not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AssignInkBucketInput` |  | Input for assigning an conversation to a Bucket. |

## `assignSupplyPointToEstimationGroup(input: AssignSupplyPointToEstimationGroupInput!)`

- Return type: `AssignSupplyPointToEstimationGroup`
- Description: The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-13601: Estimation Group does not exist. - KT-CT-13602: Supply Point already has an Estimation Group. - KT-CT-13603: Supply Point does not exist. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AssignSupplyPointToEstimationGroupInput!` |  | Input fields for assigning a supply point to an estimation group. |

## `associateArchivedCallRecordingsWithCalls(input: AssociateArchivedCallRecordingsWithCallsInput!)`

- Return type: `AssociateArchivedCallRecordingsWithCalls`
- Description: The possible errors that can be raised are: - KT-CT-11818: Invalid archived call recordings input. - KT-CT-11820: Too many recordings to associate in a single request. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AssociateArchivedCallRecordingsWithCallsInput!` |  | Input for associating archived call recordings with calls. |

## `associateCallWithAccount(input: AssociateCallWithAccountInput!)`

- Return type: `AssociateCallWithAccount`
- Description: The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-11802: Call not found. - KT-CT-11808: Unable to associate account to call. - KT-CT-11817: Invalid call ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AssociateCallWithAccountInput!` |  |  |

## `associateItemToCollectionProcess(input: AssociateItemToCollectionProcessInputType!)`

- Return type: `AssociateItemToCollectionProcess`
- Description: Associate an item to a collection process record. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-11205: Item already associated to collection process. - KT-CT-11216: Invalid extra_details for associated item type. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AssociateItemToCollectionProcessInputType!` |  | Input variables needed for associating an item to collection process. |

## `attachAgreementsToContracts(input: AttachAgreementsToContractsInput!)`

- Return type: `AttachAgreementsToContractsOutput`
- Description: Attach a list of agreements to one or both contract types. The possible errors that can be raised are: - KT-CT-1501: Agreement not found. - KT-CT-10003: Contract not found. - KT-CT-10042: One or more agreements are already attached to a different contract. - KT-CT-10043: At least one contract identifier must be provided. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AttachAgreementsToContractsInput!` |  | Input for attaching agreements to contracts. |

## `awardLoyaltyPoints(input: AwardLoyaltyPointsInput!)`

- Return type: `AwardLoyaltyPoints`
- Description: Award the specified number of Loyalty Points to the account. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9202: Loyalty Points adapter not configured. - KT-CT-9204: Negative or zero points set. - KT-CT-9208: Invalid posted at datetime. - KT-CT-9210: Unhandled Loyalty Points exception. - KT-CT-9211: Invalid reason for loyalty points award. - KT-CT-9212: Points exceed maximum limit. - KT-CT-9237: Manual award exceeds maximum. - KT-CT-9238: Could not award points because of a conflicting ledger update. - KT-CT-9219: Loyalty points user not found. - KT-CT-9221: Idempotency key already used on ledger entry. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AwardLoyaltyPointsInput!` |  | Input fields for awarding Loyalty Points. |

## `backendScreenEvent(input: BackendScreenEventInput!)`

- Return type: `BackendScreenEvent`
- Description: Look up an event to perform from its event_id, and return the next action to perform. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-8002: No event found. - KT-CT-8003: Event has no execute function. - KT-CT-8004: Error executing event in the backend. - KT-CT-8007: Incorrect or missing parameters for backend screen event. - KT-GB-9310: Account ineligible for joining Octoplus. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `BackendScreenEventInput!` |  | Input fields for performing a backend action. |

## `blockRepaymentSubmission(input: RepaymentInput!)`

- Return type: `BlockRepaymentSubmission`
- Description: Block a repayment from being submitted. The possible errors that can be raised are: - KT-CT-3944: Account repayment does not exist. - KT-CT-3946: Unable to block a repayment from being submitted. - KT-CT-3950: The provided reason text is too long. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RepaymentInput!` |  | Input variable needed for blocking repayment submission. |

## `bulkAwardLoyaltyPoints(input: BulkAwardLoyaltyPointsInput!)`

- Return type: `BulkAwardLoyaltyPoints`
- Description: Award Loyalty Points to multiple accounts in a single request. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9202: Loyalty Points adapter not configured. - KT-CT-9212: Points exceed maximum limit. - KT-CT-9237: Manual award exceeds maximum. - KT-CT-9221: Idempotency key already used on ledger entry. - KT-CT-9224: Duplicate idempotency keys provided in requested awards. - KT-CT-9225: Bulk award batch size exceeds the maximum limit. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `BulkAwardLoyaltyPointsInput!` |  | Input fields for bulk awarding Loyalty Points. |

## `cancelEnrollment(input: CancelEnrollmentInput!)`

- Return type: `EnrollmentCancelled`
- Description: Cancel an enrollment for an account and a set of supply points. The possible errors that can be raised are: - KT-CT-10312: Mutation not enabled in this environment. - KT-CT-10318: Enrollment process not found. - KT-CT-10319: Enrollment process failed to cancel. - KT-CT-10320: Enrollment process not cancellable. - KT-CT-10321: Enrollment cancellation workflow not defined. - KT-CT-10323: Enrollment process failed to cancel. - KT-CT-10338: Enrollment process cannot be cancelled. - KT-CT-10331: Missing required process number. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CancelEnrollmentInput!` |  |  |

## `cancelLeaveSupplier(input: CancelLeaveSupplierInput!)`

- Return type: `LeaveSupplierCancelled`
- Description: Cancel a leave supplier process. The possible errors that can be raised are: - KT-CT-10304: Mutation not enabled in this environment. - KT-CT-10302: Invalid data. - KT-CT-10305: Failed to cancel leave supplier process - market actions are no longer cancellable. - KT-CT-10306: Failed to cancel leave supplier process - the cancellation workflow has not been configured. - KT-CT-10307: Failed to cancel leave supplier process - failed to cancel market actions. - KT-CT-10308: Failed to cancel leave supplier process. - KT-CT-10311: Failed to cancel leave supplier process. The process status is not in cancellable status. - KT-CT-1607: Value cannot be empty. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CancelLeaveSupplierInput!` |  |  |

## `cancelOnSiteJobsAppointment(input: CancelOnSiteJobsAppointmentInputType!)`

- Return type: `CancelOnSiteJobsAppointment`
- Description: Cancel an Appointment. The possible errors that can be raised are: - KT-CT-13001: Appointment does not exist. - KT-CT-13019: Vendor not found. - KT-CT-13017: Appointment cancellation not supported. - KT-CT-13053: Failed to cancel the appointment with the agent. - KT-CT-13018: Unable to record cancellation_category/cancellation_sub_category. - KT-CT-13065: Cancellation sub-category is deprecated and can no longer be used. - KT-CT-13043: Cannot update appointment as it has terminal status. - KT-CT-130105: Request status alignment is not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CancelOnSiteJobsAppointmentInputType!` |  | The input objects required to cancel an Appointment. |

## `cancelOnSiteJobsRequest(input: CancelOnSiteJobsRequestInputType!)`

- Return type: `CancelOnSiteJobsRequest`
- Description: Cancel an On Site Jobs Request, cancelling it with the vendor if supported. The possible errors that can be raised are: - KT-CT-13032: Request does not exist. - KT-CT-13035: Request is inactive. - KT-CT-13094: Request has active appointments. - KT-CT-13040: Agent not set on request. - KT-CT-13095: Request cancellation not supported. - KT-CT-13038: Invalid request status. - KT-CT-13096: Failed to cancel the request with the agent. - KT-CT-13010: No booking adapter found for agent. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CancelOnSiteJobsRequestInputType!` |  | The input objects required to cancel a Request. |

## `cancelPayment(input: CancelPaymentInput!)`

- Return type: `CancelPayment`
- Description: Cancel an in-flight payment. The possible errors that can be raised are: - KT-CT-3924: Unauthorized. - KT-CT-3954: Payment cancellation failed. - KT-CT-3955: Payment cannot be cancelled. - KT-CT-3956: Temporary error occurred. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CancelPaymentInput!` |  | Input fields for cancelling a pending payment. |

## `cancelRepaymentRequest(input: CancelRepaymentRequestInputType!)`

- Return type: `CancelRepaymentRequest`
- Description: Cancel a repayment or refund request. The possible errors that can be raised are: - KT-CT-4231: Unauthorized. - KT-CT-3930: The repayment or refund request does not exist. - KT-CT-3931: This repayment or refund request cannot be cancelled. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CancelRepaymentRequestInputType!` |  | Input fields for cancelling a repayment request. |

## `cancelSmartFlexOnboarding(input: CancelSmartFlexOnboardingInput!)`

- Return type: `CancelSmartFlexOnboarding`
- Description: Cancel onboarding of a device with SmartFlex. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CancelSmartFlexOnboardingInput!` |  |  |

## `changeContractGroupComposition(input: ChangeContractGroupCompositionInput!)`

- Return type: `ChangeContractGroupComposition`
- Description: Change the composition (membership) of a contract group. The possible errors that can be raised are: - KT-CT-10054: Duplicate contracts in membership set. - KT-CT-10059: Contract appears in both add and remove sets. - KT-CT-10060: Conflicting group memberships. - KT-CT-10061: Contract group not found. - KT-CT-10062: Contract is already a member of the group. - KT-CT-10064: Contract is not a member of the group. - KT-CT-10065: Membership end date is before start date. - KT-CT-10069: Memberships outside the contract group's validity period. - KT-CT-10070: One or more contracts could not be found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ChangeContractGroupCompositionInput!` |  | Input fields for changing the composition of a contract group. |

## `checkCreditRisk(input: CheckCreditRiskInput!)`

- Return type: `CheckCreditRisk`
- Description: Check the credit risk for an account. The possible errors that can be raised are: - KT-CT-3921: Account not found. - KT-CT-5518: Account user not found. - KT-CT-5523: Invalid account or account user. - KT-ES-10701: Default property not found. - KT-ES-10702: Credit check only available for domestic accounts. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CheckCreditRiskInput!` |  |  |

## `closeDcaProceeding(input: CloseDCAProceedingInputType!)`

- Return type: `CloseDCAProceeding`
- Description: Close the DCA proceeding for an account. The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-11602: Could not find DCA with that name. - KT-CT-11603: Could not stop debt collection proceeding. - KT-CT-11604: Active debt collection proceeding does not exist for account. - KT-CT-11605: Multiple active Proceeding's found for same agency and campaign on account. - KT-CT-11614: A pending status notification for this proceeding already exists. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CloseDCAProceedingInputType!` |  |  |

## `closeInkConversation(input: CloseInkConversationInput)`

- Return type: `CloseInkConversation`
- Description: The possible errors that can be raised are: - KT-CT-7612: The Ink conversation was not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CloseInkConversationInput` |  | Input for closing an Ink conversation. |

## `closeInkLiveChat(input: CloseInkLiveChaConversationtInput)`

- Return type: `CloseInkLiveChatConversation`
- Description: The possible errors that can be raised are: - KT-CT-7616: Not yet implemented. - KT-CT-7643: The Live Chat was not found. - KT-CT-7644: Ink Live Chat conversation not found. - KT-CT-7652: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CloseInkLiveChaConversationtInput` |  | Input for closing a live-chat conversation. |

## `closeOpenPrintBatch`

- Return type: `CloseOpenPrintBatch`
- Description: Close the Open Print Batch if any. The possible errors that can be raised are: - KT-CT-9010: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

## `collectDeposit(input: CollectDepositInput!)`

- Return type: `CollectDeposit`
- Description: Collect deposit for the given account. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-5711: No collection is required. - KT-CT-5712: Deposit agreement does not exist or has not been accepted. - KT-CT-5713: Payment instruction is not usable. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CollectDepositInput!` |  | Input fields for collecting a deposit payment. |

## `collectPayment(input: CollectPaymentInput!)`

- Return type: `CollectPayment`
- Description: Attempt to collect a one-off payment. If an instruction type is provided and there is an existing payment instruction, the payment can be collected immediately. A request to collect a payment at a future date can also be made, in which case the instruction input type is not necessary, but an instruction must exist at the specified collection date for the payment to be collected successfully. The possible errors that can be raised are: - KT-CT-3932: Invalid data. - KT-CT-3820: Received both ledger ID and number. - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CollectPaymentInput!` |  | Input fields for collecting a payment. |

## `commenceDcaProceeding(input: CommenceDCAProceedingInputType!)`

- Return type: `CommenceDCAProceeding`
- Description: Add commencement to an account. The possible errors that can be raised are: - KT-CT-11606: Debt Collection Agency cannot use campaign. - KT-CT-11601: Cannot start collection proceeding, proceeding for this account already exists. - KT-CT-11602: Could not find DCA with that name. - KT-CT-11607: Invalid ledger number for debt collection proceeding. - KT-CT-11608: Ledger does not belong to account. - KT-CT-11614: A pending status notification for this proceeding already exists. - KT-CT-11615: A billing document is required for this debt collection agency. - KT-CT-11616: Billing document not found. - KT-CT-11617: Billing document does not belong to account. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CommenceDCAProceedingInputType!` |  |  |

## `completeApproval(input: CompleteApprovalInputType!)`

- Return type: `CompleteApproval`
- Description: Complete an approval by marking it as approved or rejected. The possible errors that can be raised are: - KT-CT-14802: Invalid input for completing approval. - KT-CT-14801: Approval not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteApprovalInputType!` |  | Input for completing the approval. |

## `completeAuthFlowForSmartFlexOnboarding(input: CompleteAuthFlowInput!)`

- Return type: `CompleteAuthFlowForSmartFlexOnboarding`
- Description: Complete the authentication flow step to proceed in the onboarding journey. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteAuthFlowInput!` |  |  |

## `completeReminder(input: CompleteReminderInput!)`

- Return type: `CompleteReminder`
- Description: Complete a reminder. The possible errors that can be raised are: - KT-CT-1406: Invalid data. - KT-CT-1407: Unable to complete reminder. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteReminderInput!` |  | Input variables needed for completing a reminder. |

## `completeRetryForSmartFlexOnboarding(input: CompleteSmartFlexOnboardingStepInput!)`

- Return type: `CompleteRetryForSmartFlexOnboarding`
- Deprecated: Yes (The 'completeRetryForSmartFlexOnboarding' field is deprecated. The Retry step is no longer used during onboarding. - Marked as deprecated on 2026-07-29. - Scheduled for removal on or after 2027-01-29.)
- Description: Complete the Retry step to recreate and retry the previously-failed step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteSmartFlexOnboardingStepInput!` |  |  |

## `completeStandalonePayment(input: CompleteStandalonePaymentInput!)`

- Return type: `CompleteStandalonePayment`
- Description: Complete an initiated standalone payment. The possible errors that can be raised are: - KT-CT-3822: Unauthorized. - KT-CT-3823: Unauthorized. - KT-CT-3974: Unauthorized. - KT-CT-3975: Unable to complete standalone payment. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteStandalonePaymentInput!` |  | Input fields for completing a standalone payment. |

## `completeTeslaSetupVirtualKeyForSmartFlexOnboarding(input: CompleteSmartFlexOnboardingStepInput!)`

- Return type: `CompleteTeslaSetupVirtualKeyForSmartFlexOnboarding`
- Description: Complete the Tesla virtual key setup onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteSmartFlexOnboardingStepInput!` |  |  |

## `completeUserActionForSmartFlexOnboarding(input: CompleteSmartFlexOnboardingStepInput!)`

- Return type: `CompleteUserActionRequiredForSmartFlexOnboarding`
- Description: Complete the user action required step to proceed in the onboarding journey. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteSmartFlexOnboardingStepInput!` |  |  |

## `completeUserInputRequiredForSmartFlexOnboarding(input: UserInputRequiredInput!)`

- Return type: `CompleteUserInputRequiredForSmartFlexOnboarding`
- Description: Complete the user input required step to proceed in the onboarding journey. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UserInputRequiredInput!` |  |  |

## `confirmDoubleOptIn(input: ConfirmDoubleOptInInput)`

- Return type: `ConfirmDoubleOptIn`
- Description: Confirm a double opt in The possible errors that can be raised are: - KT-CT-9016: Consent management not enabled. - KT-CT-9020: Invalid consent expiring token. - KT-CT-9021: Consent expiring token not found. - KT-CT-9022: Consent for given token already accepted. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ConfirmDoubleOptInInput` |  |  |

## `confirmOnSiteJobsJobResolutionAction(input: ConfirmOnSiteJobsJobResolutionActionInputType!)`

- Return type: `ConfirmOnSiteJobsJobResolutionAction`
- Description: Confirm that a job resolution action has taken place. The possible errors that can be raised are: - KT-CT-130103: Job resolution does not exist. - KT-CT-130104: Job resolution action does not exist. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ConfirmOnSiteJobsJobResolutionActionInputType!` |  | The confirm job resolution action input. |

## `correctExpiredContractEndDate(input: CorrectExpiredContractEndDateInput!)`

- Return type: `CorrectExpiredContractEndDate`
- Description: Correct the end date of an expired contract, for example to support a backdated renewal. Only contracts that reached their end date naturally can be corrected: terminated, revoked, rescinded and novated contracts cannot. The corrected end date must not be in the future, so the contract stays expired, and must be after the contract's start date and the start of its current version. Moving the end date later must not overlap another contract for the contract's subjects. Subject membership periods that ended with the contract move with its end date. Before correcting, handle any billing consequences and rescind any intervening contract, such as a deemed contract: billing is not checked or recalculated. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10008: The contract is currently undergoing an active journey. - KT-CT-10077: Contract has not expired. - KT-CT-10078: Contract was ended early. - KT-CT-10079: Corrected end date is in the future. - KT-CT-10080: Corrected end date is not after the contract start date. - KT-CT-10081: Corrected end date is not after the current contract version starts. - KT-CT-10082: Corrected end date overlaps other contracts. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CorrectExpiredContractEndDateInput!` |  | Input for correcting an expired contract's end date. |

## `createAccountCharge(input: CreateAccountChargeInput!)`

- Return type: `CreateAccountCharge`
- Description: Add charges to an account. The possible errors that can be raised are: - KT-CT-5211: The charge reason with the requested code is deprecated. - KT-CT-5212: The charge reason with the requested code does not exist. - KT-CT-5213: Invalid data. - KT-CT-1610: Exactly one of 'amountAsMinorUnits' or 'amountAsISO20022' must be provided. - KT-CT-1611: The currency provided does not match the currency of this Kraken instance. - KT-CT-1612: The amount provided cannot be represented in whole minor units of the currency. - KT-CT-1613: Exactly one of the scalar field or the structured field for a monetary amount must be provided. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAccountChargeInput!` |  | Input fields for creating an account charge. |

## `createAccountFileAttachment(input: CreateAccountFileAttachmentInput!)`

- Return type: `CreateAccountFileAttachmentPayload`
- Description: The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAccountFileAttachmentInput!` |  |  |

## `createAccountManualHold(input: CreateAccountManualHoldInput!)`

- Return type: `CreateAccountManualHold`
- Description: Place a manual billing document hold on an account, preventing billing documents from being issued for the given period. The possible errors that can be raised are: - KT-CT-9710: Account not found. - KT-CT-9711: Manual hold reason not found. - KT-CT-9712: An overlapping manual hold already exists. - KT-CT-9713: Invalid hold validity period. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAccountManualHoldInput!` |  | Input fields to create a manual billing hold on an account. |

## `createAccountNote(input: CreateAccountNoteInput!)`

- Return type: `CreateAccountNote`
- Description: Add a note to an account. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-4180: Account note must be a valid string. - KT-CT-4196: Unpin at date provided is in the past. - KT-CT-4195: Unpin at date provided for an unpinned note. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAccountNoteInput!` |  | Input variables needed for adding a note to an account. |

## `createAccountPaymentSchedule(input: CreateAccountPaymentScheduleInput!)`

- Return type: `CreateAccountPaymentSchedule`
- Description: Replace an existing payment schedule with a new one that updates either the payment amount or payment day. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-3815: No active payment schedule found for this account. - KT-CT-3822: Unauthorized. - KT-CT-3923: Unauthorized. - KT-CT-3941: Invalid data. - KT-CT-3942: An unexpected error occurred. - KT-CT-3947: An unexpected error occurred. - KT-CT-3960: Invalid value for payment day. - KT-CT-3961: Cannot update plan-associated payment schedule. - KT-CT-3962: No new value provided to update payment schedule. - KT-CT-39147: This combination of trigger and amount strategy is not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAccountPaymentScheduleInput!` |  | Input fields for updating a payment schedule. |

## `createAccountReference(input: AccountReferenceInput!)`

- Return type: `CreateAccountReference`
- Description: Create an account reference. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-8310: Invalid data. - KT-CT-8311: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AccountReferenceInput!` |  | Input fields for creating an account reference. |

## `createAccountReminder(input: CreateAccountReminderInput!)`

- Return type: `CreateAccountReminder`
- Deprecated: Yes (The 'createAccountReminder' field is deprecated. This mutation rely on legacy reminder types. Please use the createReminder mutation which uses the new registry based reminder types instead. - Marked as deprecated on 2024-11-14. - Scheduled for removal on or after 2025-04-16.)
- Description: Create an account reminder. The possible errors that can be raised are: - KT-CT-1401: Invalid data. - KT-CT-1402: Unable to create account reminder. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAccountReminderInput!` |  | Input variables needed for creating an account reminder. |

## `createAffiliateLink(input: CreateAffiliateLinkInputType!)`

- Return type: `CreateAffiliateLink`
- Description: Create an affiliate link for a new sales agent. The possible errors that can be raised are: - KT-CT-7701: The affiliate organisation was not found. - KT-CT-7702: Either id or number must be provided. - KT-CT-7711: Invalid data. - KT-CT-7713: Invalid data. - KT-CT-7714: Invalid data. - KT-CT-7715: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAffiliateLinkInputType!` |  | Input fields for creating an affiliate link for an organisation. |

## `createAffiliateOrganisation(input: CreateAffiliateOrganisationInputType!)`

- Return type: `CreateAffiliateOrganisation`
- Description: Create an affiliate organisation. The possible errors that can be raised are: - KT-CT-7716: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAffiliateOrganisationInputType!` |  | Input fields for creating an affiliate organisation. |

## `createAffiliateSession(input: CreateAffiliateSessionInputType!)`

- Return type: `CreateAffiliateSession`
- Description: Create a session for an affiliate link. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAffiliateSessionInputType!` |  | Input fields for creating a session for an affiliate link. |

## `createAgreement(input: CreateAgreementInput!)`

- Return type: `CreateAgreement`
- Description: Create a new agreement. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-4719: No supply point found for identifier provided. - KT-CT-4910: No product exists with the given input. - KT-CT-1503: Agreement valid_to date must be later than valid_from date. - KT-CT-1509: Unable to create agreement. - KT-CT-1511: Cannot create overlapping agreement. - KT-CT-1512: Account type does not support agreements. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAgreementInput!` |  | Input fields for creating an agreement. |

## `createAgreementRollover(input: CreateAgreementRolloverInput!)`

- Return type: `CreateAgreementRollover`
- Description: Create an agreement rollover for a specific account and agreement. The possible errors that can be raised are: - KT-CT-1501: Agreement not found. - KT-CT-4910: No product exists with the given input. - KT-CT-4924: Unauthorized. - KT-CT-13701: An active agreement rollover already exists for this agreement. - KT-CT-13702: Expected send date cannot be in the past. - KT-CT-13703: Rollover date cannot be in the past. - KT-CT-13704: Unable to create agreement rollover. - KT-CT-13708: Agreement rollover validation error. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAgreementRolloverInput!` |  | Create an agreement rollover for a specific account and agreement. |

## `createApiCall(input: CreateAPICallInput!)`

- Return type: `CreateAPICall`
- Description: Mutation to create a new APICall instance. The possible errors that can be raised are: - KT-CT-7803: Received an invalid apiExceptionId. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAPICallInput!` |  | Input fields for creating an API call. |

## `createApiException(input: CreateAPIExceptionInput!)`

- Return type: `CreateAPIException`
- Description: Mutation to create a new APIException instance. The possible errors that can be raised are: - KT-CT-7801: Received an invalid operationsTeamId. - KT-CT-7802: The external identifier already exists. - KT-CT-7805: Too many tags associated with this API Exception. - KT-CT-7806: Cannot create duplicate tags for the same API exception. - KT-CT-7811: Received an invalid assignedUserId. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAPIExceptionInput!` |  | Input fields for creating an API exception. |

## `createApiExceptionEvent(input: CreateAPIExceptionEventInput!)`

- Return type: `CreateAPIExceptionEvent`
- Description: Mutation to create a new APIExceptionEvent instance. The possible errors that can be raised are: - KT-CT-7803: Received an invalid apiExceptionId. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAPIExceptionEventInput!` |  | Input fields for creating an API exception event. |

## `createApiExceptionNote(input: CreateAPIExceptionNoteInput!)`

- Return type: `CreateAPIExceptionNote`
- Description: Mutation to create a new APIExceptionNote instance. The possible errors that can be raised are: - KT-CT-7803: Received an invalid apiExceptionId. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAPIExceptionNoteInput!` |  | Input fields for creating an API exception note. |

## `createAudioRecording(input: AudioRecordingInputType!)`

- Return type: `CreateAudioRecording`
- Description: Create an audio recording for an affiliate session. The possible errors that can be raised are: - KT-CT-7720: Invalid S3 key format. - KT-CT-7721: Link not found. - KT-CT-7722: Invalid input for audio recording upload. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AudioRecordingInputType!` |  | Input fields required to create an audio recording. |

## `createBusiness(input: CreateBusinessInput!)`

- Return type: `CreateBusiness`
- Description: Create a business. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11108: Invalid data. - KT-CT-11109: Invalid data. - KT-CT-11110: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateBusinessInput!` |  | Input for creating a business. |

## `createCallMetadata(input: CallMetadataInput!)`

- Return type: `CreateCallMetadata`
- Description: The possible errors that can be raised are: - KT-CT-11802: Call not found. - KT-CT-11806: Call metadata item key cannot be an empty string. - KT-CT-11807: A call metadata item with this key already exists for this call. - KT-CT-11817: Invalid call ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CallMetadataInput!` |  |  |

## `createCampaignItems(input: CreateCampaignItemsInput!)`

- Return type: `CreateCampaignItems`
- Description: The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-11501: Voice campaign not found. - KT-CT-11503: One or more campaign items are invalid and cannot be created. - KT-CT-11504: The batch of campaign items is too large. - KT-CT-11506: Invalid campaign ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateCampaignItemsInput!` |  |  |

## `createCollectionProcessEvent(input: CreateCollectionProcessEventInputType!)`

- Return type: `CreateCollectionProcessEvent`
- Description: Create a collection process event to track significant events such as reactivations and errors. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-1605: Invalid input. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateCollectionProcessEventInputType!` |  | Input variables needed for creating a collection process event. |

## `createContract(input: CreateContractInput!)`

- Return type: `CreateContractOutput`
- Description: Create and actualize a new contract for an account or business. The possible errors that can be raised are: - KT-CT-10001: Party is already under contract. - KT-CT-10006: Account not found. - KT-CT-10021: Business not found. - KT-CT-10018: The provided contract subject is invalid. - KT-CT-10019: Contract creation implies breach. - KT-CT-10020: The provided contract party payload is invalid. - KT-CT-10045: Contract could not be actualized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateContractInput!` |  |  |

## `createContractGroup(input: CreateContractGroupInput!)`

- Return type: `CreateContractGroupOutput`
- Description: Create a new contract group. Fails if a group with the same properties already exists. The possible errors that can be raised are: - KT-CT-10053: Invalid validity period. - KT-CT-10054: Duplicate contracts in membership set. - KT-CT-10055: Unknown trait type. - KT-CT-10056: Invalid trait data. - KT-CT-10057: Duplicate trait types in contract group. - KT-CT-10058: A contract group with these properties already exists. - KT-CT-10065: Membership end date is before start date. - KT-CT-10069: Memberships outside the contract group's validity period. - KT-CT-10070: One or more contracts could not be found. - KT-CT-10083: The external identifier is too long. - KT-CT-15116: Invalid market index code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateContractGroupInput!` |  | Input fields for creating a contract group. |

## `createContractGroupVersion(input: CreateContractGroupVersionInput!)`

- Return type: `CreateContractGroupVersion`
- Description: Create a new version of a contract group. The possible errors that can be raised are: - KT-CT-10053: Invalid validity period. - KT-CT-10055: Unknown trait type. - KT-CT-10056: Invalid trait data. - KT-CT-10057: Duplicate trait types in contract group. - KT-CT-10060: Conflicting group memberships. - KT-CT-10061: Contract group not found. - KT-CT-10072: Contract group version is outside the group's validity period. - KT-CT-10073: Contract group trait data is unavailable. - KT-CT-15116: Invalid market index code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateContractGroupVersionInput!` |  | Input fields for creating a new contract group version. |

## `createContributionAgreement(input: CreateContributionAgreementInput!)`

- Return type: `CreateContributionAgreement`
- Description: Create a contribution agreement for an account. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-9601: Invalid data. - KT-CT-9602: Unable to create contribution agreement. - KT-CT-9605: Contribution amount cannot be 0 or negative. - KT-CT-9606: Scheme is not accepting contributions at this time. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateContributionAgreementInput!` |  | Input variables needed for creating a contribution agreement on an account. |

## `createCreditTransferPermission(input: CreateCreditTransferPermissionInput!)`

- Return type: `CreateCreditTransferPermission`
- Description: Create a credit transfer permission. The possible errors that can be raised are: - KT-CT-1605: Invalid input. - KT-CT-3822: Unauthorized. - KT-CT-3827: The ledger is not valid. - KT-CT-3828: At least one of the provided ledgers must be a credit storage ledger. - KT-CT-3829: The credit transfer permission already exists. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateCreditTransferPermissionInput!` |  | Input fields to create a credit transfer permission. |

## `createCustomerFeedback(input: CreateCustomerFeedbackInputType!)`

- Return type: `CreateCustomerFeedback`
- Description: Create unsubmitted customer feedback object. The possible errors that can be raised are: - KT-CT-5516: Invalid data. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateCustomerFeedbackInputType!` |  |  |

## `createDepositAgreement(input: CreateDepositAgreementInput!)`

- Return type: `CreateDepositAgreement`
- Description: Create a new deposit agreement for the account if it needs one. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateDepositAgreementInput!` |  | Input fields for creating a new deposit agreement. |

## `createDraftLegalEntity(input: CreateDraftLegalEntityInput!)`

- Return type: `CreateDraftLegalEntity`
- Description: Create a new draft legal entity. The possible errors that can be raised are: - KT-CT-15602: Duplicated legal entity. - KT-CT-15603: Invalid address. - KT-CT-15604: Invalid legal entity data. - KT-CT-15605: Failed to save legal entity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateDraftLegalEntityInput!` |  | The input required to create a draft legal entity. |

## `createEnergyAccount(input: CreateEnergyAccountInput)`

- Return type: `CreateEnergyAccount`
- Description: Create an account for either electricity or dual fuel. The possible errors that can be raised are: - KT-CT-4910: No product exists with the given input. - KT-CT-4911: Product not available. - KT-ES-4117: Invalid data. - KT-ES-4111: Supply point already exists. - KT-ES-4113: ATR not valid for contracting. - KT-ES-7701: The affiliate client failed to meet the requirements. - KT-ES-4121: Gas tariffs are not available. - KT-ES-4102: Account with multiple properties. - KT-ES-4123: Nif not found. - KT-ES-4914: The received CUPS is invalid. - KT-ES-7819: The request to Chipiron to get SIPS data failed. - KT-ES-4917: The given supply point is not valid to contract. - KT-CT-7899: An internal error occurred. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateEnergyAccountInput` |  |  |

## `createExternalAccountEvent(input: CreateExternalAccountEventInput!)`

- Return type: `CreateExternalAccountEvent`
- Description: Create an external account event. The possible errors that can be raised are: - KT-CT-7123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateExternalAccountEventInput!` |  | Input fields for creating an external account event. |

## `createExternalAccountUserEvent(input: CreateExternalAccountUserEventInput!)`

- Return type: `CreateExternalAccountUserEvent`
- Description: Create an external account user event. The possible errors that can be raised are: - KT-CT-7123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateExternalAccountUserEventInput!` |  | Input fields for creating an external account event. |

## `createExternalMessage(input: CreateExternalMessageInput!)`

- Return type: `CreateExternalMessage`
- Description: Create an external message to record communications sent by external vendors. This allows you to import messages, such as emails, sent using other tools into Kraken. The possible errors that can be raised are: - KT-CT-14201: Vendor is empty. - KT-CT-14202: Vendor message ID is empty. - KT-CT-14203: Account number is empty. - KT-CT-14204: Message already exists. - KT-CT-14205: Unable to create the external message. - KT-CT-14206: An email body is missing. - KT-CT-14207: To email is empty. - KT-CT-14208: To email is not a valid email address. - KT-CT-14209: From email is empty. - KT-CT-14210: From email is an invalid format. - KT-CT-14211: A reply to email address is empty. - KT-CT-14212: A reply to email address is not a valid email address. - KT-CT-14214: An account number was provided, but no corresponding account could be found. - KT-CT-14215: Sent at datetime is in the future. - KT-CT-14216: Sent at datetime is missing timezone. - KT-CT-14219: Exactly one of emailContent or smsContent must be provided. - KT-CT-14220: SMS body is empty. - KT-CT-14221: To phone number is empty. - KT-CT-14222: From phone number is empty. - KT-CT-14223: External messaging file uploads are not enabled. - KT-CT-14224: Only one of bodyHtml or bodyHtmlFileReference can be provided. - KT-CT-14225: Sanitised file not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateExternalMessageInput!` |  | Input variables needed for creating an external message. |

## `createExternalMessageEvent(input: CreateExternalMessageEventInput!)`

- Return type: `CreateExternalMessageEvent`
- Description: Record a lifecycle event, such as a delivery confirmation, bounce, or link click, for a previously created external message. The possible errors that can be raised are: - KT-CT-14217: Message not found. - KT-CT-14218: Invalid event data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateExternalMessageEventInput!` |  | The event to record against an external message. |

## `createExternalReferral(input: CreateExternalReferralInput!)`

- Return type: `CreateExternalReferral`
- Description: Create a referral between an account in this Kraken and a party held in an external system. The account can be the referrer or the referee. The referral is created as pending. The possible errors that can be raised are: - KT-CT-6723: Unauthorized. - KT-CT-6729: This scheme cannot be applied to given account. - KT-CT-6733: Invalid external reference. - KT-CT-6734: An external referral already exists for this account and external reference. - KT-CT-6735: The external reference is too long. - KT-CT-6736: The referral code is too long. - KT-CT-6737: External referrals are not configured. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateExternalReferralInput!` |  | Input fields for creating an external referral. |

## `createFormSubmission(input: FormSubmissionInput!)`

- Return type: `FormSubmissionOuput`
- Description: Create a "form submission" entity. This is only meant to be used as a quick way of putting together a form and submit data for it, in the form of JSON - it is not expected that all form submissions will come through this path. This field requires the `Authorization` header to be set. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `FormSubmissionInput!` |  |  |

## `createGoodsPurchase(input: CreatePurchaseInput!)`

- Return type: `CreateGoodsPurchase`
- Description: Create a goods purchase. The possible errors that can be raised are: - KT-CT-8206: Invalid data. - KT-CT-1131: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreatePurchaseInput!` |  | Input fields for creating a purchase without a quote. |

## `createGoodsQuote(input: CreateGoodsQuoteInput!)`

- Return type: `CreateGoodsQuote`
- Description: Create a goods quote. The possible errors that can be raised are: - KT-CT-8202: Invalid data. - KT-CT-8205: Unable to create quote. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateGoodsQuoteInput!` |  | Input fields for creating a goods quote. |

## `createGoodsQuoteWithoutAccount(input: CreateGoodsQuoteWithoutAccountInput!)`

- Return type: `CreateGoodsQuoteWithoutAccount`
- Description: Create a goods quote without an account. The possible errors that can be raised are: - KT-CT-8202: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateGoodsQuoteWithoutAccountInput!` |  | Input fields for creating a goods quote without an existing account. |

## `createHistoricalCalls(input: CreateHistoricalCallsInput!)`

- Return type: `CreateHistoricalCalls`
- Description: The possible errors that can be raised are: - KT-CT-11824: Historical calls batch size exceeded. - KT-CT-11825: Invalid historical calls input. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateHistoricalCallsInput!` |  | Input for creating historical call records. |

## `createInboundCall(input: CreateInboundCallInput!)`

- Return type: `CreateInboundCall`
- Description: The possible errors that can be raised are: - KT-CT-11805: Invalid input for creating an inbound call. - KT-CT-11810: Caller is blocked. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateInboundCallInput!` |  |  |

## `createInkInboundMessage(input: CreateInkInboundMessageInput)`

- Return type: `CreateInkInboundMessage`
- Description: Register an Ink inbound message. The possible errors that can be raised are: - KT-CT-7622: Attachment bucket is invalid. - KT-CT-7623: Attachment path is invalid. - KT-CT-7621: Attachment not found. - KT-CT-7618: Unable to process message. - KT-CT-7625: Invalid email address. - KT-CT-7630: Message with this message ID has already been processed. - KT-CT-7632: The text content of the Ink Inbound Generic Message is too long. - KT-CT-7620: Channel not supported. - KT-CT-7627: The 'email' object is missing from the payload. - KT-CT-7628: The 'generic' object is missing from the payload. - KT-CT-7629: The 'post' object is missing from the payload. - KT-CT-7653: Account numbers on the message and message type must match if both are supplied. - KT-CT-7654: An account number was provided, but no corresponding account could be found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateInkInboundMessageInput` |  | Input for creating and ingesting an inbound message. |

## `createInkLiveChatMessage(input: CreateInkLiveChatMessageInput)`

- Return type: `CreateInkLiveChatMessage`
- Description: The possible errors that can be raised are: - KT-CT-7616: Not yet implemented. - KT-CT-1111: Unauthorized. - KT-CT-4123: Unauthorized. - KT-CT-7642: No account user was found for the given fromHandle. - KT-CT-7641: Live Chat message with this message ID has already been processed. - KT-CT-7645: The user is not authorized to access this Live Chat. - KT-CT-7622: Attachment bucket is invalid. - KT-CT-7623: Attachment path is invalid. - KT-CT-7621: Attachment not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateInkLiveChatMessageInput` |  | Input for creating a live chat message. |

## `createInternalCompany(input: CreateInternalCompanyInput!)`

- Return type: `CreateInternalCompany`
- Description: Create a new internal company. The possible errors that can be raised are: - KT-CT-14402: Duplicated internal company. - KT-CT-14403: Invalid address. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateInternalCompanyInput!` |  | The input required to create an internal company. |

## `createJoinSupplierSecurityDeposits(input: CreateJoinSupplierSecurityDepositsInput!)`

- Return type: `CreateJoinSupplierSecurityDeposits`
- Description: Store security deposit information for a join supplier process. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-10318: Enrollment process not found. - KT-CT-10361: Security deposits are not enabled. - KT-CT-10362: Security deposits were already provided. - KT-CT-10363: Join supplier process is not moving forward. - KT-CT-10364: Security deposits were already created. - KT-CT-10365: Invalid security deposits. - KT-CT-10366: Security deposits cannot be added to this process. - KT-CT-10367: Duplicated security deposit for the same supply point. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateJoinSupplierSecurityDepositsInput!` |  | Store security deposit information for a join supplier process. |

## `createKnowledgeDatabaseArticleFromText(input: CreateKnowledgeDatabaseArticleFromTextInput!)`

- Return type: `CreateKnowledgeDatabaseArticleFromText`
- Description: Create an article in the Knowledge Database from raw text. The possible errors that can be raised are: - KT-CT-15207: An article with this content already exists. - KT-CT-15204: No content could be found for the given article. - KT-CT-15205: The given article details are invalid. - KT-CT-15210: One or more of the given domain codes are invalid. - KT-CT-15211: One or more of the given brand codes are invalid. - KT-CT-15206: Unable to create the article. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateKnowledgeDatabaseArticleFromTextInput!` |  | Input fields for creating a Knowledge Database article from text. |

## `createLead(input: CreateLeadInput!)`

- Return type: `CreateLead`
- Description: Create a lead with the provided details. The possible errors that can be raised are: - KT-CT-4415: Only one of streetAddress and structuredStreetAddress may be supplied. - KT-CT-4121: Invalid phone number. - KT-CT-4126: Invalid landline number. - KT-CT-4127: Invalid mobile number. - KT-CT-8902: Unable to create lead. - KT-CT-8912: Funnel not found. - KT-CT-8919: Funnel initial stage not set. - KT-CT-8928: The funnel is not active and cannot be used to create this entity. - KT-CT-8930: Unable to parse address. - KT-CT-8931: Extra detail value is invalid. - KT-CT-8932: Lead contact details missing account holder. - KT-CT-8934: Lead contact details missing account representative. - KT-CT-8935: National ID bad input. - KT-CT-8939: Extra detail value is required. - KT-CT-8940: Lead contact role already exists. - KT-CT-8941: Invalid language preference code. - KT-CT-8956: Conflicting address inputs. - KT-CT-8958: A lead contact must have at least one role. - KT-CT-8960: A lead already exists for this contact. - KT-CT-8966: There is already one contact with the role account holder for this lead. - KT-CT-8976: There is already one contact with the role account representative for this lead. - KT-CT-8986: Invalid lead type. - KT-CT-8988: Business not found. - KT-CT-8989: Duplicate business number. - KT-CT-8991: Lead type is not available. - KT-CT-8994: Lead contact role is not available. - KT-CT-8995: `leadType` must be provided. - KT-CT-8997: No lead type is configured. - KT-CT-9017: Consent type not found. - KT-CT-89108: The contact's name doesn't match their national ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateLeadInput!` |  | Input fields for creating a lead. |

## `createLegalEntity(input: CreateLegalEntityInput!)`

- Return type: `CreateLegalEntity`
- Description: Create a new legal entity. The possible errors that can be raised are: - KT-CT-15602: Duplicated legal entity. - KT-CT-15603: Invalid address. - KT-CT-15604: Invalid legal entity data. - KT-CT-15605: Failed to save legal entity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateLegalEntityInput!` |  | The input required to create a legal entity. |

## `createMetadata(input: MetadataInput!)`

- Return type: `CreateMetadata`
- Description: Create metadata on an object. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-4124: Unauthorized. - KT-CT-6622: Unauthorized. - KT-CT-6637: Unauthorized. - KT-CT-8411: Invalid data. - KT-CT-4323: Unauthorized. - KT-CT-8412: Invalid data. - KT-CT-8414: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `MetadataInput!` |  | Input fields for creating metadata. |

## `createOfferGroupForProductSwitch(input: CreateOfferGroupForProductSwitchInput!)`

- Return type: `CreateOfferGroupForProductSwitch`
- Description: Create an Offer Group with the offers a supply point can switch to. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4924: Unauthorized. - KT-CT-4719: No supply point found for identifier provided. - KT-CT-12401: Unable to create offer group. - KT-CT-15710: No offers are available for a product switch. - KT-CT-15713: Product switch is not supported for this supply point's market. - KT-CT-15704: Unable to determine the supply point for this offer. - KT-CT-15706: This offer cannot be accepted at this time. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOfferGroupForProductSwitchInput!` |  | The account and supply point to create the Offer Group for. |

## `createOfferGroupForQuoting(input: CreateOfferGroupForQuotingInput!)`

- Return type: `CreateOfferGroupForQuoting`
- Description: Create a quoting offer group. The possible errors that can be raised are: - KT-CT-12401: Unable to create offer group. - KT-CT-12403: Product offering not found. - KT-CT-12405: Missing rates for quoting. - KT-CT-12406: Product not configured correctly for quoting. - KT-CT-12428: Invalid offer selection. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOfferGroupForQuotingInput!` |  | Input fields for creating an offer group from a list of offers. |

## `createOnSiteJobsAppointment(appointmentBookingSessionId: UUID!, comments: String, slotId: UUID!)`

- Return type: `CreateOnSiteJobsAppointment`
- Description: Create an Appointment. The possible errors that can be raised are: - KT-CT-13030: Booking session not found. - KT-CT-13025: Booking session has expired. - KT-CT-13033: Slot not found. - KT-CT-13028: Agent not found. - KT-CT-13019: Vendor not found. - KT-CT-13034: Appointment already exists for this request. - KT-CT-13035: Request is inactive. - KT-CT-13032: Request does not exist. - KT-CT-13036: Booking service currently unavailable. - KT-CT-13037: Appointment reference not provided by booking service. - KT-CT-13031: Timeslot is no longer available. - KT-CT-13027: Booking system error occurred. - KT-CT-13056: Appointment cannot be rescheduled. - KT-CT-13044: Failed to update appointment slot. - KT-CT-13001: Appointment does not exist. - KT-CT-13063: Failed to derive property for the given supply points. - KT-CT-13006: No properties found for the given supply points. - KT-CT-13064: Provided supply point(s) not supported by the On-Site Jobs market manager. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentBookingSessionId` | `UUID!` |  | The appointment booking session ID to create an appointment. |
| `comments` | `String` |  | Comments for the appointment. Added on a new line after any comments on the appointment booking session. |
| `slotId` | `UUID!` |  | The slot ID to book the appointment for. |

## `createOnSiteJobsAppointmentWithDate(appointmentBookingDetails: OnSiteJobsAppointmentBookingDetailsInput, appointmentBookingSessionId: UUID, deadlineDate: Date, overrideAppointmentCheckWarnings: Boolean = false, preferredDate: Date!, requestId: UUID)`

- Return type: `CreateOnSiteJobsAppointmentWithDate`
- Description: Create an Appointment using DATE booking mode. Used when the booking flow does not require selecting a specific timeslot. The possible errors that can be raised are: - KT-CT-13032: Request does not exist. - KT-CT-13010: No booking adapter found for agent. - KT-CT-13020: Could not identify agent from property. - KT-CT-13021: Invalid job type. - KT-CT-13022: Work category not found for job type. - KT-CT-13057: Date booking mode is not applicable for this request. - KT-CT-13023: Appointment booking checks failed. - KT-CT-13024: Appointment booking checks returned warnings. - KT-CT-13028: Agent not found. - KT-CT-13019: Vendor not found. - KT-CT-13034: Appointment already exists for this request. - KT-CT-13035: Request is inactive. - KT-CT-13036: Booking service currently unavailable. - KT-CT-13037: Appointment reference not provided by booking service. - KT-CT-13027: Booking system error occurred. - KT-CT-13063: Failed to derive property for the given supply points. - KT-CT-13064: Provided supply point(s) not supported by the On-Site Jobs market manager. - KT-CT-13006: No properties found for the given supply points. - KT-CT-13073: Job type not available for self-serve booking. - KT-CT-13030: Booking session not found. - KT-CT-13025: Booking session has expired. - KT-CT-13002: Supply point not found. - KT-CT-13009: On site jobs Request already exists. - KT-CT-13042: Multiple supply points not supported by this booking adapter. - KT-CT-13029: Could not confirm duplicate property. - KT-CT-13066: Request reason is deprecated. - KT-CT-130113: Exactly one of request ID or appointment booking session ID is required. - KT-CT-130114: Appointment booking details are not allowed with an appointment booking session. - KT-CT-130115: Appointment booking details are required with a request ID. - KT-CT-130116: Overriding appointment check warnings is not allowed with an appointment booking session. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentBookingDetails` | `OnSiteJobsAppointmentBookingDetailsInput` |  | The appointment booking details. Required with requestId, and not allowed with appointmentBookingSessionId as the session already holds them. |
| `appointmentBookingSessionId` | `UUID` |  | The ID of an appointment booking session started without a request. Exactly one of requestId or appointmentBookingSessionId must be provided. |
| `deadlineDate` | `Date` |  | The deadline date for the appointment. |
| `overrideAppointmentCheckWarnings` | `Boolean` | `false` | Whether to override appointment booking check warnings. Defaults to False. Not allowed with appointmentBookingSessionId, as the checks are made when the session is started. |
| `preferredDate` | `Date!` |  | The preferred date for the appointment. |
| `requestId` | `UUID` |  | The ID of the request to book an appointment for. Exactly one of requestId or appointmentBookingSessionId must be provided. |

## `createOnSiteJobsAppointmentWithoutBooking(input: OnSiteJobsCreateAppointmentInput!)`

- Return type: `CreateOnSiteJobsAppointmentWithoutBooking`
- Description: Create an Appointment on Kraken without making a booking via the booking vendor system. This is typically used by booking vendors to inform Kraken about appointments created on their system. The possible errors that can be raised are: - KT-CT-13032: Request does not exist. - KT-CT-13035: Request is inactive. - KT-CT-13028: Agent not found. - KT-CT-13010: No booking adapter found for agent. - KT-CT-13034: Appointment already exists for this request. - KT-CT-13021: Invalid job type. - KT-CT-13018: Unable to record cancellation_category/cancellation_sub_category. - KT-CT-13039: Cancellation fields require CANCELLED status. - KT-CT-13027: Booking system error occurred. - KT-CT-13045: Failed to update appointment assets. - KT-CT-13050: Cannot provide both supply_point_identifier_to_market_name_mapping and supply_point_internal_id when creating assets. - KT-CT-13051: Supply point not found when creating assets. - KT-CT-13052: Multiple supply points found when creating assets. - KT-CT-13062: Datetime field must be timezone-aware. - KT-CT-13044: Failed to update appointment slot. - KT-CT-13088: Resolution reason code not found. - KT-CT-13089: Resolution reason code is not valid for the appointment status. - KT-CT-13090: Resolution reason code is not valid for the appointment's agent. - KT-CT-13091: Resolution reason code is no longer available. - KT-CT-13092: Resolution reason configuration is invalid. - KT-CT-13093: Resolution reason actions are invalid. - KT-CT-130105: Request status alignment is not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OnSiteJobsCreateAppointmentInput!` |  | The input objects required to create an Appointment on Kraken without making a booking. |

## `createOnSiteJobsAppointmentWithoutDateOrTime(appointmentBookingDetails: OnSiteJobsAppointmentBookingDetailsInput!, overrideAppointmentCheckWarnings: Boolean = false, requestId: UUID!)`

- Return type: `CreateOnSiteJobsAppointmentWithoutDateOrTime`
- Description: Create an Appointment using WITHOUT_DATE_OR_TIME booking mode. Used when the field agent arranges the appointment date and time externally. Once arranged, the field service system will inform on-site jobs of the date and time. The possible errors that can be raised are: - KT-CT-13032: Request does not exist. - KT-CT-13020: Could not identify agent from property. - KT-CT-13010: No booking adapter found for agent. - KT-CT-13022: Work category not found for job type. - KT-CT-13077: Without-date-or-time booking mode is not applicable for this request. - KT-CT-13023: Appointment booking checks failed. - KT-CT-13024: Appointment booking checks returned warnings. - KT-CT-13028: Agent not found. - KT-CT-13019: Vendor not found. - KT-CT-13037: Appointment reference not provided by booking service. - KT-CT-13034: Appointment already exists for this request. - KT-CT-13036: Booking service currently unavailable. - KT-CT-13035: Request is inactive. - KT-CT-13029: Could not confirm duplicate property. - KT-CT-13021: Invalid job type. - KT-CT-13073: Job type not available for self-serve booking. - KT-CT-13027: Booking system error occurred. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentBookingDetails` | `OnSiteJobsAppointmentBookingDetailsInput!` |  | The appointment booking details. |
| `overrideAppointmentCheckWarnings` | `Boolean` | `false` | Whether to override appointment booking check warnings. Defaults to False. |
| `requestId` | `UUID!` |  | The ID of the request to book an appointment for. |

## `createOnSiteJobsRequest(input: CreateOnSiteJobsRequestInputType!)`

- Return type: `CreateOnSiteJobsRequest`
- Description: Create a Request. The possible errors that can be raised are: - KT-CT-6622: Unauthorized. - KT-CT-13002: Supply point not found. - KT-CT-13003: Supply points must belong to the same account. - KT-CT-13004: No account found for the given supply points. - KT-CT-13006: No properties found for the given supply points. - KT-CT-13028: Agent not found. - KT-CT-13010: No booking adapter found for agent. - KT-CT-13007: At least one of the request checks failed. - KT-CT-13008: At least one of the request checks has warnings. - KT-CT-13009: On site jobs Request already exists. - KT-CT-13012: Viewer is not allowed to create a request. - KT-CT-13013: Reporter post init error. - KT-CT-13014: Request reason is not supported. - KT-CT-13015: Request sub_reason is not supported. - KT-CT-13041: User is not allowed to override request/appointment checks. - KT-CT-13042: Multiple supply points not supported by this booking adapter. - KT-CT-13045: Failed to update appointment assets. - KT-CT-13047: Multiple supply points found. - KT-CT-13048: Cannot provide both supply_point_identifier_to_market_name_mapping and supply_point_internal_ids. - KT-CT-13049: Neither supply_point_identifier_to_market_name_mapping nor supply_point_internal_ids provided. - KT-CT-13050: Cannot provide both supply_point_identifier_to_market_name_mapping and supply_point_internal_id when creating assets. - KT-CT-13051: Supply point not found when creating assets. - KT-CT-13052: Multiple supply points found when creating assets. - KT-CT-13059: Derived properties do not match. - KT-CT-13060: Derived accounts do not match. - KT-CT-13063: Failed to derive property for the given supply points. - KT-CT-13064: Provided supply point(s) not supported by the On-Site Jobs market manager. - KT-CT-13066: Request reason is deprecated. - KT-CT-13067: Provided sub-reason for request is invalid. - KT-CT-13068: Property required for this request. - KT-CT-13069: Account required for this request. - KT-CT-13070: Provided status for request is invalid. - KT-CT-13071: Provided reason for request is invalid. - KT-CT-13078: Account users cannot set external references on requests. - KT-CT-13079: Account does not exist. - KT-CT-13084: Request external reference is already in use for this agent. - KT-CT-13029: Could not confirm duplicate property. - KT-CT-13040: Agent not set on request. - KT-CT-13097: Request external reasons are not supported. - KT-CT-13098: Invalid custom fields for the request external reason. - KT-CT-13099: Request creation is not supported by the agent. - KT-CT-130100: Failed to create the request with the agent. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOnSiteJobsRequestInputType!` |  | The input objects required to create a Request. |

## `createOpportunityFileAttachment(input: CreateOpportunityFileAttachmentInput!)`

- Return type: `CreateOpportunityFileAttachment`
- Description: Creates an Opportunity File Attachment. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOpportunityFileAttachmentInput!` |  | Input to create an Opportunity File Attachment. |

## `createOpportunityForLead(input: CreateOpportunityForLeadInput!)`

- Return type: `CreateOpportunityForLead`
- Description: Create an opportunity for a lead with the provided details. The possible errors that can be raised are: - KT-CT-4415: Only one of streetAddress and structuredStreetAddress may be supplied. - KT-CT-8907: Lead not found. - KT-CT-8912: Funnel not found. - KT-CT-8913: Organisation is not valid to be assigned. - KT-CT-8919: Funnel initial stage not set. - KT-CT-8924: Unable to create opportunity. - KT-CT-8925: Unable to create opportunity. - KT-CT-8926: Unable to create opportunity. - KT-CT-8928: The funnel is not active and cannot be used to create this entity. - KT-CT-8930: Unable to parse address. - KT-CT-8931: Extra detail value is invalid. - KT-CT-8936: Only one address is required to create an opportunity. - KT-CT-8937: One or more Supply Points cannot be validated. - KT-CT-8946: A team must also be provided when assigning a user. - KT-CT-8947: The team you specified was not found. - KT-CT-8948: The user you specified was not found. - KT-CT-8949: The selected team does not belong to the specified partner. - KT-CT-8950: The selected user does not belong to the specified partner. - KT-CT-8951: The selected user is not a member of the specified team. - KT-CT-8964: The selected sales channel does not belong to the specified partner. - KT-CT-89102: A sales channel is required for this opportunity. - KT-CT-8996: Only one supply point is allowed per market on a domestic opportunity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOpportunityForLeadInput!` |  | Input fields for creating an opportunity for a lead. |

## `createOrUpdateLoyaltyCard(input: CreateOrUpdateLoyaltyCardInput!)`

- Return type: `CreateOrUpdateLoyaltyCardMutation`
- Description: Create or update a loyalty card for the given account user. The possible errors that can be raised are: - KT-CT-5412: No account user exists with the given id. - KT-CT-8610: Invalid data. - KT-CT-8611: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOrUpdateLoyaltyCardInput!` |  | Input fields for creating or updating a loyalty card. |

## `createOrUpdateProductPrices(input: CreateOrUpdateProductPricesInput!)`

- Return type: `CreateOrUpdateProductPricesOutput`
- Description: Create or update the prices of a product. The possible errors that can be raised are: - KT-CT-12008: Unable to find the product. - KT-CT-12009: Specified product does not have a specification. - KT-CT-12010: Unable to find the product's specification. - KT-CT-12011: The list of provided prices contains validation errors. - KT-CT-12013: Product prices would overwrite existing prices. - KT-CT-12073: Product prices contain overlapping validity periods. - KT-CT-12075: Historical prices must start in the past. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOrUpdateProductPricesInput!` |  |  |

## `createOrUpdateTimeSeriesEntries(input: CreateOrUpdateTimeSeriesEntriesInput!)`

- Return type: `CreateOrUpdateTimeSeriesEntries`
- Description: Create or update time series entries. The possible errors that can be raised are: - KT-CT-12014: Time series not found. - KT-CT-12015: Characteristics mismatch. - KT-CT-12016: Conflicting time series entries. - KT-CT-12017: Invalid time series entries period. - KT-CT-12038: Invalid time series entries granularity. - KT-CT-12040: Time series entries in use. - KT-CT-12076: Time series' fixing strategy does not allow arbitrary recorded at for its entries. - KT-CT-12077: Time series entry's updated recorded at value is earlier than the current value. - KT-CT-12078: Time series variant not found. - KT-CT-12079: Time series entry attributes are invalid. - KT-CT-12080: Time series entry 'params' has an invalid key. - KT-CT-12081: Time series entry updated period is too different. - KT-CT-12082: Time series entry supersession not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOrUpdateTimeSeriesEntriesInput!` |  | The time series input for time series entry creation or update. |

## `createOrganisationFileUpload(input: CreateOrganisationFileUploadInput!)`

- Return type: `CreateOrganisationFileUpload`
- Description: Register an organisation file after it has been uploaded, and send it to the virus scanner. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-7735: Invalid organisation file category. - KT-CT-7736: Organisation file was not uploaded. - KT-CT-7737: Unable to create organisation file. - KT-CT-7738: Invalid organisation file key. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateOrganisationFileUploadInput!` |  | Input fields for registering an uploaded organisation file. |

## `createPartnerUser(input: CreatePartnerUserInput!)`

- Return type: `CreatePartnerUser`
- Description: Create a partner user and assign them to a partner team. The possible errors that can be raised are: - KT-CT-7725: Unauthorized. - KT-CT-7726: Unauthorized. - KT-CT-7727: Invalid email address. - KT-CT-7728: Unable to create partner user. - KT-CT-13501: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreatePartnerUserInput!` |  | Input fields for creating a partner user and assigning them to a team. |

## `createPaymentActionIntent(input: CreatePaymentActionIntentInput!)`

- Return type: `CreatePaymentActionIntent`
- Description: Create a new payment action intent. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3980: Invalid ledger identifier. - KT-CT-3981: Unauthorized. - KT-CT-3982: Unauthorized. - KT-CT-3995: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreatePaymentActionIntentInput!` |  | Input fields for creating a payment action intent. |

## `createPaymentMethodActionIntent(input: CreatePaymentMethodActionIntentInput!)`

- Return type: `CreatePaymentMethodActionIntent`
- Description: Create a new payment method action intent. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3971: Instruction owners are not valid. - KT-CT-3979: Invalid ledger. - KT-CT-3980: Invalid ledger identifier. - KT-CT-3981: Unauthorized. - KT-CT-3982: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreatePaymentMethodActionIntentInput!` |  | Input fields for creating a payment method action intent. |

## `createPortfolio(input: CreatePortfolioInput)`

- Return type: `CreatePortfolio`
- Description: Create a new portfolio. The possible errors that can be raised are: - KT-CT-9402: Received an invalid brandCode. - KT-CT-9401: Received an invalid operationsTeamId. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreatePortfolioInput` |  | Input fields for creating a portfolio. |

## `createPortfolioUserRole(input: CreatePortfolioUserRoleInput)`

- Return type: `CreatePortfolioUserRole`
- Description: Mutation to create a new portfolio user role. This will effectively link the user to the portfolio giving them all the permissions enabled for the specific role. The possible errors that can be raised are: - KT-CT-9403: Received an invalid portfolioId. - KT-CT-9404: Received an invalid accountUserId. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreatePortfolioUserRoleInput` |  | Input fields for connecting a user to a portfolio. |

## `createPostEvents(input: CreatePostEventsInput!)`

- Return type: `CreatePostEvents`
- Description: Create post delivery events from external vendors. The possible errors that can be raised are: - KT-CT-9907: Post events batch size exceeded. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreatePostEventsInput!` |  | Batch of post events to create. |

## `createProduct(input: CreateProductInput!)`

- Return type: `CreateProductOutput`
- Description: Create a new product. The possible errors that can be raised are: - KT-CT-12003: Specified product brand does not exist. - KT-CT-12004: Invalid product tag type. - KT-CT-12005: A selection of a terms and conditions type does not exist. - KT-CT-12006: Provided product characteristic overrides are not in the correct format. - KT-CT-12007: Unable to create product. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateProductInput!` |  |  |

## `createQuote(input: CreateQuoteInput!)`

- Return type: `CreateQuote`
- Description: Create a quote for the provided CUPS Or Estimation. The possible errors that can be raised are: - KT-CT-4639: Unable to quote for the provided market identifier. - KT-CT-1501: Agreement not found. - KT-CT-4131: Invalid brand. - KT-CT-7719: Session not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateQuoteInput!` |  | Input for creating a quote. |

## `createQuoteForAccount(input: CreateQuoteForAccountInput!)`

- Return type: `CreateQuoteForAccount`
- Description: Create a quote for switching product. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided. - KT-CT-4616: Unable to create a quote. - KT-CT-4631: Unable to quote for the chosen market. - KT-CT-4645: No supply point found belonging to the account for the provided identifier. - KT-CT-4648: Prices are not available to quote this supply point. - KT-CT-4924: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateQuoteForAccountInput!` |  |  |

## `createQuoteForProducts(input: CreateQuoteForProductsInput!)`

- Return type: `QuoteRequest`
- Description: Create a quote. The possible errors that can be raised are: - KT-CT-4616: Unable to create a quote. - KT-ES-4601: Invalid product codes. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateQuoteForProductsInput!` |  |  |

## `createReferral(input: CreateReferralInput!)`

- Return type: `CreateReferral`
- Description: Create an account referral using an email address, personal link or code.This is for customers to refer other customers so it only works with friend referrals and not partner referrals. The possible errors that can be raised are: - KT-CT-6723: Unauthorized. - KT-CT-6710: Unable to create referral. - KT-CT-6711: Accounts may not self-refer. - KT-CT-6713: Referring and referred account brands do not match. - KT-CT-6712: Invalid reference. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateReferralInput!` |  | Input fields for creating a referral. |

## `createReminder(input: CreateReminderInput!)`

- Return type: `CreateReminder`
- Description: Create an account reminder. The possible errors that can be raised are: - KT-CT-1401: Invalid data. - KT-CT-1402: Unable to create account reminder. - KT-CT-1403: Missing user or team assignee. - KT-CT-1404: This reminder type is deprecated. - KT-CT-1405: Both user and team assignee provided. - KT-CT-1408: Missing account id. - KT-CT-1409: Missing business id. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateReminderInput!` |  | Input variables needed for creating an account reminder. |

## `createRetentionOfferGroup(input: CreateRetentionOfferGroupInput!)`

- Return type: `CreateRetentionOfferGroup`
- Description: Create the group of offers to send the customer for a retention agreement rollover. If the rollover already has an offer group the customer can still act on, it is returned instead. The possible errors that can be raised are: - KT-CT-13705: Agreement rollover not found. - KT-CT-13706: Agreement rollover has an invalid status for this operation. - KT-CT-13710: The rollover window has passed. - KT-CT-13711: The retention offer group is no longer available. - KT-CT-13712: No offerings are available for the retention rollover. - KT-CT-13713: Unable to create the retention offer group. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateRetentionOfferGroupInput!` |  | Input fields for creating a retention offer group. |

## `createScheduledTransactions(input: [CreateScheduledTransactionsInput]!)`

- Return type: `CreateScheduledTransactions`
- Description: Create scheduled transactions. The possible errors that can be raised are: - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-3830: Invalid action. - KT-CT-3831: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `[CreateScheduledTransactionsInput]!` |  | Input fields to create scheduled transactions. |

## `createShellAccount(input: CreateShellAccountInput!)`

- Return type: `CreateShellAccountPayload`
- Description: Create a shell account (a billable account with no property/energy supply). The possible errors that can be raised are: - KT-CT-4125: Unauthorized. - KT-CT-4131: Invalid brand. - KT-CT-4132: Period length must be MONTHLY, QUARTERLY or not set. - KT-CT-4133: Period day must be set if period is MONTHLY. - KT-CT-4134: Period day must be set if period is QUARTERLY. - KT-CT-4135: Period month must be set if period is QUARTERLY. - KT-CT-4138: Period day must be set if period multiplier > 1. - KT-CT-4139: Period month must be set if period multiplier > 1. - KT-CT-4141: Quarterly billing periods can't have period multiplier > 1. - KT-CT-4142: Missing business details info. - KT-CT-4143: Invalid companyName. - KT-CT-4144: Invalid companyNumber. - KT-CT-4120: Invalid urn. - KT-CT-4177: Unauthorized. - KT-CT-9403: Received an invalid portfolioId. - KT-CT-9405: User not associated to portfolio. - KT-CT-9406: Multiple users are associated with the portfolio. - KT-CT-9411: Brand does not match the portfolio's brand. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateShellAccountInput!` |  | Input fields for creating a shell account. |

## `createSolarWalletRelationship(input: CreateSolarWalletRelationshipType!)`

- Return type: `CreateSolarWalletRelationship`
- Deprecated: Yes (The 'createSolarWalletRelationship' field is deprecated. Use 'createCreditTransferPermission' mutation instead. - Marked as deprecated on 2025-02-10. - Scheduled for removal on or after 2025-08-10.)
- Description: Create solar wallet sharing credit between a solar wallet credit ledger and spain electricity ledger. The possible errors that can be raised are: - KT-ES-7805: The request to create a solar wallet sharing credit between ledgers was incomplete or malformed. - KT-CT-4123: Unauthorized. - KT-ES-4116: Account not found. - KT-ES-7809: There is no ledger of this type on this account.. - KT-ES-7806: Couldn't create sharing credit between ledgers because credit sharing ledger already exist. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateSolarWalletRelationshipType!` |  | Input fields for creating a solar wallet sharing credit between ledgers. |

## `createTimeSeriesPrices(input: CreateTimeSeriesPricesInput!)`

- Return type: `CreateTimeSeriesPrices`
- Deprecated: Yes (The 'createTimeSeriesPrices' field is deprecated. Please use the 'createOrUpdateTimeSeriesEntries' mutation instead. - Marked as deprecated on 2025-02-03. - Scheduled for removal on or after 2025-03-01.)
- Description: Create time series prices. The possible errors that can be raised are: - KT-CT-12014: Time series not found. - KT-CT-12015: Characteristics mismatch. - KT-CT-12016: Conflicting time series entries. - KT-CT-12017: Invalid time series entries period. - KT-CT-12038: Invalid time series entries granularity. - KT-CT-12040: Time series entries in use. - KT-CT-12076: Time series' fixing strategy does not allow arbitrary recorded at for its entries. - KT-CT-12077: Time series entry's updated recorded at value is earlier than the current value. - KT-CT-12078: Time series variant not found. - KT-CT-12079: Time series entry attributes are invalid. - KT-CT-12080: Time series entry 'params' has an invalid key. - KT-CT-12081: Time series entry updated period is too different. - KT-CT-12082: Time series entry supersession not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateTimeSeriesPricesInput!` |  | The time series input for price creation. |

## `deauthenticateDevice(input: DeAuthenticationInput)`

- Return type: `DeauthenticateDevice`
- Deprecated: Yes (The 'deauthenticateDevice' field is deprecated. Please use 'deauthenticateFlexDevice' instead. - Marked as deprecated on 2025-05-12. - Scheduled for removal on or after 2026-01-16. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/606/)
- Description: De-authenticate a registered device. The possible errors that can be raised are: - KT-CT-4301: Unable to find device for given account. - KT-CT-4350: Unable to de-authenticate device. - KT-CT-4352: This device cannot currently be de-authenticated. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeAuthenticationInput` |  |  |

## `deauthenticateFlexDevice(input: DeauthenticateFlexDeviceInput)`

- Return type: `DeauthenticateFlexDevice`
- Description: De-authenticate a registered device by device id. The possible errors that can be raised are: - KT-CT-4350: Unable to de-authenticate device. - KT-CT-4352: This device cannot currently be de-authenticated. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeauthenticateFlexDeviceInput` |  |  |

## `deductLoyaltyPoints(input: DeductLoyaltyPointsInput!)`

- Return type: `DeductLoyaltyPoints`
- Description: Deduct the specified number of Loyalty Points from the account. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-5420: Unauthorized. - KT-CT-9211: Invalid reason for loyalty points award. - KT-CT-9219: Loyalty points user not found. - KT-CT-9204: Negative or zero points set. - KT-CT-9205: Insufficient Loyalty Points. - KT-CT-9208: Invalid posted at datetime. - KT-CT-9221: Idempotency key already used on ledger entry. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeductLoyaltyPointsInput!` |  | Input fields for deducting Loyalty Points. |

## `deleteAccountReference(input: DeleteAccountReferenceInput!)`

- Return type: `DeleteAccountReference`
- Description: Delete a reference for a particular account and namespace. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-8310: Invalid data. - KT-CT-8312: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeleteAccountReferenceInput!` |  | Input fields for removing an account reference. |

## `deleteBoostCharge(input: DeleteBoostChargeInput)`

- Return type: `DeleteBoostCharge`
- Deprecated: Yes (The 'deleteBoostCharge' field is deprecated. Please use 'updateBoostCharge' instead. - Marked as deprecated on 2025-05-12. - Scheduled for removal on or after 2026-01-26. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/607/)
- Description: Stop any active boost charging. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4301: Unable to find device for given account. - KT-CT-4354: Unable to cancel boost charge. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeleteBoostChargeInput` |  |  |

## `deleteKnowledgeDatabaseArticle(input: DeleteKnowledgeDatabaseArticleInput!)`

- Return type: `DeleteKnowledgeDatabaseArticle`
- Description: Delete an article from the Knowledge Database. The possible errors that can be raised are: - KT-CT-15201: Article not found. - KT-CT-15203: Unable to delete the requested article. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeleteKnowledgeDatabaseArticleInput!` |  | Input fields for deleting a Knowledge Database article. |

## `deletePropertyDescendants(input: DeletePropertyDescendantsInput!)`

- Return type: `DeletePropertyDescendants`
- Description: Delete all descendants of a property in a hierarchy. This permanently deletes all descendant nodes (children, grandchildren, etc.) but keeps the property node itself in the hierarchy. This operation is idempotent - if the property is not in the hierarchy or has no descendants, it will succeed without error. The possible errors that can be raised are: - KT-CT-6622: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeletePropertyDescendantsInput!` |  | Input fields for deleting descendants from a property. |

## `deletePushNotificationBinding(input: DeletePushNotificationBindingInput!)`

- Return type: `DeletePushNotificationBinding`
- Description: Delete a device token used for push notifications. Only the calling user's binding for the given token and `externalProvider` is affected, making this a safe way to deregister a device on logout. This field requires the `Authorization` header to be set. The possible errors that can be raised are: - KT-CT-5411: Invalid token or no push notification binding found for the given account user. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeletePushNotificationBindingInput!` |  | Input fields for deleting a push notification binding. |

## `detachAgreementsFromContracts(input: DetachAgreementsFromContractsInput!)`

- Return type: `DetachAgreementsFromContractsOutput`
- Description: Detach a list of agreements from all contracts they are linked to. The possible errors that can be raised are: - KT-CT-1501: Agreement not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DetachAgreementsFromContractsInput!` |  | Input for detaching agreements from contracts. |

## `detachSupplyPointFromEstimationGroup(input: DetachSupplyPointFromEstimationGroupInput!)`

- Return type: `DetachSupplyPointFromEstimationGroup`
- Description: The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-13603: Supply Point does not exist. - KT-CT-13604: Supply point has no estimation group assigned. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DetachSupplyPointFromEstimationGroupInput!` |  | Input fields for detaching a supply point from an estimation group. |

## `deviceRegistration(input: DeviceRegistrationInput)`

- Return type: `DeviceRegistration`
- Deprecated: Yes (The 'deviceRegistration' field is deprecated. Please use 'startSmartFlexOnboarding' instead. - Marked as deprecated on 2025-09-08. - Scheduled for removal on or after 2026-03-01. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/678/)
- Description: Register a device (EV, battery or heat pump) for smart control. The possible errors that can be raised are: - KT-CT-4324: Device already registered error. - KT-CT-4321: Serializer validation error. - KT-CT-4312: Unable to register device. - KT-CT-4363: No capable devices found. - KT-CT-4364: Multiple devices found. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DeviceRegistrationInput` |  |  |

## `endContributionAgreement(input: EndContributionAgreementInput!)`

- Return type: `EndContributionAgreement`
- Description: End a contribution agreement for an account. The possible errors that can be raised are: - KT-CT-9603: Unable to find contribution agreement. - KT-CT-4123: Unauthorized. - KT-CT-9604: Unable to end contribution agreement. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `EndContributionAgreementInput!` |  | Input variables needed for ending a contribution agreement on an account. |

## `enqueueInboundCall(input: EnqueueInboundCallInput!)`

- Return type: `EnqueueInboundCall`
- Description: The possible errors that can be raised are: - KT-CT-11802: Call not found. - KT-CT-11803: Unable to enqueue the call. - KT-CT-11811: Callback requests are disabled. - KT-CT-11817: Invalid call ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `EnqueueInboundCallInput!` |  |  |

## `enrollAccountInLoyaltyProgram(input: EnrollAccountInLoyaltyProgramInput!)`

- Return type: `EnrollAccountInLoyaltyProgram`
- Description: Enroll an account into the loyalty program. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9213: ineligible loyalty points enrollment. - KT-CT-9210: Unhandled Loyalty Points exception. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-9229: Invalid membership fields. - KT-CT-9230: The scheme has no membership fields. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `EnrollAccountInLoyaltyProgramInput!` |  | The account number to enroll in the loyalty program. |

## `enrollment(input: EnrollmentInput!)`

- Return type: `EnrollmentInitiated`
- Description: Initiate an enrollment for an account and a set of supply points. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1602: Serializer validation error. - KT-CT-4410: Invalid postcode. - KT-CT-4412: The supplied address is not valid. - KT-CT-4501: Unauthorized. - KT-CT-7719: Session not found. - KT-CT-10312: Mutation not enabled in this environment. - KT-CT-10313: Failed to enroll account. - KT-CT-10314: This supply point is already on supply. - KT-CT-10315: Unable to begin enrollment journey due to invalid data. - KT-CT-6622: Unauthorized. - KT-CT-10340: House move enrollment is not enabled. - KT-CT-10302: Invalid data. - KT-CT-10356: A join supplier process is already linked to the house move. - KT-CT-10357: The house move enrollment has multiple supply points for a single market. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `EnrollmentInput!` |  | The Enrollment Input data for the Join Supplier. |

## `escalateInkConversation(input: EscalateInkConversationInput)`

- Return type: `EscalateInkConversation`
- Description: The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-7659: The Ink conversation could not be escalated. - KT-CT-7678: Session conversation cannot be reopened. - KT-CT-7682: The provided note is too long. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `EscalateInkConversationInput` |  | Input for escalating an Ink conversation to the team leader. |

## `extendAgreementPeriod(input: ExtendAgreementPeriodInput!)`

- Return type: `ExtendAgreementPeriod`
- Description: Extend the period of an agreement. The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-1501: Agreement not found. - KT-CT-1504: Account does not match with the agreement. - KT-CT-1505: Unable to edit agreement. - KT-CT-1506: Agreement period is not within the supply and property period. - KT-CT-1514: Extension valid_to date must be later than the current valid_to date. - KT-CT-1515: Agreement must have an end date to be extensible. - KT-CT-1518: The provided reason is too long. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ExtendAgreementPeriodInput!` |  | Input for extending the agreement period. |

## `fetchGeneratePaymentFingerprint(input: FetchGeneratePaymentFingerprintInput!)`

- Return type: `FetchGeneratePaymentFingerprint`
- Description: Fetch or generate payment fingerprint from vendor. The possible errors that can be raised are: - KT-CT-12101: Payment instruction not found. - KT-CT-12102: Payment vendor not supported. - KT-CT-12103: Missing payment metadata from vendor. - KT-CT-12104: Unable to fetch or generate payment fingerprint. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `FetchGeneratePaymentFingerprintInput!` |  |  |

## `fetchPreSignedLinkForOpportunityAttachment(input: FetchPreSignedLinkForOpportunityAttachmentInput!)`

- Return type: `FetchPreSignedLinkForOpportunityAttachment`
- Description: Fetch a pre-signed link for an opportunity file attachment. The possible errors that can be raised are: - KT-CT-8933: Opportunity file attachment not found. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `FetchPreSignedLinkForOpportunityAttachmentInput!` |  | Input fields for fetching a pre-signed link for an opportunity file attachment. |

## `forceReauthentication(input: ForceReauthenticationInput!)`

- Return type: `ForceReauthentication`
- Description: Force users of Kraken Tokens and refresh tokens issued to the viewer to reauthenticate. Calling this mutation will cause all Kraken Tokens and refresh tokens issued to the authenticated viewer before the mutation was called to become invalid. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ForceReauthenticationInput!` |  | Input object argument to the force-reauthentication mutation. |

## `generateAffiliatesAudioRecordingPreSignedUrl(input: GenerateAffiliatesAudioRecordingPreSignedUrlInput!)`

- Return type: `GenerateAffiliatesAudioRecordingPreSignedUrl`
- Description: Generate a pre-signed URL for uploading an audio file for use with affiliates. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GenerateAffiliatesAudioRecordingPreSignedUrlInput!` |  | Input fields for creating a pre-signed URL for uploading an audio file to S3. |

## `generateExternalMessagingUploadUrl(input: GenerateExternalMessagingUploadUrlInput!)`

- Return type: `GenerateExternalMessagingUploadUrl`
- Description: Generate a presigned S3 URL for uploading external messaging content (such as HTML body or attachments) directly to S3. The possible errors that can be raised are: - KT-CT-14223: External messaging file uploads are not enabled. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GenerateExternalMessagingUploadUrlInput!` |  | Input variables needed for generating an upload URL. |

## `generateInkPresignedUrl(input: GenerateInkPresignedUrlInput)`

- Return type: `GenerateInkPresignedUrl`
- Description: The possible errors that can be raised are: - KT-CT-7620: Channel not supported. - KT-CT-7618: Unable to process message. - KT-CT-7624: Error when generating the presigned URL. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GenerateInkPresignedUrlInput` |  | Input for generating a presigned URL. |

## `generateLeadsFileAttachmentDownloadPreSignedUrl(input: GenerateLeadsFileAttachmentDownloadPreSignedUrlInput!)`

- Return type: `GenerateLeadsFileAttachmentDownloadPreSignedUrl`
- Description: Generate a pre-signed URL for downloading a leads attachment file. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-8933: Opportunity file attachment not found. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GenerateLeadsFileAttachmentDownloadPreSignedUrlInput!` |  | Input fields for creating a pre-signed URL for downloading a lead file attachment from S3. |

## `generateLeadsFileAttachmentPreSignedUrl(input: GenerateLeadsFileAttachmentPreSignedUrlInput!)`

- Return type: `GenerateLeadsFileAttachmentsPreSignedUrl`
- Description: Generate a pre-signed URL for uploading a leads attachment file. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GenerateLeadsFileAttachmentPreSignedUrlInput!` |  | Input fields for creating a pre-signed URL for uploading a lead file attachment file to S3. |

## `generateOrganisationFileUploadPreSignedUrl(input: GenerateOrganisationFileUploadPreSignedUrlInput!)`

- Return type: `GenerateOrganisationFileUploadPreSignedUrl`
- Description: Generate a pre-signed URL for uploading an organisation file. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-7735: Invalid organisation file category. - KT-CT-7738: Invalid organisation file key. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GenerateOrganisationFileUploadPreSignedUrlInput!` |  | Input fields for creating a pre-signed URL for uploading an organisation file to S3. |

## `generatePreSignedToken(email: String!, numberOfDaysAllowed: Int!, scope: PreSignedTokenScope!)`

- Return type: `GeneratePreSignedToken`
- Description: Generate a pre-signed token with a set expiry time. The possible errors that can be raised are: - KT-CT-1128: Unauthorized. - KT-CT-1120: The Kraken Token has expired. - KT-CT-1131: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `email` | `String!` |  |  |
| `numberOfDaysAllowed` | `Int!` |  | The number of days that the token will be available for authentication (From now on). |
| `scope` | `PreSignedTokenScope!` |  | Define (and limit) the scope of the token. |

## `getEmbeddedSecretForNewPaymentInstruction(input: GetEmbeddedSecretForNewPaymentInstructionInput!)`

- Return type: `GetEmbeddedSecretForNewPaymentInstruction`
- Description: Get the client secret needed to create a new payment instruction using an embedded form. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3820: Received both ledger ID and number. - KT-CT-3979: Invalid ledger. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GetEmbeddedSecretForNewPaymentInstructionInput!` |  | Input fields for getting the client secret for an embedded new card payment method form. |

## `getEmbeddedSecretForNewPaymentInstructionWithoutAccount(input: GetEmbeddedSecretForNewPaymentInstructionWithoutAccountInput!)`

- Return type: `GetEmbeddedSecretForNewPaymentInstructionWithoutAccount`
- Description: Get the client secret needed to create a new stored payment instruction using an embedded form. This mutation is specifically for saving payment methods for future use, without immediately creating a payment instruction tied to a specific ledger or account. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GetEmbeddedSecretForNewPaymentInstructionWithoutAccountInput!` |  | Input fields for getting the client secret for an embedded new card payment method form. |

## `getHostedUrlForNewPaymentInstruction(input: GetHostedUrlForNewPaymentInstructionInput!)`

- Return type: `GetHostedUrlForNewPaymentInstruction`
- Description: Get the external URL where the user can set up a payment instruction. The possible errors that can be raised are: - KT-CT-1128: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3979: Invalid ledger. - KT-CT-39144: Hosted payment instruction setup is unavailable for the requested instruction type. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GetHostedUrlForNewPaymentInstructionInput!` |  | Input fields for getting the external URL for setting up a payment instruction. |

## `getOrCreateAgreement(input: CreateAgreementInput!)`

- Return type: `GetOrCreateAgreement`
- Description: Get an existing agreement or create a new one if it doesn't exist. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-4719: No supply point found for identifier provided. - KT-CT-4910: No product exists with the given input. - KT-CT-1503: Agreement valid_to date must be later than valid_from date. - KT-CT-1509: Unable to create agreement. - KT-CT-1511: Cannot create overlapping agreement. - KT-CT-1512: Account type does not support agreements. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CreateAgreementInput!` |  | Input fields for getting or creating an agreement. |

## `getOrCreateRetentionRolloverAgreement(input: GetOrCreateRetentionRolloverAgreementInput!)`

- Return type: `GetOrCreateRetentionRolloverAgreement`
- Description: Get the agreement a retention agreement rollover rolls the customer on to, or create it from the offer they accepted and complete the rollover. The new agreement starts when the ending agreement ends, and the customer is sent a confirmation unless the rollover's comms are suppressed. A rollover that already has its agreement is returned as it is. If the agreement can't be created, the rollover is put into the ERROR status so it can be reset. The possible errors that can be raised are: - KT-CT-13705: Agreement rollover not found. - KT-CT-13706: Agreement rollover has an invalid status for this operation. - KT-CT-13707: Agreement rollover has an invalid type for this operation. - KT-CT-13720: The retention rollover has no offer group. - KT-CT-13721: No retention offer has been accepted. - KT-CT-13722: The agreement has already been rolled over. - KT-CT-13723: Unable to create the agreement from the retention offer. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GetOrCreateRetentionRolloverAgreementInput!` |  | Input fields for getting or creating a retention agreement rollover's agreement. |

## `grantUserAccessToBusiness(input: GrantUserAccessToBusinessInput!)`

- Return type: `GrantUserAccessToBusiness`
- Description: Grant user access to the business using the provided role. The possible errors that can be raised are: - KT-CT-5463: Unauthorized. - KT-CT-11107: Unauthorized. - KT-CT-13501: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GrantUserAccessToBusinessInput!` |  |  |

## `importTrancheRate(input: ImportTrancheRateInput!)`

- Return type: `ImportTrancheRate`
- Description: Import a tranche rate for a given contract and market. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-15111: Tranche target not found. - KT-CT-15112: A tranche rate already exists for this target and calculation period. - KT-CT-15113: Invalid tranche rate input. - KT-CT-15114: The provided calculation period does not line up with the calculation period frequency for this tranche target. - KT-CT-15115: Contract not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ImportTrancheRateInput!` |  | Input fields for importing a tranche rate. |

## `initializeAccount(input: BaseInitializeAccountInput!)`

- Return type: `InitializeAccountResult`
- Description: Initialize account for sign up. Returns the existing account if matching datafound for the provided input, otherwise creates a new account. The possible errors that can be raised are: - KT-CT-10324: Mutation not enabled in this environment. - KT-CT-10325: Input data has invalid format. - KT-CT-10326: An error occurred when trying to initialize the account. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `BaseInitializeAccountInput!` |  |  |

## `initializeUser(input: BaseInitializeUserInput!)`

- Return type: `InitializeUserResult`
- Description: Initialize user for sign up. Returns an existing user if matching datafound for the provided input, otherwise creates a new one. The possible errors that can be raised are: - KT-CT-10327: Mutation not enabled in this environment. - KT-CT-10328: Input data has invalid format. - KT-CT-10329: An error occurred when trying to initialize the user. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `BaseInitializeUserInput!` |  |  |

## `initiateAgreementRescission(input: InitiateAgreementRescissionInput!)`

- Return type: `InitiateAgreementRescission`
- Description: Initiate an agreement rescission. This mutation allows a user to start the rescission process for an agreement. A rescission will only be allowed if the agreement is eligible. The possible errors that can be raised are: - KT-CT-1501: Agreement not found. - KT-CT-14103: Rescission is not configured. - KT-CT-14104: Agreement is not eligible for rescission. - KT-CT-14105: Failed to initiate rescission workflow. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InitiateAgreementRescissionInput!` |  | Input fields for initiating an agreement rescission. |

## `initiateHostedStandalonePayment(input: InitiateHostedStandalonePaymentInput!)`

- Return type: `InitiateHostedStandalonePayment`
- Description: Initiate a standalone payment and return the url where the customer can complete it. The possible errors that can be raised are: - KT-CT-1128: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3943: Invalid ledger. - KT-CT-3957: No collection method provided. - KT-CT-3958: Provide either ledger ID or ledger number. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InitiateHostedStandalonePaymentInput!` |  | Input fields for initiating a standalone payment. |

## `initiateProductSwitch(input: InitiateProductSwitchInput!)`

- Return type: `InitiateProductSwitch`
- Description: Do a product switch for a user. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4619: Quote with given code not found. - KT-CT-4624: Unable to accept the given product code. - KT-CT-4924: Unauthorized. - KT-CT-4626: No product selected for the given quote code. - KT-CT-4719: No supply point found for identifier provided. - KT-CT-1509: Unable to create agreement. - KT-CT-1507: Agreement product switch date is not within the acceptable range. - KT-CT-1516: Requested product switch is not valid. - KT-CT-4640: Unable to get market or client params from quoted product. - KT-CT-4627: No products are available for this quote. - KT-CT-15701: Provide exactly one of a quoted product or an offer. - KT-CT-15702: Offer not found. - KT-CT-15703: This offer cannot be used for a product switch. - KT-CT-15704: Unable to determine the supply point for this offer. - KT-CT-15705: The offer's switch date no longer matches the requested date. - KT-CT-12402: Unable to accept offer. - KT-CT-15706: This offer cannot be accepted at this time. - KT-CT-15707: An active product switch process already exists for this supply point. - KT-CT-15708: This offer's quote is missing a component for one of its products. - KT-CT-15709: This offer's quote component cannot be used for a product switch. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InitiateProductSwitchInput!` |  | Initiate a product switch for a specific supply point given a valid product and account number. |

## `initiateStandalonePayment(input: InitiateStandalonePaymentInput!)`

- Return type: `InitiateStandalonePayment`
- Description: Initiate a standalone payment and return the client secret required to complete it. The possible errors that can be raised are: - KT-CT-3820: Received both ledger ID and number. - KT-CT-4177: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3943: Invalid ledger. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InitiateStandalonePaymentInput!` |  | Input fields for initiating a standalone payment. |

## `instigateLeaveSupplier(input: BaseLeaveSupplierInput!)`

- Return type: `LeaveSupplierInstigated`
- Description: Instigate a leave supplier process or update an existing process. The possible errors that can be raised are: - KT-CT-10304: Mutation not enabled in this environment. - KT-CT-4501: Unauthorized. - KT-CT-10301: Unable to instigate leave supplier process. - KT-CT-10330: Unsupported leave supplier type. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `BaseLeaveSupplierInput!` |  |  |

## `instigateLeaveSupplierForCollectionProcess(input: InstigateLeaveSupplierForCollectionProcessInputType!)`

- Return type: `InstigateLeaveSupplierForCollectionProcess`
- Description: Instigate a leave supplier (debt disconnection) for a collection process: build the input, call instigateLeaveSupplier over HTTP forwarding the caller's token, and associate the returned leave supplier process back to the record. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-10301: Unable to instigate leave supplier process. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InstigateLeaveSupplierForCollectionProcessInputType!` |  | Input for instigating a leave supplier for a collection process. |

## `invalidatePaymentInstruction(input: InvalidatePaymentInstructionInput!)`

- Return type: `InvalidatePaymentInstruction`
- Description: Invalidate an existing instruction. The possible errors that can be raised are: - KT-CT-3926: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InvalidatePaymentInstructionInput!` |  | Input fields for invalidating a payment instruction from an embedded form. |

## `invalidatePreSignedToken(input: InvalidatePreSignedTokenInput!)`

- Return type: `InvalidatePreSignedToken`
- Description: Invalidate a previously issued expiring/pre-signed token. To invalidate tokens issued to a particular user, use InvalidatePreSignedTokensForUser mutation. The possible errors that can be raised are: - KT-CT-1129: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InvalidatePreSignedTokenInput!` |  |  |

## `invalidatePreSignedTokensForUser(input: InvalidatePreSignedTokensForUserInput!)`

- Return type: `InvalidatePreSignedTokensForUser`
- Description: Invalidate pre-signed tokens previously issued to a particular user. This mutation can invalidate all pre-signed tokens issued to a customer, or only tokens of a given scope. The possible errors that can be raised are: - KT-CT-1129: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InvalidatePreSignedTokensForUserInput!` |  |  |

## `invalidateRefreshToken(input: InvalidateRefreshTokenInput!)`

- Return type: `InvalidateRefreshToken`
- Description: Invalidate a previously issued refresh token. To invalidate tokens issued to a particular user, use InvalidateRefreshTokensForUser. The possible errors that can be raised are: - KT-CT-1130: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InvalidateRefreshTokenInput!` |  |  |

## `invalidateRefreshTokensForUser(input: InvalidateRefreshTokensForUserInput!)`

- Return type: `InvalidateRefreshTokensForUser`
- Description: Invalidate all refresh tokens previously issued to a particular user. The possible errors that can be raised are: - KT-CT-1128: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InvalidateRefreshTokensForUserInput!` |  |  |

## `joinSupplierAcceptTermsAndConditions(input: JoinSupplierAcceptTermsAndConditionsInput!)`

- Return type: `JoinSupplierAcceptTermsAndConditions`
- Description: Accept terms and conditions for a join supplier process. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4501: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `JoinSupplierAcceptTermsAndConditionsInput!` |  |  |

## `linkAccountToBusiness(input: LinkAccountToBusinessInput!)`

- Return type: `LinkAccountToBusiness`
- Description: Link an account to a business. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11104: Business role already allocated. - KT-CT-11105: Business role already allocated. - KT-CT-11106: Unauthorized. - KT-CT-11107: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LinkAccountToBusinessInput!` |  | Input fields for linking an account to a business. |

## `linkCustomerBusinessToLegalEntity(input: LinkCustomerBusinessToLegalEntityInput!)`

- Return type: `LinkCustomerBusinessToLegalEntity`
- Description: Link a customer business to a legal entity. The possible errors that can be raised are: - KT-CT-15601: Unauthorized. - KT-CT-11107: Unauthorized. - KT-CT-15607: Customer business already linked to a legal entity. - KT-CT-15608: Legal entity already linked to a customer business. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LinkCustomerBusinessToLegalEntityInput!` |  | The input required to link a customer business to a legal entity. |

## `linkInternalCompanyToLegalEntity(input: LinkInternalCompanyToLegalEntityInput!)`

- Return type: `LinkInternalCompanyToLegalEntity`
- Description: Link an internal company to a legal entity. The possible errors that can be raised are: - KT-CT-15601: Unauthorized. - KT-CT-14401: Unauthorized. - KT-CT-15610: Internal company already linked to a legal entity. - KT-CT-15611: Legal entity already linked to an internal company. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LinkInternalCompanyToLegalEntityInput!` |  | The input required to link an internal company to a legal entity. |

## `linkPartnerToLegalEntity(input: LinkPartnerToLegalEntityInput!)`

- Return type: `LinkPartnerToLegalEntity`
- Description: Link a partner to a legal entity. The possible errors that can be raised are: - KT-CT-15601: Unauthorized. - KT-CT-7734: Unauthorized. - KT-CT-15613: Partner already linked to a legal entity. - KT-CT-15614: Legal entity already linked to a partner. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LinkPartnerToLegalEntityInput!` |  | The input required to link a partner to a legal entity. |

## `linkUserToLine(input: LinkUserToLineInput!)`

- Return type: `LinkUserToLineResponse`
- Description: Link an AccountUser to a LINE account. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `LinkUserToLineInput!` |  | Input fields to link an account user with LINE. |

## `markPrintBatchAsProcessed(printBatchId: ID!)`

- Return type: `MarkPrintBatchAsProcessed`
- Description: Mark a closed print batch as processed. The possible errors that can be raised are: - KT-CT-9011: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `printBatchId` | `ID!` |  |  |

## `masqueradeAuthentication(masqueradeToken: String!, userId: String!)`

- Return type: `MasqueradeAuthentication`
- Description: Provide a temporary token to get an auth token. This is intended to allow support users to view customer data through the brand interface. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `masqueradeToken` | `String!` |  | The masquerade token issued by the support site. |
| `userId` | `String!` |  | The ID of the AccountUser to masquerade as. |

## `moveToBucket(input: MoveToBucketInput)`

- Return type: `MoveToBucket`
- Description: The possible errors that can be raised are: - KT-CT-7612: The Ink conversation was not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `MoveToBucketInput` |  | Input for moving a conversation to a bucket. |

## `nextOperationsTeamRoundRobin(teamGroupName: String!)`

- Return type: `NextOperationsTeamRoundRobin`
- Description: The possible errors that can be raised are: - KT-CT-10820: Operations team group not found. - KT-CT-10821: No active teams in operations team group. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `teamGroupName` | `String!` |  | The name of the operations team group to select from. |

## `obtainKrakenToken(input: ObtainJSONWebTokenInput!)`

- Return type: `ObtainKrakenJSONWebToken`
- Description: Create a Kraken Token (JWT) for authentication. Provide the required input fields to obtain the token. The token should be used as the `Authorization` header for any authenticated requests. The possible errors that can be raised are: - KT-CT-1135: Invalid data. - KT-CT-1134: Invalid data. - KT-CT-11334: Account user API access is not enabled. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ObtainJSONWebTokenInput!` |  | Input fields that can be used to obtain a Json Web Token (JWT) for authentication to the API. |

## `obtainLongLivedRefreshToken(input: ObtainLongLivedRefreshTokenInput!)`

- Return type: `ObtainLongLivedRefreshToken`
- Description: Obtain a long-lived refresh token. This mutation is limited to authorized third-party organizations only. Account users can only generate short-lived refresh tokens, obtainable from the 'refreshToken' field in the 'obtainKrakenToken' mutation. The possible errors that can be raised are: - KT-CT-1120: The Kraken Token has expired. - KT-CT-1121: Please use Kraken Token to issue long-lived refresh tokens. - KT-CT-1132: Unauthorized. - KT-CT-1122: Long-lived refresh tokens can only be issued for account users. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ObtainLongLivedRefreshTokenInput!` |  | Input fields for obtaining a long-lived refresh token to extend the expiry claim of a Kraken token. |

## `ocppAuthentication(input: OCPPAuthenticationInput)`

- Return type: `OCPPAuthentication`
- Deprecated: Yes (The 'ocppAuthentication' field is deprecated. OCPP device onboarding through this mutation is no longer supported. Use `startSmartFlexOnboarding` for device onboarding. - Marked as deprecated on 2026-11-23. - Scheduled for removal on or after 2027-01-23. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/01a20f4b-1e58-7821-9ad4-22df3d8f1186/)
- Description: Open Charge Point Protocol (OCPP) authentication. Take the given OCPP authentication details and trigger OCPP authentication. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4301: Unable to find device for given account. - KT-CT-4310: Unable to register OCPP authentication details. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OCPPAuthenticationInput` |  |  |

## `pauseCollectionProcess(input: PauseCollectionProcessInput!)`

- Return type: `PauseCollectionProcess`
- Description: Manually pause a collection process. Finite pauses must last at least 1 calendar day. The current maximum is read from the dynamic setting COLLECTION_PROCESS_MANUAL_PAUSE_MAX_LENGTH_DAYS; if unset, the deployed client default applies (shared default: 90 days). Omit pauseLength or pass null to pause until manually resumed. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-11214: Invalid pause length for collection process. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PauseCollectionProcessInput!` |  | Details for pausing a collection process. |

## `pauseDunning(input: PauseDunningInputType!)`

- Return type: `PauseDunning`
- Description: Pause the dunning process for an account. The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-11301: Account not in a dunning process for the given path name. - KT-CT-11302: No active dunning process found. - KT-CT-11303: Multiple active dunning processes found. - KT-CT-11304: Dunning pause process failed verifying the dates. - KT-CT-11305: Pausing the dunning process failed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PauseDunningInputType!` |  | Input variables needed for pausing a dunning process for an account. |

## `payoutReferralForAccount(input: PayoutReferralForAccountInput!)`

- Return type: `PayoutReferralForAccount`
- Description: Pay out a referral reward for an account. The possible errors that can be raised are: - KT-CT-6712: Invalid reference. - KT-CT-6723: Unauthorized. - KT-CT-6730: Referral cannot be paid out. - KT-CT-6731: The account is unrelated to the referral. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PayoutReferralForAccountInput!` |  | Input fields for paying out a referral for an account. |

## `pickTimeslotForOnSiteJobsAppointment(appointmentBookingSessionId: UUID!, slotId: UUID!)`

- Return type: `PickTimeslotForOnSiteJobsAppointment`
- Description: Pick a timeslot for an appointment that requires one. Used to complete a booking made via the WITHOUT_DATE_OR_TIME booking mode. The possible errors that can be raised are: - KT-CT-13030: Booking session not found. - KT-CT-13025: Booking session has expired. - KT-CT-13033: Slot not found. - KT-CT-13001: Appointment does not exist. - KT-CT-13043: Cannot update appointment as it has terminal status. - KT-CT-13044: Failed to update appointment slot. - KT-CT-13019: Vendor not found. - KT-CT-13036: Booking service currently unavailable. - KT-CT-13027: Booking system error occurred. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentBookingSessionId` | `UUID!` |  | The appointment booking session ID to pick a timeslot with. |
| `slotId` | `UUID!` |  | The slot ID to book the appointment for. |

## `postCredit(input: PostCreditInput!)`

- Return type: `PostCredit`
- Description: Post credit to a ledger. The possible errors that can be raised are: - KT-CT-5317: Cannot post a credit before the earliest allowed date. - KT-CT-5316: Invalid data. - KT-CT-5318: Idempotency key already used on a credit. - KT-CT-5311: The credit reason with the requested code is deprecated. - KT-CT-5312: The credit reason with the requested code does not exist. - KT-CT-5313: An error occurred whilst posting the credit. - KT-CT-3820: Received both ledger ID and number. - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PostCreditInput!` |  | Input fields for posting a credit. |

## `prepareAccount(input: PrepareAccountInput!)`

- Return type: `PrepareAccountResult`
- Description: Prepare account for sign up. Returns the existing account and/or user if matching datafound for the provided input, otherwise creates a new account and account user. The possible errors that can be raised are: - KT-CT-10303: Mutation not enabled in this environment. - KT-CT-10316: Input data has invalid format. - KT-CT-10322: A user with this email address already exists. - KT-CT-10317: An error occured when trying to prepare the account. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PrepareAccountInput!` |  |  |

## `publishTransactionalMessagingExternalTrigger(input: PublishTransactionalMessagingExternalTriggerInput!)`

- Return type: `PublishTransactionalMessagingExternalTrigger`
- Description: Publish an externally defined transactional messaging trigger. The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-5421: Account user not found. - KT-CT-9901: Invalid trigger type code. - KT-CT-9905: Top-level context fields are missing. - KT-CT-9906: Template variables do not match the defined schema. - KT-CT-9908: Invalid recipient information. - KT-CT-9909: Invalid recipient information. - KT-CT-9910: Invalid input field combination. - KT-CT-9912: Required context entity not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PublishTransactionalMessagingExternalTriggerInput!` |  | Input fields to publish an external transactional messaging trigger. |

## `publishTransactionalMessagingTrigger(input: PublishTransactionalMessagingTriggerInput!)`

- Return type: `PublishTransactionalMessagingTrigger`
- Description: Publish a trigger within the transactional messaging service. The possible errors that can be raised are: - KT-CT-9901: Invalid trigger type code. - KT-CT-9902: Invalid trigger type params. - KT-CT-9903: Trigger type cannot be published externally. - KT-CT-9912: Required context entity not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `PublishTransactionalMessagingTriggerInput!` |  | Input fields to publish a transactional messaging trigger. |

## `purchaseVoucher(idempotencyKey: String, input: PurchaseVoucherInput!)`

- Return type: `PurchaseVoucher`
- Description: Purchase a voucher. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4178: No account found with given account number. - KT-CT-3820: Received both ledger ID and number. - KT-CT-13201: Invalid voucher type. - KT-CT-3924: Unauthorized. - KT-CT-13204: A voucher purchase with this idempotency key already exists. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `idempotencyKey` | `String` |  | Optional idempotency key to prevent duplicate purchases on retry. If provided and already used, the mutation returns an error instead of creating a duplicate purchase. |
| `input` | `PurchaseVoucherInput!` |  |  |

## `purchaseVouchers(idempotencyKey: String, input: [PurchaseVoucherInput]!)`

- Return type: `PurchaseVouchers`
- Description: Purchase multiple vouchers. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4178: No account found with given account number. - KT-CT-3820: Received both ledger ID and number. - KT-CT-13201: Invalid voucher type. - KT-CT-3924: Unauthorized. - KT-CT-13202: Exactly one of chargeAmountInCents or chargeAmountInCentsWithTax expected. - KT-CT-13203: Multiple account numbers found in voucher batch. - KT-CT-13204: A voucher purchase with this idempotency key already exists. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `idempotencyKey` | `String` |  | Optional idempotency key to prevent the entire batch from being processed more than once on retry. If provided and already used, the mutation returns an error instead of creating duplicate purchases. |
| `input` | `[PurchaseVoucherInput]!` |  | The list of vouchers to purchase. |

## `reactivateCollectionProcessRecord(input: ReactivateCollectionProcessRecordInputType!)`

- Return type: `ReactivateCollectionProcessRecord`
- Description: Reactivate a Collection Process Record that was previously activated. Unlike UpdateCollectionProcessRecordToActive, this mutation does not require or update the external_reference field. Use this when reactivating a collection process that already has an external_reference set from its initial activation. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-11217: Invalid collection process record status for reactivation. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ReactivateCollectionProcessRecordInputType!` |  | Input variables needed for reactivating a collection process record. |

## `recordActivatedPaymentMethod(input: RecordActivatedPaymentMethodInput!)`

- Return type: `RecordActivatedPaymentMethod`
- Description: Record an activated payment method. The possible errors that can be raised are: - KT-CT-1601: Value cannot be empty. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3822: Unauthorized. - KT-CT-3987: Invalid payment method type code. - KT-CT-3991: Received no financial account details. - KT-CT-3992: Received multiple financial account details. - KT-CT-3993: The type of financial account details does not match the provided payment method type. - KT-CT-3994: Unauthorized. - KT-CT-39111: Payment method type not valid for stored details. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordActivatedPaymentMethodInput!` |  | Details about the activated payment method. |

## `recordCancelledPayment(input: RecordCancelledPaymentInput!)`

- Return type: `RecordCancelledPayment`
- Description: Record one or more cancelled payments. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3986: Received no input for action intent. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordCancelledPaymentInput!` |  | Details about the cancelled payments. |

## `recordChargedBackPayment(input: RecordChargedBackPaymentInput!)`

- Return type: `RecordChargedBackPayment`
- Description: Record one or more charged back payments. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3985: Received multiple inputs for action intent. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordChargedBackPaymentInput!` |  | Details about the charged back payments. |

## `recordDepositAgreementAccepted(input: DepositAgreementInput!)`

- Return type: `RecordDepositAgreementAccepted`
- Description: Record the customer's acceptance of a deposit agreement. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DepositAgreementInput!` |  | Input fields for recording a deposit agreement acceptance. |

## `recordFailedPayment(input: RecordFailedPaymentInput!)`

- Return type: `RecordFailedPayment`
- Description: Record one or more failed payments. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3985: Received multiple inputs for action intent. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordFailedPaymentInput!` |  | Details about the failed payments. |

## `recordFailedPayout(input: RecordFailedPayoutInput!)`

- Return type: `RecordFailedPayout`
- Description: Record one or more failed payouts. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordFailedPayoutInput!` |  | Details about the failed payouts. |

## `recordInitiatedPayment(input: RecordInitiatedPaymentInput!)`

- Return type: `RecordInitiatedPayment`
- Description: Record one or more initiated payments. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3985: Received multiple inputs for action intent. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordInitiatedPaymentInput!` |  | Details about the initiated payments. |

## `recordInitiatedPayout(input: RecordInitiatedPayoutInput!)`

- Return type: `RecordInitiatedPayout`
- Description: Record one or more initiated payouts. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordInitiatedPayoutInput!` |  | Details about the initiated payouts. |

## `recordInvalidatedPaymentMethod(input: RecordInvalidatedPaymentMethodInput!)`

- Return type: `RecordInvalidatedPaymentMethod`
- Description: Record an invalidated payment method. The possible errors that can be raised are: - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3996: Unauthorized. - KT-CT-3997: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordInvalidatedPaymentMethodInput!` |  | Details about the invalidated payment method. |

## `recordLoyaltySettlement(input: RecordLoyaltySettlementInput!)`

- Return type: `RecordLoyaltySettlement`
- Description: Record the outcome of a loyalty settlement, once the third party has worked through the settlement file. The points balance of customers doesn't change. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9210: Unhandled Loyalty Points exception. - KT-CT-9231: Loyalty settlement not found. - KT-CT-9232: Loyalty settlement already recorded. - KT-CT-9233: Batch reference already used. - KT-CT-9234: Loyalty settlement not supported. - KT-CT-9235: Loyalty settlement status invalid. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordLoyaltySettlementInput!` |  | Input fields for recording a loyalty settlement. |

## `recordPendingPayment(input: RecordPendingPaymentInput!)`

- Return type: `RecordPendingPayment`
- Description: Record one or more pending payments. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3985: Received multiple inputs for action intent. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordPendingPaymentInput!` |  | Details about the pending payments. |

## `recordSalesInteraction(input: RecordSalesInteractionInput!)`

- Return type: `RecordSalesInteraction`
- Description: Record a sales interaction by creating an opportunity and lead. The product offering can be given by its code, in which case the version active at the time of the call is used. Supply points are checked against the product offering. A supply point with submitted industryData skips the industry fetch and is built from that data alone, so it must cover every field the market requires. Otherwise, industry data is fetched for each market that has a configured validator. An additional contact, such as an account representative, can be recorded with the account holder when the sale creates a new lead. The possible errors that can be raised are: - KT-CT-4415: Only one of streetAddress and structuredStreetAddress may be supplied. - KT-CT-4121: Invalid phone number. - KT-CT-4126: Invalid landline number. - KT-CT-3940: Invalid data. - KT-CT-1605: Invalid input. - KT-CT-8990: External direct debit service is temporarily unavailable. - KT-CT-4127: Invalid mobile number. - KT-CT-8901: Unable to create lead. - KT-CT-8902: Unable to create lead. - KT-CT-8907: Lead not found. - KT-CT-8912: Funnel not found. - KT-CT-8913: Organisation is not valid to be assigned. - KT-CT-8993: The letter of authority could not be found on the broker organisation. - KT-CT-8919: Funnel initial stage not set. - KT-CT-8930: Unable to parse address. - KT-CT-8931: Extra detail value is invalid. - KT-CT-8935: National ID bad input. - KT-CT-8936: Only one address is required to create an opportunity. - KT-CT-8937: One or more Supply Points cannot be validated. - KT-CT-8941: Invalid language preference code. - KT-CT-8946: A team must also be provided when assigning a user. - KT-CT-8947: The team you specified was not found. - KT-CT-8948: The user you specified was not found. - KT-CT-8949: The selected team does not belong to the specified partner. - KT-CT-8950: The selected user does not belong to the specified partner. - KT-CT-8951: The selected user is not a member of the specified team. - KT-CT-8954: Unable to store payment method reference on lead. - KT-CT-8956: Conflicting address inputs. - KT-CT-8958: A lead contact must have at least one role. - KT-CT-8964: The selected sales channel does not belong to the specified partner. - KT-CT-89102: A sales channel is required for this opportunity. - KT-CT-8986: Invalid lead type. - KT-CT-8988: Business not found. - KT-CT-8989: Duplicate business number. - KT-CT-8991: Lead type is not available. - KT-CT-8995: `leadType` must be provided. - KT-CT-8997: No lead type is configured. - KT-CT-9017: Consent type not found. - KT-CT-10009: Provided term term is not of the valid format. - KT-CT-10010: Duplicate term type found in the provided term set. - KT-CT-12401: Unable to create offer group. - KT-CT-12402: Unable to accept offer. - KT-CT-12403: Product offering not found. - KT-CT-12405: Missing rates for quoting. - KT-CT-12428: Invalid offer selection. - KT-CT-12429: Partner commission not found. - KT-CT-12430: Partner commission required. - KT-CT-12431: At least one supply point is required for a quote. - KT-CT-12432: Mandatory rate overrides missing. - KT-CT-8975: Supply point market is not sold by the product offering. - KT-CT-8977: Supply point industry data is invalid. - KT-CT-8978: Supply point industry data could not be fetched. - KT-CT-8996: Only one supply point is allowed per market on a domestic opportunity. - KT-CT-8981: This lead cannot have a legal entity. - KT-CT-8982: Unable to save the legal entity. - KT-CT-8983: Legal entity not found. - KT-CT-8998: The legal entity's details aren't enough or valid for an active legal entity. - KT-CT-8999: The same supply point was given more than once. - KT-CT-8934: Lead contact details missing account representative. - KT-CT-8940: Lead contact role already exists. - KT-CT-8976: There is already one contact with the role account representative for this lead. - KT-CT-8994: Lead contact role is not available. - KT-CT-89100: The additional contact can only be set when the sale creates a new lead. - KT-CT-89101: The additional contact can't have the account holder's national ID. - KT-CT-89103: Either a business number or a legal entity data needs to be provided. - KT-CT-89104: Conflicting product offering inputs. - KT-CT-89105: No active sellable product offering for this code. - KT-CT-89108: The contact's name doesn't match their national ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordSalesInteractionInput!` |  | Input fields for recording a sales interaction. |

## `recordSuccessfulPayment(input: RecordSuccessfulPaymentInput!)`

- Return type: `RecordSuccessfulPayment`
- Description: Record one or more successful payments. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3985: Received multiple inputs for action intent. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordSuccessfulPaymentInput!` |  | Details about the successful payments. |

## `recordSuccessfulPayout(input: RecordSuccessfulPayoutInput!)`

- Return type: `RecordSuccessfulPayout`
- Description: Record one or more successful payouts. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-3986: Received no input for action intent. - KT-CT-3987: Invalid payment method type code. - KT-CT-3988: Number of items in list exceeds maximum value. - KT-CT-39143: Invalid UUID format. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RecordSuccessfulPayoutInput!` |  | Details about the successful payouts. |

## `redeemLoyaltyPointsForAccountCredit(input: RedeemLoyaltyPointsInput!)`

- Return type: `RedeemLoyaltyPointsForAccountCredit`
- Description: Redeem the specified number of Loyalty Points as account credit. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9201: No Loyalty Point ledger found for the user. - KT-CT-9202: Loyalty Points adapter not configured. - KT-CT-9203: No ledger entries for the ledger. - KT-CT-9205: Insufficient Loyalty Points. - KT-CT-9206: Indivisible points. - KT-CT-9204: Negative or zero points set. - KT-CT-9208: Invalid posted at datetime. - KT-CT-9209: Negative Loyalty Points balance. - KT-CT-9210: Unhandled Loyalty Points exception. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-9236: This loyalty scheme can't be converted to account credit. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RedeemLoyaltyPointsInput!` |  | Input fields for redeeming Loyalty Points. |

## `redeemReferralClaimCode(input: RedeemReferralClaimCodeInput!)`

- Return type: `RedeemReferralClaimCode`
- Description: Redeem the referral claim code from certain referral scheme. The possible errors that can be raised are: - KT-CT-6723: Unauthorized. - KT-CT-6724: Referral claim code not found. - KT-CT-6725: Referral claim code redeeming error. - KT-CT-6726: Referral claim code has already been redeemed. - KT-CT-6727: Referral claim code is not available. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RedeemReferralClaimCodeInput!` |  | Input fields for redeeming referral code. |

## `refundPayment(input: RefundPaymentInput!)`

- Return type: `RefundPayment`
- Description: Refund a cleared payment. The possible errors that can be raised are: - KT-CT-3924: Unauthorized. - KT-CT-3928: Idempotency key used for another repayment request. - KT-CT-3929: The payment is not in a refundable state. - KT-CT-3933: Refund amount greater than payment amount. - KT-CT-3937: Payment not eligible for refund. - KT-CT-3938: Partial refund not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RefundPaymentInput!` |  | Input fields for refunding a payment. |

## `refundVoucher(input: RefundVoucherInput!)`

- Return type: `RefundVoucher`
- Description: Refund a voucher purchase. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-13205: Voucher purchase not found. - KT-CT-13206: Voucher has already been redeemed and cannot be refunded. - KT-CT-13207: Voucher has already been refunded. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RefundVoucherInput!` |  | The input for the refund voucher mutation. |

## `regenerateSecretKey`

- Return type: `RegenerateSecretKey`
- Description: Regenerate the live secret key for the authenticated user. The possible errors that can be raised are: - KT-CT-11100: API key authentication unavailable. - KT-CT-11334: Account user API access is not enabled. - KT-CT-1113: Disabled GraphQL field requested.

## `registerCustomerAsset(input: RegisterCustomerAssetInput!)`

- Return type: `RegisterCustomerAsset`
- Description: Register a new customer asset for an account The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1128: Unauthorized. - KT-CT-6622: Unauthorized. - KT-CT-14602: Customer asset already exists. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RegisterCustomerAssetInput!` |  | Input fields for registering a device. |

## `registerEvChargerLead(lead: EVChargerLeadZohoType)`

- Return type: `RegisterEVChargerLead`
- Description: Register an EV Charger lead to Zoho. The possible errors that can be raised are: - KT-ES-7803: The request to Chipiron was incomplete or malformed. - KT-ES-7804: The request to Chipiron caused a conflict - might you be trying to create a duplicate? - KT-ES-7802: The request to Chipiron was not fulfilled correctly. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `lead` | `EVChargerLeadZohoType` |  |  |

## `registerLeadFlowStatusEvent(input: RegisterLeadFlowStatusEventInput!)`

- Return type: `RegisterLeadFlowStatusEvent`
- Description: Register a flow status event for a lead. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RegisterLeadFlowStatusEventInput!` |  | Input fields for registering a flow status event for a Lead. |

## `registerOpportunityFlowStatusEvent(input: RegisterOpportunityFlowStatusEventInput!)`

- Return type: `RegisterOpportunityFlowStatusEvent`
- Description: Register a flow status event for an opportunity. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RegisterOpportunityFlowStatusEventInput!` |  | Input fields for registering a flow status event for a opportunity. |

## `registerPhoneLead(input: TelephoneLeadType)`

- Return type: `RegisterPhoneLead`
- Description: Register a phone lead by creating a Lead instance from a telephone number and partner reference. The possible errors that can be raised are: - KT-ES-8910: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TelephoneLeadType` |  |  |

## `registerPushNotificationBinding(input: RegisterPushNotificationBindingInput!)`

- Return type: `RegisterPushNotificationBinding`
- Description: Register a device token to receive push notifications for an app. Bindings are keyed on the token and the application resolved from `bundleId`, `externalProvider` and `service`, so repeated calls with the same token and app update the existing binding rather than creating duplicates. The binding is always assigned to the calling user, so re-registering a token from a shared device transfers it to the current caller. This field requires the `Authorization` header to be set. The possible errors that can be raised are: - KT-CT-5428: Multiple applications match the given bundle ID. - KT-CT-5429: Invalid push notification service. - KT-CT-5430: Invalid push notification service for the external provider. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RegisterPushNotificationBindingInput!` |  | Input fields for creating an push notification binding. |

## `registerSolarSimulatorDirectSale(input: SolarSimulatorDirectSaleInput)`

- Return type: `SolarSimulatorDirectSaleOutput`
- Description: Create a solar direct sale. The possible errors that can be raised are: - KT-ES-7803: The request to Chipiron was incomplete or malformed. - KT-ES-7802: The request to Chipiron was not fulfilled correctly. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SolarSimulatorDirectSaleInput` |  |  |

## `registerSolarSimulatorLead(input: SolarSimulatorLeadInput)`

- Return type: `SolarSimulatorLeadOutput`
- Description: Create a solar lead. The possible errors that can be raised are: - KT-ES-7803: The request to Chipiron was incomplete or malformed. - KT-ES-7802: The request to Chipiron was not fulfilled correctly. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SolarSimulatorLeadInput` |  |  |

## `removeBankDetailsForLead(input: RemoveBankDetailsForLeadInput!)`

- Return type: `RemoveBankDetailsForLead`
- Description: Soft delete the payment method reference for a lead. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-8955: Payment method reference does not match. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RemoveBankDetailsForLeadInput!` |  | Input for removing payment details from a lead. |

## `removeCampaignFromAccount(input: RemoveCampaignFromAccountInput!)`

- Return type: `RemoveCampaignFromAccount`
- Description: The possible errors that can be raised are: - KT-CT-7424: Failed to remove campaign from account. - KT-CT-7426: The account is not part of the given campaign. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RemoveCampaignFromAccountInput!` |  | Input variables needed for removing a campaign from an account. |

## `removeCampaignItems(input: RemoveCampaignItemsInput!)`

- Return type: `RemoveCampaignItems`
- Description: The possible errors that can be raised are: - KT-CT-11501: Voice campaign not found. - KT-CT-11502: Cannot remove items from multiple campaigns at once. - KT-CT-11505: Voice campaign item not found. - KT-CT-11506: Invalid campaign ID. - KT-CT-11507: Invalid campaign item ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RemoveCampaignItemsInput!` |  |  |

## `removeItemsFromRiskList(input: [RiskListItemInputType]!)`

- Return type: `RemoveItemsFromRiskList`
- Description: Remove existing items from the risk list. The possible errors that can be raised are: - KT-CT-12106: Risk list item removal failed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `[RiskListItemInputType]!` |  | A list of risk list items to remove. |

## `removePartnerUserFromTeam(input: RemovePartnerUserFromTeamInput!)`

- Return type: `RemovePartnerUserFromTeam`
- Description: Remove an existing partner user from a partner team. The possible errors that can be raised are: - KT-CT-7725: Unauthorized. - KT-CT-7726: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RemovePartnerUserFromTeamInput!` |  | Input fields for removing a partner user from a team. |

## `removePropertyFromHierarchy(input: RemovePropertyFromHierarchyInput!)`

- Return type: `RemovePropertyFromHierarchy`
- Description: Remove a property from a hierarchy. This operation is idempotent - if the property is not in the hierarchy, it will succeed without error. When a property is removed, its descendants are reparented to the removed property's parent. If removing a root node, its children become new root nodes. The possible errors that can be raised are: - KT-CT-6622: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RemovePropertyFromHierarchyInput!` |  | Input fields for removing a property from a hierarchy. |

## `replacePartnerReferences(input: ReplacePartnerReferencesInputType!)`

- Return type: `ReplacePartnerReferences`
- Description: Replace the references for a partner organisation. The possible errors that can be raised are: - KT-CT-7701: The affiliate organisation was not found. - KT-CT-7732: The supplied reference namespace is not configured for this client. - KT-CT-7733: Another partner organisation already has a reference with this value in this namespace. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ReplacePartnerReferencesInputType!` |  | Input fields for setting partner references. |

## `requestDoubleOptIn(input: DoubleOptInInput)`

- Return type: `RequestDoubleOptIn`
- Description: Request a double opt in for a consent. This mutation will create a consent with a value of PENDING and publish a double opt-in requested transactional messaging trigger. The possible errors that can be raised are: - KT-CT-9019: Invalid input. - KT-CT-9018: Account not found. - KT-CT-1111: Unauthorized. - KT-CT-9016: Consent management not enabled. - KT-CT-9017: Consent type not found. - KT-CT-9023: Consent already accepted. - KT-CT-1199: Too many requests. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `DoubleOptInInput` |  |  |

## `requestPasswordReset(input: RequestPasswordResetInput!)`

- Return type: `RequestPasswordResetOutputType`
- Description: Provide the email address of an account user to send them an email with instructions on how to reset their password. The possible errors that can be raised are: - KT-CT-11331: Invalid input data. - KT-CT-11332: Invalid data. - KT-CT-1149: Unable to request password reset. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RequestPasswordResetInput!` |  | Input fields for requesting a password reset email. |

## `requestPrintedBill(input: RequestPrintedBillInput!)`

- Return type: `RequestPrintedBill`
- Description: Request an issued bill to be printed and (re)posted to billing address of the account. The possible errors that can be raised are: - KT-CT-3824: Unauthorized. - KT-CT-9705: The billing document has not been issued. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RequestPrintedBillInput!` |  | Input fields to request a printed bill. |

## `rescindContract(input: RescindContractInput!)`

- Return type: `RescindContractOutput`
- Description: Rescind an existing contract. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10040: Unable to rescind contract. - KT-CT-10075: Contract could not be rescinded. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RescindContractInput!` |  |  |

## `resetPassword(input: ResetPasswordMutationInput!)`

- Return type: `ResetPasswordMutationPayload`
- Deprecated: Yes (The 'resetPassword' field is deprecated. Please use `resetUserPassword` instead. - Marked as deprecated on 2024-12-04. - Scheduled for removal on or after 2025-06-01. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/81/)
- Description: Reset the password of an account user indicated by the userId to the value supplied. The possible errors that can be raised are: - KT-CT-1149: Unable to request password reset. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ResetPasswordMutationInput!` |  | Input for resetting a password. |

## `resetUserPassword(input: ResetUserPasswordInput!)`

- Return type: `ResetUserPasswordOutput`
- Description: Reset the password of an account user. Raises `KT-CT-5450` if password validation fails. Inspect the `validationErrors` extension to get the exact validation error: ```json { "data": {"resetUserPassword": null}, "errors": [ { "message": "Password is invalid.", "path": ["resetUserPassword"], "extensions": { "errorType": "VALIDATION", "errorCode": "KT-CT-5450", "errorDescription": "Given password fails password policy requirements.", "validationErrors": [ { "code": "password_too_short", "message": "This password is too short. It must contain at least 7 characters.", "inputPath": ["input", "password"] }, { "code": "password_too_common", "message": "This password is too common.", "inputPath": ["input", "password"] } ] } } ] } ``` The validation error's `code` can be any of - `password_too_short` - `password_too_common` - `password_reused` - `password_matches_current` - `password_has_too_few_numeric_characters` - `password_has_too_few_special_characters` - `password_has_too_few_lowercase_characters` - `password_has_too_few_uppercase_characters` - `password_contains_account_number` - `password_contains_part_of_email_address` The possible errors that can be raised are: - KT-CT-4125: Unauthorized. - KT-CT-1132: Unauthorized. - KT-CT-5450: Password is invalid. - KT-CT-1149: Unable to request password reset. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ResetUserPasswordInput!` |  | Input fields for resetting an account user's password. |

## `restorePreviousAgreement(input: RestorePreviousAgreementInput!)`

- Return type: `RestorePreviousAgreement`
- Description: Restore the agreement that was in place immediately before a rescinded agreement started. This mutation reopens the previous agreement, restoring the customer to the state they were in before the rescinded agreement. The possible errors that can be raised are: - KT-CT-1518: The provided reason is too long. - KT-CT-14101: Agreement rescission not found. - KT-CT-14106: No previous agreement to restore. - KT-CT-14107: Previous agreement has already ended. - KT-CT-14108: Previous agreement cannot be reopened. - KT-CT-14109: Supply point bundle agreements are not supported. - KT-CT-14111: Agreement rescission is not in progress. - KT-CT-14112: Rescinded agreement has not been revoked. - KT-CT-14113: Previous agreement's termination state is unknown. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RestorePreviousAgreementInput!` |  | Input fields for restoring the previous agreement. |

## `resumeCollectionProcess(input: ResumeCollectionProcessInput!)`

- Return type: `ResumeCollectionProcess`
- Description: Manually resume a collection process. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-11215: Unable to resume, collection process is not paused. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ResumeCollectionProcessInput!` |  | Details for resuming a collection process. |

## `resumeControl(input: AccountNumberInput)`

- Return type: `ResumeDeviceControl`
- Deprecated: Yes (The 'resumeControl' field is deprecated. Please use 'updateDeviceSmartControl' instead. - Marked as deprecated on 2024-09-17. - Scheduled for removal on or after 2025-12-11. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/468/)
- Description: Resume control of a device after having been away from home, so that the device can be charged again according to the set preferences. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4301: Unable to find device for given account. - KT-CT-4359: Unable to resume device control. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AccountNumberInput` |  |  |

## `retireCustomerAsset(input: RetireCustomerAssetInput!)`

- Return type: `RetireCustomerAsset`
- Description: Retire a customer asset for an account The possible errors that can be raised are: - KT-CT-14603: Unable to retire customer asset. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RetireCustomerAssetInput!` |  | Input fields for retiring a customer asset. |

## `reverseEnrollment(input: ReverseEnrollmentInput!)`

- Return type: `EnrollmentReversed`
- Description: Reverse an enrollment (Join Supplier process). The possible errors that can be raised are: - KT-CT-10312: Mutation not enabled in this environment. - KT-CT-10318: Enrollment process not found. - KT-CT-10349: Enrollment process is not reversible. - KT-CT-10350: Enrollment process can still be cancelled. - KT-CT-10351: Enrollment process being cancelled cannot be reversed. - KT-CT-10352: Market actions cannot be reversed for this enrollment process. - KT-CT-10353: Failed to reverse enrollment process. - KT-CT-10354: Enrollment reversal cut-off has passed. - KT-CT-10355: Enrollment reversal is not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ReverseEnrollmentInput!` |  | The input required to reverse an enrollment. |

## `reverseLeaveSupplier(input: ReverseLeaveSupplierInput!)`

- Return type: `LeaveSupplierReversed`
- Description: Reverse a leave supplier process. The possible errors that can be raised are: - KT-CT-10304: Mutation not enabled in this environment. - KT-CT-10302: Invalid data. - KT-CT-10341: Leave supplier process is not reversible. - KT-CT-10342: Leave supplier process can still be cancelled. - KT-CT-10343: Leave supplier process being cancelled cannot be reversed. - KT-CT-10344: Leave supplier reversal cut-off has passed. - KT-CT-10345: Occupier leave with real join cannot be reversed. - KT-CT-10346: Market action reversal is not supported for this leave supplier process. - KT-CT-10347: Failed to reverse leave supplier process. - KT-CT-10348: Leave supplier reversal is missing required dependencies. - KT-CT-1607: Value cannot be empty. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ReverseLeaveSupplierInput!` |  |  |

## `revokeAgreement(input: RevokeAgreementInput!)`

- Return type: `RevokeAgreement`
- Description: Revoke an agreement. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-1501: Agreement not found. - KT-CT-1502: Billed agreements cannot be revoked. - KT-CT-1518: The provided reason is too long. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RevokeAgreementInput!` |  | Input fields for revoking an agreement. |

## `revokeContract(input: RevokeContractInput!)`

- Return type: `RevokeContractOutput`
- Description: Revoke an existing contract. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10041: Contract is already rescinded. - KT-CT-10022: Contract already terminated. - KT-CT-10023: Contract is already revoked. - KT-CT-10024: Contract already expired. - KT-CT-10032: Contract has already started. - KT-CT-10071: Contract could not be revoked. - KT-CT-10074: Contract is already novated. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RevokeContractInput!` |  |  |

## `revokePartnerUserAccess(input: RevokePartnerUserAccessInput!)`

- Return type: `RevokePartnerUserAccess`
- Description: Permanently revoke a partner user access. The possible errors that can be raised are: - KT-CT-7701: The affiliate organisation was not found. - KT-CT-7725: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RevokePartnerUserAccessInput!` |  | Input fields for deleting a partner user. |

## `revokeUserAccessFromBusiness(input: RevokeUserAccessFromBusinessInput!)`

- Return type: `RevokeUserAccessFromBusiness`
- Description: Revoke the selected role from the user for the business. The possible errors that can be raised are: - KT-CT-5463: Unauthorized. - KT-CT-11107: Unauthorized. - KT-CT-13501: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RevokeUserAccessFromBusinessInput!` |  |  |

## `runAgreementRollover(input: RunAgreementRolloverInput!)`

- Return type: `RunAgreementRollover`
- Description: Run an agreement rollover. The possible errors that can be raised are: - KT-CT-13705: Agreement rollover not found. - KT-CT-13706: Agreement rollover has an invalid status for this operation. - KT-CT-13709: Agreement rollover workflow has an invalid status for this operation. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RunAgreementRolloverInput!` |  | Input for running an agreement rollover. |

## `saveCreditCheckOutcome(input: SaveCreditCheckOutcomeInput!)`

- Return type: `SaveCreditCheckOutcome`
- Description: Save the outcome of a credit check. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-10703: Input data is invalid. - KT-CT-10706: Entity not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SaveCreditCheckOutcomeInput!` |  | The credit check outcome to validate and persist. |

## `saveLeadLegalEntity(input: SaveLeadLegalEntityInput!)`

- Return type: `SaveLeadLegalEntity`
- Description: Link a business lead to a legal entity: an existing one, updated first if details are given, or a new draft one created with the given details. Legal entities are never matched by name: find an existing one with the `legalEntitiesByName` query. The request must be made on behalf of a support user. Only a business lead can have a legal entity. The possible errors that can be raised are: - KT-CT-4415: Only one of streetAddress and structuredStreetAddress may be supplied. - KT-CT-8930: Unable to parse address. - KT-CT-1111: Unauthorized. - KT-CT-8907: Lead not found. - KT-CT-8981: This lead cannot have a legal entity. - KT-CT-8987: Lead contact does not belong to lead. - KT-CT-8982: Unable to save the legal entity. - KT-CT-8983: Legal entity not found. - KT-CT-8984: Active legal entities can't be updated. - KT-CT-8985: Give either an existing legal entity or a new one. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SaveLeadLegalEntityInput!` |  | The lead and the legal entity to link to it. |

## `scheduleQuoteFollowUp(input: QuoteShareInput!)`

- Return type: `ScheduleQuoteFollowUp`
- Description: Schedule a quote follow-up to the provided recipient. The possible errors that can be raised are: - KT-CT-4619: Quote with given code not found. - KT-CT-4632: Invalid recipient information. - KT-CT-4633: Mutation not enabled in this environment. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `QuoteShareInput!` |  |  |

## `selectChargePointMakeForSmartFlexOnboarding(input: SelectChargePointMakeInput!)`

- Return type: `SelectChargePointMakeForSmartFlexOnboarding`
- Deprecated: Yes (The 'selectChargePointMakeForSmartFlexOnboarding' field is deprecated. Please use 'selectFromListForSmartFlexOnboarding' instead. - Marked as deprecated on 2026-01-05. - Scheduled for removal on or after 2026-07-05.)
- Description: Select the charge point make to complete the onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectChargePointMakeInput!` |  |  |

## `selectChargePointVariantForSmartFlexOnboarding(input: SelectChargePointVariantInput!)`

- Return type: `SelectChargePointVariantForSmartFlexOnboarding`
- Deprecated: Yes (The 'selectChargePointVariantForSmartFlexOnboarding' field is deprecated. Please use 'selectFromListForSmartFlexOnboarding' instead. - Marked as deprecated on 2026-01-05. - Scheduled for removal on or after 2026-07-05.)
- Description: Select the charge point model variant to complete the onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectChargePointVariantInput!` |  |  |

## `selectDeviceTypeForSmartFlexOnboarding(input: SelectDeviceTypeInput!)`

- Return type: `SelectDeviceTypeForSmartFlexOnboarding`
- Deprecated: Yes (The 'selectDeviceTypeForSmartFlexOnboarding' field is deprecated. Please use 'selectFromListForSmartFlexOnboarding' instead. - Marked as deprecated on 2026-01-05. - Scheduled for removal on or after 2026-07-05.)
- Description: Select the device type to proceed in the onboarding journey. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectDeviceTypeInput!` |  |  |

## `selectFromListForSmartFlexOnboarding(input: SelectFromListInput!)`

- Return type: `SelectFromListForSmartFlexOnboarding`
- Description: Select from a list of options presented (in a step that inherits from SelectFromList). The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectFromListInput!` |  |  |

## `selectInverterMakeForSmartFlexOnboarding(input: SelectInverterMakeInput!)`

- Return type: `SelectInverterMakeForSmartFlexOnboarding`
- Deprecated: Yes (The 'selectInverterMakeForSmartFlexOnboarding' field is deprecated. Please use 'selectFromListForSmartFlexOnboarding' instead. - Marked as deprecated on 2026-01-05. - Scheduled for removal on or after 2026-07-05.)
- Description: Select the inverter make to complete the onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectInverterMakeInput!` |  |  |

## `selectProducts(input: SelectProductsInput!)`

- Return type: `SelectProducts`
- Description: Mark chosen quoted products for quoted supply points on a quote request as selected. The possible errors that can be raised are: - KT-CT-4619: Quote with given code not found. - KT-CT-4634: Quoted product with given id not found. - KT-CT-4626: No product selected for the given quote code. - KT-CT-4635: Missing a quoted product for at least one quoted supply point on the quote request. - KT-CT-4636: Quoted product not linked to a product. - KT-CT-4646: Attempted to select multiple products for the same quoted supply point. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectProductsInput!` |  |  |

## `selectUserVehicleForSmartFlexOnboarding(input: SelectUserVehicleInput!)`

- Return type: `SelectUserVehicleForSmartFlexOnboarding`
- Deprecated: Yes (The 'selectUserVehicleForSmartFlexOnboarding' field is deprecated. Please use 'selectFromListForSmartFlexOnboarding' instead. - Marked as deprecated on 2026-01-05. - Scheduled for removal on or after 2026-07-05.)
- Description: Select the user's vehicle to complete the onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectUserVehicleInput!` |  |  |

## `selectVehicleMakeForSmartFlexOnboarding(input: SelectVehicleMakeInput!)`

- Return type: `SelectVehicleMakeForSmartFlexOnboarding`
- Deprecated: Yes (The 'selectVehicleMakeForSmartFlexOnboarding' field is deprecated. Please use 'selectFromListForSmartFlexOnboarding' instead. - Marked as deprecated on 2026-01-05. - Scheduled for removal on or after 2026-07-05.)
- Description: Select the vehicle make to complete the onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectVehicleMakeInput!` |  |  |

## `selectVehicleOrChargePointForSmartFlexOnboarding(input: SelectVehicleOrChargePointInput!)`

- Return type: `CompleteSelectVehicleOrChargePointForSmartFlexOnboarding`
- Description: Select the vehicle or charge point to complete the onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectVehicleOrChargePointInput!` |  |  |

## `selectVehicleVariantForSmartFlexOnboarding(input: SelectVehicleVariantInput!)`

- Return type: `SelectVehicleVariantForSmartFlexOnboarding`
- Deprecated: Yes (The 'selectVehicleVariantForSmartFlexOnboarding' field is deprecated. Please use 'selectFromListForSmartFlexOnboarding' instead. - Marked as deprecated on 2026-01-05. - Scheduled for removal on or after 2026-07-05.)
- Description: Select the vehicle model variant to complete the onboarding step. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SelectVehicleVariantInput!` |  |  |

## `sendAgreementRescissionConfirmation(input: SendAgreementRescissionMessageInput!)`

- Return type: `SendAgreementRescissionConfirmation`
- Description: Publish a transactional message confirming an agreement rescission. The possible errors that can be raised are: - KT-CT-14101: Agreement rescission not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SendAgreementRescissionMessageInput!` |  | Input fields for sending a message. |

## `sendInkOutboundMessage(input: SendInkOutboundMessageInput)`

- Return type: `SendInkOutboundMessage`
- Description: Send an Ink outbound message. The possible errors that can be raised are: - KT-CT-7625: Invalid email address. - KT-CT-7650: Cannot send messages to internal handles. - KT-CT-7670: Invalid mutation input. - KT-CT-7671: Could not send message. - KT-CT-7672: Invalid outbound handle. - KT-CT-7679: Session conversation cannot be closed or snoozed when sending a message. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SendInkOutboundMessageInput` |  | Input for sending an Ink outbound message. |

## `sendOfferQuoteSummary(input: OfferQuoteSummaryInput!)`

- Return type: `SendOfferQuoteSummary`
- Description: Send an offer quote summary to all active account users. The possible errors that can be raised are: - KT-CT-4619: Quote with given code not found. - KT-CT-4178: No account found with given account number. - KT-CT-12407: The offer group does not contain an accepted offer. - KT-CT-5518: Account user not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OfferQuoteSummaryInput!` |  |  |

## `sendQuoteSummary(input: QuoteShareInput!)`

- Return type: `SendQuoteSummary`
- Description: Send a quote summary to the provided recipient. The possible errors that can be raised are: - KT-CT-4619: Quote with given code not found. - KT-CT-4178: No account found with given account number. - KT-CT-4632: Invalid recipient information. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `QuoteShareInput!` |  |  |

## `sendRetentionOfferGroup(input: SendRetentionOfferGroupInput!)`

- Return type: `SendRetentionOfferGroup`
- Description: Send a retention agreement rollover's offer group to the customer, if a send is due, and return the offer group's current status. The possible errors that can be raised are: - KT-CT-13705: Agreement rollover not found. - KT-CT-13707: Agreement rollover has an invalid type for this operation. - KT-CT-13714: Retention offer group not found. - KT-CT-13715: The rollover window has passed. - KT-CT-13725: Unable to send the retention offer group. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SendRetentionOfferGroupInput!` |  | Input fields for sending a retention offer group. |

## `sendTrustpilotReviewInvitation(input: SendTrustpilotReviewInvitationInput!)`

- Return type: `SendTrustpilotReviewInvitation`
- Description: Send a Trustpilot review invitation email to an account user. The possible errors that can be raised are: - KT-CT-1128: Unauthorized. - KT-CT-5523: Invalid account or account user. - KT-CT-5524: Account user does not have an email address. - KT-CT-5525: Unable to send the Trustpilot review invitation. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SendTrustpilotReviewInvitationInput!` |  | Input variables needed to send a Trustpilot review invitation. |

## `sendVerificationEmail(input: SendVerificationEmailInput!)`

- Return type: `SendVerificationEmail`
- Description: Verify user's email address. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-12107: Account user number is required. - KT-CT-12108: Account number is required. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SendVerificationEmailInput!` |  |  |

## `setDevicePreferences(input: SmartFlexDevicePreferencesInput!)`

- Return type: `SmartFlexDeviceInterface`
- Description: Set the user preferences for a device. The possible errors that can be raised are: - KT-CT-4314: Unable to get provider details. - KT-CT-4321: Serializer validation error. - KT-CT-4374: An error occurred while trying to set your device preferences. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SmartFlexDevicePreferencesInput!` |  | The device preference details to be updated. |

## `setInverterPreferences(input: InverterPreferencesInput)`

- Return type: `SmartFlexDeviceInterface`
- Description: Update the preferences for an inverter device. The possible errors that can be raised are: - KT-CT-4301: Unable to find device for given account. - KT-CT-4392: An error occurred while trying to update your inverter preferences. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `InverterPreferencesInput` |  |  |

## `setLoyaltyPointsUser(input: SetLoyaltyPointsUserInput!)`

- Return type: `SetLoyaltyPointsUser`
- Description: Set the Loyalty Points user for the account. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9210: Unhandled Loyalty Points exception. - KT-CT-9214: Couldn't assign user loyalty points role. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetLoyaltyPointsUserInput!` |  | Input fields for saving the Loyalty Points user. |

## `setOpportunityOutcome(input: SetOpportunityOutcomeInput!)`

- Return type: `SetOpportunityOutcome`
- Description: Update the opportunity outcome to mark the opportunity as won or lost. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetOpportunityOutcomeInput!` |  | Input fields for setting the outcome of a opportunity. |

## `setPaymentPreference(input: SetPaymentPreferenceInput!)`

- Return type: `SetPaymentPreference`
- Description: Set a preference to collect payments from a specific payment method. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3967: Payment method is not valid. - KT-CT-3968: Preference cannot be set this soon. - KT-CT-3969: Preferences must change on a specific day of the week for weekly schedules. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetPaymentPreferenceInput!` |  |  |

## `setQuoteConfigurationRatesRequestErrors(input: SetQuoteConfigurationRatesRequestErrorsInput!)`

- Return type: `SetQuoteConfigurationRatesRequestErrorsOutput`
- Description: Set errors on a quote configuration rates request. The possible errors that can be raised are: - KT-CT-12425: Cannot update rates request. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetQuoteConfigurationRatesRequestErrorsInput!` |  | Input for setting rates request errors. |

## `setScheduleCollectionMethod(input: SetScheduleCollectionMethodInput!)`

- Return type: `SetScheduleCollectionMethod`
- Description: Set the collection method for an existing payment schedule. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-3923: Unauthorized. - KT-CT-3815: No active payment schedule found for this account. - KT-CT-12101: Payment instruction not found. - KT-CT-39102: Update time is outside the schedule's validity period. - KT-CT-39103: Payment method is not valid. - KT-CT-39104: Payment method does not match the schedule's type. - KT-CT-39105: Passive payment schedules cannot be assigned an active collection method. - KT-CT-39106: Update time is before next available update time. - KT-CT-39107: A future scheduled payment method already exists on this schedule. - KT-CT-39108: Provided payment method is not usable on the target ledger. - KT-CT-39109: Payment method validity is incompatible with the schedule. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetScheduleCollectionMethodInput!` |  | Input fields for setting a schedule's collection method. |

## `setUpDirectDebitInstruction(input: SetUpDirectDebitInstructionInput!)`

- Return type: `SetUpDirectDebitInstruction`
- Description: Set up a new direct debit instruction. The possible errors that can be raised are: - KT-CT-3820: Received both ledger ID and number. - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-3940: Invalid data. - KT-CT-5415: Account user not found. - KT-CT-11103: Business not found. - KT-CT-3971: Instruction owners are not valid. - KT-CT-3979: Invalid ledger. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetUpDirectDebitInstructionInput!` |  | Input fields for creating a new direct debit instruction. |

## `setUpDirectDebitInstructionForBusiness(input: SetUpDirectDebitInstructionForBusinessInput!)`

- Return type: `SetUpDirectDebitInstructionForBusiness`
- Description: Set up a new direct debit instruction for a business. The possible errors that can be raised are: - KT-CT-3940: Invalid data. - KT-CT-3956: Temporary error occurred. - KT-CT-11107: Unauthorized. - KT-CT-3948: Could not set up direct debit instruction. - KT-CT-3971: Instruction owners are not valid. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetUpDirectDebitInstructionForBusinessInput!` |  | Input fields for creating a new direct debit instruction. |

## `setUpDirectDebitInstructionFromStoredDetails(input: SetUpDirectDebitInstructionFromStoredDetailsInput!)`

- Return type: `SetUpDirectDebitInstructionFromStoredDetails`
- Description: Set up a new direct debit instruction from stored details. The possible errors that can be raised are: - KT-CT-3956: Temporary error occurred. - KT-CT-3948: Could not set up direct debit instruction. - KT-CT-3971: Instruction owners are not valid. - KT-CT-5415: Account user not found. - KT-CT-11103: Business not found. - KT-CT-4123: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3979: Invalid ledger. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SetUpDirectDebitInstructionFromStoredDetailsInput!` |  | Input fields for creating a new direct debit instruction from stored details. |

## `setVehicleChargePreferences(input: VehicleChargingPreferencesInput)`

- Return type: `SetVehicleChargingPreferences`
- Deprecated: Yes (The 'setVehicleChargePreferences' field is deprecated. Please use `setDevicePreferences` instead of this endpoint. - Marked as deprecated on 2024-09-18. - Scheduled for removal on or after 2026-01-26. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/469/)
- Description: Set charging preferences for your electric vehicle. The possible errors that can be raised are: - KT-CT-4301: Unable to find device for given account. - KT-CT-4321: Serializer validation error. - KT-CT-4353: An error occurred while trying to update your charging preferences. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `VehicleChargingPreferencesInput` |  |  |

## `startCollectionProcess(input: StartCollectionProcessInput!)`

- Return type: `StartCollectionProcess`
- Description: Start a collection process. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11208: Invalid billing document identifier for collection process. - KT-CT-11209: Collection process configuration does not have published version. - KT-CT-11210: Active collection process for entity already exists. - KT-CT-11211: Too many active collection processes for config. - KT-CT-11212: Invalid collection process config code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StartCollectionProcessInput!` |  | Details to start collection process for. |

## `startCustomerVerification(input: StartCustomerVerificationInput!)`

- Return type: `StartCustomerVerification`
- Description: Start the customer verification using the provided verification method. The possible errors that can be raised are: - KT-CT-1701: Brand does not exist. - KT-CT-4194: Verification type not supported yet. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StartCustomerVerificationInput!` |  |  |

## `startGroupedCollectionProcess(input: StartGroupedCollectionProcessInput!)`

- Return type: `StartGroupedCollectionProcess`
- Description: Start a collection process grouped with a previously existing one. Use this when a new collection process (e.g. disconnection) must be linked to an earlier one (e.g. comms) for end-to-end traceability. Callers who do not need grouping should use startCollectionProcess instead. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11209: Collection process configuration does not have published version. - KT-CT-11210: Active collection process for entity already exists. - KT-CT-11211: Too many active collection processes for config. - KT-CT-11212: Invalid collection process config code. - KT-CT-11308: Previous collection process not found. - KT-CT-11309: Previous collection process does not belong to the same entity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StartGroupedCollectionProcessInput!` |  | Details to start a grouped collection process. |

## `startOnSiteJobsAppointmentBookingSession(appointmentBookingDetails: OnSiteJobsAppointmentBookingDetailsInput!, overrideAppointmentCheckWarnings: Boolean = false, overrideRequestCheckWarnings: Boolean = false, requestBookingDetails: OnSiteJobsRequestBookingDetailsInput!)`

- Return type: `StartOnSiteJobsAppointmentBookingSession`
- Description: Start the appointment booking process. The possible errors that can be raised are: - KT-CT-13002: Supply point not found. - KT-CT-13003: Supply points must belong to the same account. - KT-CT-13004: No account found for the given supply points. - KT-CT-13006: No properties found for the given supply points. - KT-CT-13007: At least one of the request checks failed. - KT-CT-13008: At least one of the request checks has warnings. - KT-CT-13010: No booking adapter found for agent. - KT-CT-13012: Viewer is not allowed to create a request. - KT-CT-13013: Reporter post init error. - KT-CT-13014: Request reason is not supported. - KT-CT-13015: Request sub_reason is not supported. - KT-CT-13020: Could not identify agent from property. - KT-CT-13021: Invalid job type. - KT-CT-13022: Work category not found for job type. - KT-CT-13023: Appointment booking checks failed. - KT-CT-13024: Appointment booking checks returned warnings. - KT-CT-13047: Multiple supply points found. - KT-CT-13048: Cannot provide both supply_point_identifier_to_market_name_mapping and supply_point_internal_ids. - KT-CT-13049: Neither supply_point_identifier_to_market_name_mapping nor supply_point_internal_ids provided. - KT-CT-13063: Failed to derive property for the given supply points. - KT-CT-13064: Provided supply point(s) not supported by the On-Site Jobs market manager. - KT-CT-13073: Job type not available for self-serve booking. - KT-CT-13074: Cannot start appointment booking session for a request that requires approval. - KT-CT-13075: Viewer is not allowed to create an appointment. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentBookingDetails` | `OnSiteJobsAppointmentBookingDetailsInput!` |  | The appointment booking details. |
| `overrideAppointmentCheckWarnings` | `Boolean` | `false` | Whether to override appointment booking check warnings. Defaults to False. |
| `overrideRequestCheckWarnings` | `Boolean` | `false` | Whether to override request creation check warnings. Defaults to False. |
| `requestBookingDetails` | `OnSiteJobsRequestBookingDetailsInput!` |  | The request booking details. |

## `startOnSiteJobsAppointmentBookingSessionForDraftAppointment(draftAppointmentId: UUID!, overrideAppointmentCheckWarnings: Boolean = false)`

- Return type: `StartOnSiteJobsAppointmentBookingSessionForDraftAppointment`
- Description: Start the appointment booking process for an on-site jobs draft appointment. The possible errors that can be raised are: - KT-CT-13010: No booking adapter found for agent. - KT-CT-13020: Could not identify agent from property. - KT-CT-13021: Invalid job type. - KT-CT-13022: Work category not found for job type. - KT-CT-13023: Appointment booking checks failed. - KT-CT-13024: Appointment booking checks returned warnings. - KT-CT-13035: Request is inactive. - KT-CT-13073: Job type not available for self-serve booking. - KT-CT-13083: Draft appointment does not exist. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `draftAppointmentId` | `UUID!` |  | The ID of the draft appointment to book. |
| `overrideAppointmentCheckWarnings` | `Boolean` | `false` | Whether to override appointment booking check warnings. Defaults to False. |

## `startOnSiteJobsAppointmentBookingSessionForRequest(appointmentBookingDetails: OnSiteJobsAppointmentBookingDetailsInput!, overrideAppointmentCheckWarnings: Boolean = false, requestId: UUID!)`

- Return type: `StartOnSiteJobsAppointmentBookingSessionForRequest`
- Description: Start the appointment booking process for an on-site jobs request. The possible errors that can be raised are: - KT-CT-13010: No booking adapter found for agent. - KT-CT-13020: Could not identify agent from property. - KT-CT-13021: Invalid job type. - KT-CT-13022: Work category not found for job type. - KT-CT-13023: Appointment booking checks failed. - KT-CT-13024: Appointment booking checks returned warnings. - KT-CT-13032: Request does not exist. - KT-CT-13055: Appointment does not belong to the specified request. - KT-CT-13073: Job type not available for self-serve booking. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentBookingDetails` | `OnSiteJobsAppointmentBookingDetailsInput!` |  | The appointment booking details. |
| `overrideAppointmentCheckWarnings` | `Boolean` | `false` | Whether to override appointment booking check warnings. Defaults to False. |
| `requestId` | `UUID!` |  | The ID of the request to book an appointment for. |

## `startOnSiteJobsAppointmentReschedulingSession(appointmentComments: String, appointmentIdToReschedule: UUID!, overrideAppointmentCheckWarnings: Boolean = false)`

- Return type: `StartOnSiteJobsAppointmentReschedulingSession`
- Description: Start the rescheduling process for an existing on-site jobs appointment. The possible errors that can be raised are: - KT-CT-13001: Appointment does not exist. - KT-CT-13023: Appointment booking checks failed. - KT-CT-13024: Appointment booking checks returned warnings. - KT-CT-13043: Cannot update appointment as it has terminal status. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentComments` | `String` |  | Optional new comments for the appointment (will override the existing comment). |
| `appointmentIdToReschedule` | `UUID!` |  | The ID of an existing appointment to reschedule. |
| `overrideAppointmentCheckWarnings` | `Boolean` | `false` | Whether to override appointment rescheduling check warnings. Defaults to False. |

## `startOnSiteJobsTimeslotPickingSession(appointmentId: UUID!)`

- Return type: `StartOnSiteJobsTimeslotPickingSession`
- Description: Start a booking session to pick a timeslot for an existing unscheduled on-site jobs appointment. The possible errors that can be raised are: - KT-CT-13001: Appointment does not exist. - KT-CT-13019: Vendor not found. - KT-CT-13080: Appointment is not awaiting a timeslot. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `appointmentId` | `UUID!` |  | The ID of the appointment that requires a timeslot. |

## `startReAuthentication(input: StartReAuthenticationInput!)`

- Return type: `StartReAuthentication`
- Description: Create a wizard for re-authenticating a device with SmartFlex. The possible errors that can be raised are: - KT-CT-4321: Serializer validation error. - KT-CT-4385: Re-authentication is not supported for this device. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StartReAuthenticationInput!` |  |  |

## `startSmartFlexOnboarding(input: StartSmartFlexOnboardingInput!)`

- Return type: `StartSmartFlexOnboarding`
- Description: Create a wizard for onboarding a device with SmartFlex. The possible errors that can be raised are: - KT-CT-4321: Serializer validation error. - KT-CT-4385: Re-authentication is not supported for this device. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StartSmartFlexOnboardingInput!` |  |  |

## `startTestChargeForSmartFlexOnboarding(input: CompleteSmartFlexOnboardingStepInput!)`

- Return type: `StartTestChargeForSmartFlexOnboarding`
- Deprecated: Yes (The 'startTestChargeForSmartFlexOnboarding' field is deprecated. This functionality will no longer be available. - Marked as deprecated on 2026-04-03. - Scheduled for removal on or after 2026-10-03. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/1019)
- Description: Attempt to start a test charge. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4371: Onboarding wizard ID is invalid. - KT-CT-4372: Simultaneous attempts to update onboarding process. - KT-CT-4375: Incorrect or missing parameters for SmartFlex onboarding step. - KT-CT-4376: Unable to complete onboarding step. Please try again later. - KT-CT-4377: Invalid onboarding step ID. - KT-CT-4378: Invalid input or step id. Please make sure you are using the correct step id and providing the expected input params. - KT-CT-4379: Vehicle is not ready for a test charge. - KT-CT-4391: This onboarding wizard has been cancelled. - KT-CT-4394: This action is not valid for the current onboarding wizard. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CompleteSmartFlexOnboardingStepInput!` |  |  |

## `stopAutomatedPayments(input: StopAutomatedPaymentsInput!)`

- Return type: `StopAutomatedPayments`
- Description: Set a preference to stop collecting automated payments. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3968: Preference cannot be set this soon. - KT-CT-3969: Preferences must change on a specific day of the week for weekly schedules. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StopAutomatedPaymentsInput!` |  |  |

## `storeBankDetailsForLead(input: StoreBankDetailsForLeadInput!)`

- Return type: `StoreBankDetailsForLead`
- Description: Store bank details for a lead and return the mandate UUID. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-3940: Invalid data. - KT-CT-1605: Invalid input. - KT-CT-8990: External direct debit service is temporarily unavailable. - KT-CT-8954: Unable to store payment method reference on lead. - KT-CT-8959: Unable to set payment details for lead. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StoreBankDetailsForLeadInput!` |  | Input for adding payment details to a lead. |

## `storeDirectDebitPaymentMethodDetails(input: StoreDirectDebitPaymentMethodDetailsInput!)`

- Return type: `StoreDirectDebitPaymentMethodDetails`
- Description: Store bank details with the vendor. The possible errors that can be raised are: - KT-CT-3820: Received both ledger ID and number. - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-3979: Invalid ledger. - KT-CT-3940: Invalid data. - KT-CT-3956: Temporary error occurred. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StoreDirectDebitPaymentMethodDetailsInput!` |  | Store bank details with the vendor. |

## `storePaymentInstruction(input: StorePaymentInstructionInput!)`

- Return type: `StorePaymentInstruction`
- Description: Store a new payment instruction created through the embedded process. The possible errors that can be raised are: - KT-CT-3820: Received both ledger ID and number. - KT-CT-4177: Unauthorized. - KT-CT-3822: Unauthorized. - KT-CT-3979: Invalid ledger. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `StorePaymentInstructionInput!` |  | Input fields for storing a new payment instruction created through the embedded process. |

## `submitAllowedRepayment(input: RepaymentInput!)`

- Return type: `SubmitAllowedRepayment`
- Description: Submit a repayment. The possible errors that can be raised are: - KT-CT-3944: Account repayment does not exist. - KT-CT-3945: Unable to allow a repayment to be submitted. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RepaymentInput!` |  | Input variable needed for submitting an allowed repayment. |

## `submitCustomerFeedback(input: CustomerFeedbackInputType!)`

- Return type: `SubmitCustomerFeedback`
- Description: Submit customer feedback. The possible errors that can be raised are: - KT-CT-5514: Unable to submit feedback. - KT-CT-5511: The feedback_id should be provided for feedback source. - KT-CT-5512: The feedback doesn't match the account. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `CustomerFeedbackInputType!` |  |  |

## `submitGasSelfReading(input: GasSelfReadingSubmissionInput!)`

- Return type: `SubmitGasSelfReading`
- Description: Submit a self-reading for a supply point. The possible errors that can be raised are: - KT-ES-4508: Self-reading input is invalid. - KT-ES-4509: Self-reading submission failed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `GasSelfReadingSubmissionInput!` |  | Input fields for submitting a gas self-reading. |

## `submitRepaymentRequest(input: RequestRepaymentInputType!)`

- Return type: `SubmitRepaymentRequest`
- Description: Submit a repayment request. The possible errors that can be raised are: - KT-CT-1132: Unauthorized. - KT-CT-3820: Received both ledger ID and number. - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-3823: Unauthorized. - KT-CT-3926: Unauthorized. - KT-CT-3927: Invalid Amount. - KT-CT-3928: Idempotency key used for another repayment request. - KT-CT-3939: No repayment method provided. - KT-CT-39145: Invalid Amount. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `RequestRepaymentInputType!` |  | Input fields for requesting a repayment. |

## `submitSupplyPointReadings(input: SubmitSupplyPointReadingsInput!)`

- Return type: `SubmitSupplyPointReadings`
- Description: The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1605: Invalid input. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-4718: Unauthorized. - KT-CT-4719: No supply point found for identifier provided. - KT-CT-4720: Cannot construct a valid datetime range from inputs. - KT-CT-4721: Unsupported reading type. - KT-CT-4722: Supply point readings API not configured. - KT-CT-4723: Invalid market name provided. - KT-CT-4728: Failed to submit supply point readings. - KT-CT-4732: The market rejected the reading. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SubmitSupplyPointReadingsInput!` |  | Submit supply point readings to Amphio. WARNING: Only minimal validation is performed in this mutation. Database (Amphio) validation happens asynchronously. This mutation will not inform the caller if that later validation fails. |

## `suspendControl(input: AccountNumberInput)`

- Return type: `SuspendDeviceControl`
- Deprecated: Yes (The 'suspendControl' field is deprecated. Please use 'updateDeviceSmartControl' instead. - Marked as deprecated on 2024-09-17. - Scheduled for removal on or after 2025-12-11. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/468/)
- Description: Suspend control of a device while away from home (e.g. on holiday), to prevent charging during that period. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4301: Unable to find device for given account. - KT-CT-4358: Unable to suspend device control. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AccountNumberInput` |  |  |

## `switchAccountToVariablePaymentSchedule(input: SwitchAccountToVariablePaymentScheduleInput!)`

- Return type: `SwitchAccountToVariablePaymentSchedule`
- Description: Switch account to variable payment schedule. Current schedule type will be preserved. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-3921: Account not found. - KT-CT-3922: Ledger not found for the account. - KT-CT-3947: An unexpected error occurred. - KT-CT-3984: Could not delete conflicting future payment schedule. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SwitchAccountToVariablePaymentScheduleInput!` |  | Input fields for switching to a variable payment schedule. |

## `terminateAgreement(input: TerminateAgreementInput!)`

- Return type: `TerminateAgreement`
- Description: Terminate an agreement. The possible errors that can be raised are: - KT-CT-1501: Agreement not found. - KT-CT-1513: Unable to terminate agreement. - KT-CT-1518: The provided reason is too long. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TerminateAgreementInput!` |  | Input for terminating an agreement. |

## `terminateContract(input: TerminateContractInput!)`

- Return type: `TerminateContractOutput`
- Description: Terminate an existing contract. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10007: Unable to terminate contract. - KT-CT-10008: The contract is currently undergoing an active journey. - KT-CT-10022: Contract already terminated. - KT-CT-10023: Contract is already revoked. - KT-CT-10024: Contract already expired. - KT-CT-10025: Contract has not started yet. - KT-CT-10037: Contract notes feature is disabled. - KT-CT-10038: Contract note reason not found. - KT-CT-10041: Contract is already rescinded. - KT-CT-10068: Contract could not be terminated. - KT-CT-10074: Contract is already novated. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TerminateContractInput!` |  |  |

## `terminateCreditTransferPermission(input: TerminateCreditTransferPermissionInput!)`

- Return type: `TerminateCreditTransferPermission`
- Description: Terminate a credit transfer permission. The possible errors that can be raised are: - KT-CT-3822: Unauthorized. - KT-CT-3825: Credit transfer permission not found. - KT-CT-3827: The ledger is not valid. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TerminateCreditTransferPermissionInput!` |  | Input fields for terminating a credit transfer permission. |

## `terminateSolarWalletRelationship(input: TerminateSolarWalletRelationshipType!)`

- Return type: `TerminateSolarWalletRelationship`
- Deprecated: Yes (The 'terminateSolarWalletRelationship' field is deprecated. Use 'terminateCreditTransferPermission' mutation instead. - Marked as deprecated on 2025-02-10. - Scheduled for removal on or after 2025-08-10.)
- Description: Terminate the solar wallet credit sharing relationship between a solar wallet ledger source and an electricity ledger target. The possible errors that can be raised are: - KT-ES-4116: Account not found. - KT-ES-7807: The request to terminate a solar wallet sharing credit between ledgers was incomplete or malformed. - KT-ES-7808: Couldn't stop sharing credit between ledgers because credit sharing ledger doesn't exist. - KT-ES-7809: There is no ledger of this type on this account.. - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TerminateSolarWalletRelationshipType!` |  | Input fields for terminaring solar wallet sharing credit between ledgers. |

## `transferLeadOpportunities(input: TransferLeadOpportunitiesInput!)`

- Return type: `TransferLeadOpportunities`
- Description: Transfer opportunities across leads. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TransferLeadOpportunitiesInput!` |  | Input for transfer opportunities across leads. |

## `transferLedgerBalance(input: TransferLedgerBalanceInputType!)`

- Return type: `TransferLedgerBalance`
- Description: Transfer value from a source ledger to a destination ledger. This decreases the balance of the source ledger by the given amount and increases the balance of the destination ledger by the same amount. If the amount is negative, the effect is reversed (the source ledger's balance increases and the destination ledger's balance decreases). This field requires the `Authorization` header to be set. The possible errors that can be raised are: - KT-CT-3822: Unauthorized. - KT-CT-3823: Unauthorized. - KT-CT-9701: Balance transfer to same account is not allowed. - KT-CT-9702: Balance transfer is not support for debit account with Zero balance. - KT-CT-9703: Balance transfer is not supported for debit account. - KT-CT-9704: Balance transfer amount should be non-zero. - KT-CT-3820: Received both ledger ID and number. - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TransferLedgerBalanceInputType!` |  | Input fields for processing an account balance transfer. |

## `transferLoyaltyPointsBetweenUsers(input: TransferLoyaltyPointsBetweenUsersInput!)`

- Return type: `TransferLoyaltyPointsBetweenUsers`
- Description: Transfer Loyalty Point from one account user to another. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9205: Insufficient Loyalty Points. - KT-CT-9204: Negative or zero points set. - KT-CT-9208: Invalid posted at datetime. - KT-CT-9209: Negative Loyalty Points balance. - KT-CT-9210: Unhandled Loyalty Points exception. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TransferLoyaltyPointsBetweenUsersInput!` |  | Input fields for transferring Loyalty Points. |

## `triggerBoostCharge(input: AccountNumberInput)`

- Return type: `PerformBoostCharge`
- Deprecated: Yes (The 'triggerBoostCharge' field is deprecated. Please use 'updateBoostCharge' instead. - Marked as deprecated on 2025-05-12. - Scheduled for removal on or after 2026-01-26. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/public/607/)
- Description: Initiate a boost charge for an electric vehicle (EV). This will start charging the EV and will not stop until the battery reaches 100% charged. If it is not possible to initiate a boost charge, a KT-CT-4357 error will be returned. It may have a `boostChargeRefusalReasons` extension which lists the reasons why the boost charge was refused. Possible reasons include: - `BC_DEVICE_NOT_YET_LIVE` (device is not yet live) - `BC_DEVICE_RETIRED` (device is retired) - `BC_DEVICE_SUSPENDED` (device is suspended) - `BC_DEVICE_DISCONNECTED` (device is disconnected) - `BC_DEVICE_NOT_AT_HOME` (device is not at home) - `BC_BOOST_CHARGE_IN_PROGRESS` (boost charge already in progress) - `BC_DEVICE_FULLY_CHARGED` (device is already fully charged) The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4356: A boost charge cannot currently be performed. - KT-CT-4357: Unable to trigger boost charge. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AccountNumberInput` |  |  |

## `triggerCollectionProcessMessage(input: TriggerCollectionProcessMessageInput!)`

- Return type: `TriggerCollectionProcessMessage`
- Description: Trigger a collection process message with safety checks. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TriggerCollectionProcessMessageInput!` |  | Input for sending a collection process communication. |

## `triggerPostUploadOperations(s3Key: String!)`

- Return type: `TriggerPostUploadOperations`
- Description: The possible errors that can be raised are: - KT-CT-8710: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `s3Key` | `String!` |  |  |

## `triggerStandalonePaymentRequest(input: TriggerStandalonePaymentRequestInput!)`

- Return type: `TriggerStandalonePaymentRequest`
- Description: Trigger standalone payment request. The possible errors that can be raised are: - KT-CT-3998: Unauthorized. - KT-CT-3999: Multiple recipient input. - KT-CT-39100: Unable to find manual standalone method configuration to use. - KT-CT-5463: Unauthorized. - KT-CT-39101: Insufficient contact details provided for adhocRecipient. - KT-CT-39110: Cannot override bill due date. - KT-CT-39131: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `TriggerStandalonePaymentRequestInput!` |  | Input fields for triggering standalone payment request. |

## `triggerTestCharge(input: AccountNumberInput)`

- Return type: `PerformTestCharge`
- Deprecated: Yes (The 'triggerTestCharge' field is deprecated. Test charge is no longer supported during the device onboarding process. - Marked as deprecated on 2026-11-23. - Scheduled for removal on or after 2027-01-23. You can read more about this deprecation on: https://announcements.kraken.tech/announcements/01a20f4b-1e58-7821-9ad4-22df3d8f1186/)
- Description: Initiate a test charge of an electric vehicle (EV). This is to ensure that the EV or EVSE (charge point) can be controlled remotely and successfully charged for a short period. If it is not possible to initiate a test charge, a KT-CT-4355 error will be returned. It may have a `testChargeRefusalReasons` extension which lists the reasons why the test charge was refused. Possible reasons include: - `TC_DEVICE_LIVE` (device is already live) - `TC_DEVICE_ONBOARDING_IN_PROGRESS` (test dispatch already in progress) - `TC_DEVICE_RETIRED` (device is retired) - `TC_DEVICE_SUSPENDED` (device is suspended) - `TC_DEVICE_DISCONNECTED` (device is disconnected) - `TC_DEVICE_ALREADY_CHARGING` (device is already charging) - `TC_DEVICE_AWAY_FROM_HOME` (device is away from home) - `TC_DEVICE_NO_LOCATION_CONFIGURED` (device has no location configured) - `TC_DEVICE_LOCATION_UNABLE_TO_IDENTIFY` (unable to identify device location) - `TC_DEVICE_LOCATION_MISSING` (device location is missing) The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4301: Unable to find device for given account. - KT-CT-4362: Device not ready for test charge. - KT-CT-4355: Unable to trigger charge. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AccountNumberInput` |  |  |

## `unarchiveKnowledgeDatabaseArticle(input: UnarchiveKnowledgeDatabaseArticleInput!)`

- Return type: `UnarchiveKnowledgeDatabaseArticle`
- Description: Restore an archived article in the Knowledge Database so it can be used by Kraken AI features again. The possible errors that can be raised are: - KT-CT-15201: Article not found. - KT-CT-15213: Unable to unarchive the article. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UnarchiveKnowledgeDatabaseArticleInput!` |  | Input fields for unarchiving a Knowledge Database article. |

## `unenrollAccountFromLoyaltyProgram(input: UnenrollAccountFromLoyaltyProgramInput!)`

- Return type: `UnenrollAccountFromLoyaltyProgram`
- Description: Unenroll an account from the loyalty program. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-9220: Ineligible loyalty points unenrollment. - KT-CT-9226: A scheme code is required. - KT-CT-9227: Invalid scheme code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UnenrollAccountFromLoyaltyProgramInput!` |  | The account number to unenroll from the loyalty program. |

## `unlinkInternalCompanyFromLegalEntity(input: UnlinkInternalCompanyFromLegalEntityInput!)`

- Return type: `UnlinkInternalCompanyFromLegalEntity`
- Description: Unlink an internal company from a legal entity. The possible errors that can be raised are: - KT-CT-15601: Unauthorized. - KT-CT-15612: Internal company not linked to legal entity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UnlinkInternalCompanyFromLegalEntityInput!` |  | The input required to unlink an internal company from a legal entity. |

## `unlinkPartnerFromLegalEntity(input: UnlinkPartnerFromLegalEntityInput!)`

- Return type: `UnlinkPartnerFromLegalEntity`
- Description: Unlink a partner from a legal entity. The possible errors that can be raised are: - KT-CT-15601: Unauthorized. - KT-CT-15615: Partner not linked to legal entity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UnlinkPartnerFromLegalEntityInput!` |  | The input required to unlink a partner from a legal entity. |

## `unlinkUserFromLine`

- Return type: `UnlinkUserFromLineResponse`
- Description: Unlink an AccountUser from a LINE account. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

## `updateAccountBillingAddress(input: AccountBillingAddressInput!)`

- Return type: `UpdateAccountBillingAddress`
- Description: Update the account billing address. The possible errors that can be raised are: - KT-CT-4145: Invalid address. - KT-CT-7123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AccountBillingAddressInput!` |  | Input variables needed for updating an account billing address. |

## `updateAccountBillingEmail(input: UpdateAccountBillingEmailInput!)`

- Return type: `UpdateAccountBillingEmail`
- Description: Update the billing email for the given account. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-4122: Invalid email. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAccountBillingEmailInput!` |  | Input fields for updating billing email for an account. |

## `updateAccountBillingName(input: UpdateAccountBillingNameInput!)`

- Return type: `UpdateAccountBillingName`
- Description: Update the billing name and billing sub name for the input account number. Fields that are omitted, null, or empty are left unchanged; this mutation cannot clear a name. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAccountBillingNameInput!` |  | Input fields for updating the billing name for an account. |

## `updateAccountConsents(accountNumber: String!, consents: [ConsentInput]!)`

- Return type: `UpdateAccountConsents`
- Description: Update the consents for an account using the consent management system. The possible errors that can be raised are: - KT-CT-9014: Duplicate consent. - KT-CT-9016: Consent management not enabled. - KT-CT-9017: Consent type not found. - KT-CT-9018: Account not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `accountNumber` | `String!` |  | The account number to update consents for. |
| `consents` | `[ConsentInput]!` |  | Consents to update for account. |

## `updateAccountReference(input: AccountReferenceInput!)`

- Return type: `UpdateAccountReference`
- Description: Update a reference for a particular account and namespace. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-8310: Invalid data. - KT-CT-8311: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `AccountReferenceInput!` |  | Input fields for updating an account reference. |

## `updateAccountReferralStatus(input: UpdateAccountReferralStatusInput!)`

- Return type: `UpdateAccountReferralStatus`
- Description: Update the status of an AccountReferral. Status transitions can only move forward: - Pending → Paid (allowed) - Pending → Cancelled (allowed) - Paid → any (not allowed) - Cancelled → any (not allowed) The possible errors that can be raised are: - KT-CT-6712: Invalid reference. - KT-CT-6732: Invalid referral status transition. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAccountReferralStatusInput!` |  | Input fields for updating the status of an account referral. |

## `updateAccountUser(input: UpdateAccountUserInput)`

- Return type: `UpdateAccountUser`
- Description: Update an AccountUser and their ESP AccountUserDetails. The possible errors that can be raised are: - KT-ES-5410: Invalid data. - KT-CT-5414: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAccountUserInput` |  | Input fields for updating user. |

## `updateAccountUserConsents(consents: [ConsentTypeInput], userNumber: String)`

- Return type: `UpdateAccountUserConsents`
- Description: Update the consents of an account user (the authenticated user) The possible errors that can be raised are: - KT-CT-9014: Duplicate consent. - KT-CT-9016: Consent management not enabled. - KT-CT-9017: Consent type not found. - KT-CT-1111: Unauthorized. - KT-CT-5421: Account user not found. - KT-CT-5422: Invalid data. - KT-CT-1605: Invalid input. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `consents` | `[ConsentTypeInput]` |  | Consents to update for account user. |
| `userNumber` | `String` |  | User number of the account user to update consents for. Only needed if the viewer is an organization. |

## `updateActivePurchase(input: UpdatePurchaseInput!)`

- Return type: `UpdateActivePurchase`
- Description: Update an active purchase. The possible errors that can be raised are: - KT-CT-8225: Received an invalid purchaseId. - KT-CT-8226: The provided purchase is not active. - KT-CT-8206: Invalid data. - KT-CT-8227: Available grants could not be applied. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdatePurchaseInput!` |  | Input fields for updating an active purchase. |

## `updateAffiliateLink(input: UpdateAffiliateLinkInputType!)`

- Return type: `UpdateAffiliateLink`
- Description: Update an affiliate link of an existing sales agent. The possible errors that can be raised are: - KT-CT-7711: Invalid data. - KT-CT-7713: Invalid data. - KT-CT-7714: Invalid data. - KT-CT-7715: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAffiliateLinkInputType!` |  | Input fields for Updating an existing affiliate link. |

## `updateAffiliateOrganisation(input: UpdateAffiliateOrganisationInputType!)`

- Return type: `UpdateAffiliateOrganisation`
- Description: Update an existing affiliate organisation. The possible errors that can be raised are: - KT-CT-7717: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAffiliateOrganisationInputType!` |  | Input fields for Updating an existing affiliate organisation. |

## `updateAgentAuxiliaryStatus(input: UpdateAgentAuxiliaryStatusInput!)`

- Return type: `UpdateAgentAuxiliaryStatus`
- Description: The possible errors that can be raised are: - KT-CT-7813: Support user not found with that username. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAgentAuxiliaryStatusInput!` |  | The input data for this mutation. |

## `updateAgreementPeriod(input: UpdateAgreementPeriodInput!)`

- Return type: `UpdateAgreementPeriod`
- Description: Update the period of an agreement. The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-1501: Agreement not found. - KT-CT-1503: Agreement valid_to date must be later than valid_from date. - KT-CT-1504: Account does not match with the agreement. - KT-CT-1505: Unable to edit agreement. - KT-CT-1506: Agreement period is not within the supply and property period. - KT-CT-1518: The provided reason is too long. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAgreementPeriodInput!` |  | Input for updating the agreement period. |

## `updateAgreementRescission(input: UpdateAgreementRescissionInput!)`

- Return type: `UpdateAgreementRescission`
- Description: Update an agreement rescission. This mutation allows updating the status and tracking information for an agreement rescission process. Updates are not allowed once the rescission has finished, whether it was completed or rejected. The possible errors that can be raised are: - KT-CT-14101: Agreement rescission not found. - KT-CT-14102: Cannot update finished agreement rescission. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAgreementRescissionInput!` |  | Input fields for updating an agreement rescission. |

## `updateAgreementRollover(input: UpdateAgreementRolloverInput!)`

- Return type: `UpdateAgreementRollover`
- Description: Update an agreement rollover. The possible errors that can be raised are: - KT-CT-4910: No product exists with the given input. - KT-CT-13705: Agreement rollover not found. - KT-CT-13706: Agreement rollover has an invalid status for this operation. - KT-CT-13707: Agreement rollover has an invalid type for this operation. - KT-CT-13708: Agreement rollover validation error. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAgreementRolloverInput!` |  | Input for updating an agreement rollover. |

## `updateApiException(input: UpdateAPIExceptionInput!)`

- Return type: `UpdateAPIException`
- Description: Mutation to update an existing APIException instance. The possible errors that can be raised are: - KT-CT-7804: No fields present in the input for updating the APIException. - KT-CT-7803: Received an invalid apiExceptionId. - KT-CT-7809: Update results in no changes to API Exception. - KT-CT-7805: Too many tags associated with this API Exception. - KT-CT-7806: Cannot create duplicate tags for the same API exception. - KT-CT-7801: Received an invalid operationsTeamId. - KT-CT-7811: Received an invalid assignedUserId. - KT-CT-7812: Support user is inactive. - KT-CT-7814: Received an invalid accountNumber. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAPIExceptionInput!` |  | Input fields for updating an API exception. |

## `updateApiExceptionNote(input: UpdateAPIExceptionNoteInput!)`

- Return type: `UpdateAPIExceptionNote`
- Description: Mutation to update an existing APIExceptionNote instance. The possible errors that can be raised are: - KT-CT-7807: Received an invalid apiExceptionNoteId. - KT-CT-7808: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAPIExceptionNoteInput!` |  | Input fields for creating an API exception note. |

## `updateAutoTopUpAmount(input: UpdateAutoTopUpAmountInput!)`

- Return type: `UpdateAutoTopUpAmount`
- Description: Change the auto top up amount for the payment schedule. The possible errors that can be raised are: - KT-CT-3815: No active payment schedule found for this account. - KT-CT-3941: Invalid data. - KT-CT-3942: An unexpected error occurred. - KT-CT-3947: An unexpected error occurred. - KT-CT-3953: The payment schedule is not a balance triggered schedule. - KT-CT-3820: Received both ledger ID and number. - KT-CT-3821: Received neither ledger ID nor ledger number. - KT-CT-3822: Unauthorized. - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAutoTopUpAmountInput!` |  | Input fields for updating the auto-top-up amount for a schedule. |

## `updateBillingAddress(input: UpdateAccountBillingAddressInput)`

- Return type: `UpdateBillingAddress`
- Description: Update the user billing address. The possible errors that can be raised are: - KT-ES-4118: Invalid data. - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAccountBillingAddressInput` |  |  |

## `updateBillingDetails(input: UpdateAccountBillingDetailsInput)`

- Return type: `UpdateBillingDetails`
- Description: Update the user billing details. The possible errors that can be raised are: - KT-ES-4119: Invalid data. - KT-ES-1130: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAccountBillingDetailsInput` |  |  |

## `updateBoostCharge(input: UpdateBoostChargeInput)`

- Return type: `SmartFlexDeviceInterface`
- Description: Update the boost charge for a specific device. If it is not possible to initiate a boost charge, a KT-CT-4357 error will be returned. It may have a `boostChargeRefusalReasons` extension which lists the reasons why the boost charge was refused. Possible reasons include: - `BC_DEVICE_NOT_YET_LIVE` (device is not yet live) - `BC_DEVICE_RETIRED` (device is retired) - `BC_DEVICE_SUSPENDED` (device is suspended) - `BC_DEVICE_DISCONNECTED` (device is disconnected) - `BC_DEVICE_NOT_AT_HOME` (device is not at home) - `BC_BOOST_CHARGE_IN_PROGRESS` (boost charge already in progress) - `BC_DEVICE_FULLY_CHARGED` (device is already fully charged) The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-1609: The provided datetime ISO string is not timezone aware, please provide timezone information. - KT-CT-4354: Unable to cancel boost charge. - KT-CT-4357: Unable to trigger boost charge. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateBoostChargeInput` |  | The boost charge action to perform on the device. |

## `updateBusiness(input: UpdateBusinessInput!)`

- Return type: `UpdateBusiness`
- Description: Update a business. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11107: Unauthorized. - KT-CT-11108: Invalid data. - KT-CT-11113: Invalid data. - KT-CT-11114: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateBusinessInput!` |  | Input for updating a business. |

## `updateCampaignAccountExpiryDate(input: UpdateCampaignAccountExpiryDateInput!)`

- Return type: `UpdateCampaignAccountExpiryDate`
- Description: The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4123: Unauthorized. - KT-CT-7428: Failed to update campaign account. - KT-CT-7429: No active campaign account found for the given account and campaign. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateCampaignAccountExpiryDateInput!` |  | Input variables needed for updating a campaign account expiry date. |

## `updateCollectionProcessRecordLatestStep(input: UpdateCollectionProcessRecordLatestStepInputType!)`

- Return type: `UpdateCollectionProcessRecordLatestStep`
- Description: Update the latest step of a Collection Process Record. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateCollectionProcessRecordLatestStepInputType!` |  | Input variables needed for updating the latest step. |

## `updateCollectionProcessRecordToActive(input: UpdateCollectionProcessRecordToActiveInputType!)`

- Return type: `UpdateCollectionProcessRecordToActive`
- Description: Update the Collection Process Record from raised status to active. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-11202: No External reference provided. - KT-CT-11207: Unsupported external source for collection process. - KT-CT-11218: External reference cannot be updated once it has been set. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateCollectionProcessRecordToActiveInputType!` |  | Input variables needed for making a collection process record active. |

## `updateCollectionProcessRecordToComplete(input: UpdateCollectionProcessRecordToCompleteInputType!)`

- Return type: `UpdateCollectionProcessRecordToComplete`
- Description: Update the Collection Process Record from raised status to complete. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-11201: No Collection Process Records associated with id. - KT-CT-11203: No Completion reason provided. - KT-CT-11204: No Completion details provided. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateCollectionProcessRecordToCompleteInputType!` |  | Input variables needed for making a collection process record complete. |

## `updateCommsDeliveryPreference(input: UpdateCommsDeliveryPreferenceInput!)`

- Return type: `UpdateCommsDeliveryPreference`
- Description: Update the comms delivery preference for the given account. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-4136: Cannot set comms preference to email when account has no email. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateCommsDeliveryPreferenceInput!` |  | Input fields for updating comms delivery preferences for an account. |

## `updateCommsPreferences(input: UpdateAccountUserCommsPreferencesMutationInput!)`

- Return type: `UpdateAccountUserCommsPreferencesMutationPayload`
- Description: Update the comms preferences of the account user (the authenticated user). The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateAccountUserCommsPreferencesMutationInput!` |  |  |

## `updateDcaProceeding(input: UpdateDCAProceedingInputType!)`

- Return type: `UpdateDCAProceeding`
- Description: Update the status of a DCA proceeding. The possible errors that can be raised are: - KT-CT-11610: unable to edit the debt collection proceeding. - KT-CT-11604: Active debt collection proceeding does not exist for account. - KT-CT-11605: Multiple active Proceeding's found for same agency and campaign on account. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateDCAProceedingInputType!` |  |  |

## `updateDeviceGridExport(input: UpdateDeviceGridExportInput)`

- Return type: `SmartFlexDeviceInterface`
- Description: Update the grid export preference for a device. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4386: An error occurred while trying to update your device's grid export status. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateDeviceGridExportInput` |  |  |

## `updateDeviceSmartControl(input: SmartControlInput!)`

- Return type: `SmartFlexDeviceInterface`
- Description: Suspends or resumes the smart control of a specific device. For some devices, this will also adjust smart control of related devices. e.g. suspending one zone in a multi-zone heat pump system will suspend all zones in that system. The possible errors that can be raised are: - KT-CT-4313: Could not find KrakenFlex device. - KT-CT-4314: Unable to get provider details. - KT-CT-4387: Could not find the KrakenFlex controller device. - KT-CT-4358: Unable to suspend device control. - KT-CT-4359: Unable to resume device control. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `SmartControlInput!` |  | The input to action the desired device control, i.e. suspend or unsuspend a device. |

## `updateDocumentAccessibilityPreference(input: UpdateDocumentAccessibilityPreferenceInput!)`

- Return type: `UpdateDocumentAccessibilityPreference`
- Description: Update the document accessibility preference for the given account. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateDocumentAccessibilityPreferenceInput!` |  | Input fields for updating document accessibility preference for an account. |

## `updateEnrollment(input: UpdateEnrollmentInput!)`

- Return type: `UpdateEnrollment`
- Description: Update the supply points of an existing join supplier process. Only the requested supply start date can be updated at present. The possible errors that can be raised are: - KT-CT-10332: Join supplier process not found. - KT-CT-10370: Failed to update join supplier process - the service is not enabled. - KT-CT-10371: Failed to update join supplier process. - KT-CT-1602: Serializer validation error. - KT-CT-4410: Invalid postcode. - KT-CT-4412: The supplied address is not valid. - KT-CT-6622: Unauthorized. - KT-CT-1607: Value cannot be empty. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateEnrollmentInput!` |  | The input argument to update the supply points information that are enrolling. |

## `updateExternalReferral(input: UpdateExternalReferralInput!)`

- Return type: `UpdateExternalReferral`
- Description: Update the statuses, client-specific params and note of an external referral. `status` is the status of the party held in Kraken, and `externalStatus` is the status of the party held in the external system. Give at least one of `status`, `externalStatus`, `params` or `note`. Status transitions can only move forward: - Pending → Paid (allowed) - Pending → Cancelled (allowed) - Paid → any (not allowed) - Cancelled → any (not allowed) An external status that hasn't been recorded can be set to any status. Each given param replaces its current value, and params that are left out or null keep their current values. The possible errors that can be raised are: - KT-CT-6712: Invalid reference. - KT-CT-6732: Invalid referral status transition. - KT-CT-6737: External referrals are not configured. - KT-CT-6738: No referral updates given. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateExternalReferralInput!` |  | Input fields for updating the statuses, params and note of an external referral. |

## `updateIsChargingDurationCapped(input: UpdateIsChargingDurationCappedInput)`

- Return type: `SmartFlexDeviceInterface`
- Description: Update the charging duration cap preference for a device. The possible errors that can be raised are: - KT-CT-1111: Unauthorized. - KT-CT-4389: An error occurred while trying to update your device's isChargingDurationCapped setting. - KT-CT-4390: An error occurred while trying to update your device's preference. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateIsChargingDurationCappedInput` |  | Input fields for updating the charging duration cap preference. |

## `updateKnowledgeDatabaseArticleFromText(input: UpdateKnowledgeDatabaseArticleFromTextInput!)`

- Return type: `UpdateKnowledgeDatabaseArticleFromText`
- Description: Update an existing text-based article in the Knowledge Database. Only the provided fields will be updated. Note that some article fields are immutable. The possible errors that can be raised are: - KT-CT-15201: Article not found. - KT-CT-15205: The given article details are invalid. - KT-CT-15210: One or more of the given domain codes are invalid. - KT-CT-15211: One or more of the given brand codes are invalid. - KT-CT-15208: Unable to update the article. - KT-CT-15209: At least one of audience, text, tags or brandCodes must be provided. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateKnowledgeDatabaseArticleFromTextInput!` |  | Input fields for updating a text-based Knowledge Database article. |

## `updateLeadContacts(input: UpdateLeadContactsInput!)`

- Return type: `UpdateLeadContacts`
- Description: Partially update a lead's contacts. Each contact in the input is processed independently: a contact number identifies an existing contact to update, while an omitted, null, or empty contact number creates a contact. For an existing contact, omitted fields retain their existing values. Explicit null or empty values clear scalar fields, including givenName, familyName, email, phoneNumber, landlineNumber, preferredLanguage, and nationalId; clearing email, phoneNumber, and landlineNumber together is an error. For extraDetails, a value merges the supplied keys into the existing details; omitted or null leaves existing details unchanged. For contactAddress, omission leaves the address unchanged, null clears it, and an address value replaces it. For roles, omission or null leaves roles unchanged, a non-empty list replaces them, and an empty list is invalid. For consents, omission, null, or an empty list leaves existing consents unchanged; a non-empty list adds or updates the supplied consent types but does not revoke other types. Contacts omitted from the list remain unchanged, and an empty list makes no contact changes. The possible errors that can be raised are: - KT-CT-4415: Only one of streetAddress and structuredStreetAddress may be supplied. - KT-CT-8930: Unable to parse address. - KT-CT-4121: Invalid phone number. - KT-CT-4126: Invalid landline number. - KT-CT-4127: Invalid mobile number. - KT-CT-8902: Unable to create lead. - KT-CT-8908: Account representative not found. - KT-CT-8980: Lead contact not found. - KT-CT-8907: Lead not found. - KT-CT-8932: Lead contact details missing account holder. - KT-CT-8934: Lead contact details missing account representative. - KT-CT-8935: National ID bad input. - KT-CT-8940: Lead contact role already exists. - KT-CT-8941: Invalid language preference code. - KT-CT-8958: A lead contact must have at least one role. - KT-CT-8966: There is already one contact with the role account holder for this lead. - KT-CT-8976: There is already one contact with the role account representative for this lead. - KT-CT-8987: Lead contact does not belong to lead. - KT-CT-8994: Lead contact role is not available. - KT-CT-9017: Consent type not found. - KT-CT-89108: The contact's name doesn't match their national ID. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateLeadContactsInput!` |  | The lead and per-contact partial updates to apply. This mutation does not delete contacts omitted from the list. |

## `updateLeadDetails(input: UpdateLeadDetailsInput!)`

- Return type: `UpdateLeadDetails`
- Description: Update the details of a lead. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-8912: Funnel not found. - KT-CT-8913: Organisation is not valid to be assigned. - KT-CT-8931: Extra detail value is invalid. - KT-CT-8935: National ID bad input. - KT-CT-8956: Conflicting address inputs. - KT-CT-8988: Business not found. - KT-CT-8989: Duplicate business number. - KT-CT-89106: The lead type cannot be updated. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateLeadDetailsInput!` |  | Fields for updating a lead's details. |

## `updateLeadStage(input: UpdateLeadStageInput!)`

- Return type: `UpdateLeadStage`
- Description: Update the stage of a lead. The possible errors that can be raised are: - KT-CT-8907: Lead not found. - KT-CT-8914: Stage not found. - KT-CT-8915: Stages are not in the same funnel. - KT-CT-8916: Current stage mismatch. - KT-CT-8917: Stage transition not allowed. - KT-CT-8918: Stage precondition not met. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateLeadStageInput!` |  | Fields for updating a lead's stage. |

## `updateLeaveSupplier(input: UpdateLeaveSupplierInput!)`

- Return type: `LeaveSupplierUpdated`
- Description: Update an existing leave supplier process. The possible errors that can be raised are: - KT-CT-10304: Mutation not enabled in this environment. - KT-CT-10302: Invalid data. - KT-CT-10309: Failed to update leave supplier process - the service is not enabled. - KT-CT-10310: Failed to update leave supplier process. The process status is not in updatable status. - KT-CT-1607: Value cannot be empty. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateLeaveSupplierInput!` |  |  |

## `updateLeaveSupplierProcess(input: UpdateLeaveSupplierProcessInput!)`

- Return type: `UpdateLeaveSupplierProcess`
- Description: Update the supply points of an existing leave supplier process. The possible errors that can be raised are: - KT-CT-10302: Invalid data. - KT-CT-10309: Failed to update leave supplier process - the service is not enabled. - KT-CT-10310: Failed to update leave supplier process. The process status is not in updatable status. - KT-CT-1605: Invalid input. - KT-CT-1607: Value cannot be empty. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateLeaveSupplierProcessInput!` |  | The input argument to update the supply points information that are leaving. |

## `updateLegalEntity(input: UpdateLegalEntityInput!)`

- Return type: `UpdateLegalEntity`
- Description: Update a legal entity. The possible errors that can be raised are: - KT-CT-15601: Unauthorized. - KT-CT-15602: Duplicated legal entity. - KT-CT-15603: Invalid address. - KT-CT-15604: Invalid legal entity data. - KT-CT-15605: Failed to save legal entity. - KT-CT-15606: Conflicting industry classification codes update. - KT-CT-15616: Insufficient legal entity data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateLegalEntityInput!` |  | The input required to update a legal entity. |

## `updateMessageTags(input: UpdateMessageTagsInput)`

- Return type: `UpdateMessageTags`
- Description: The possible errors that can be raised are: - KT-CT-7611: The message was not found. - KT-CT-7614: The Ink tag was not found. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateMessageTagsInput` |  | Input for updating the tags of a message. |

## `updateMetadata(input: MetadataInput!)`

- Return type: `UpdateMetadata`
- Description: Update existing metadata on an object. The possible errors that can be raised are: - KT-CT-4177: Unauthorized. - KT-CT-4124: Unauthorized. - KT-CT-6622: Unauthorized. - KT-CT-6637: Unauthorized. - KT-CT-8411: Invalid data. - KT-CT-4123: Unauthorized. - KT-CT-8413: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `MetadataInput!` |  | Input fields for updating metadata. |

## `updateNotesOnOpportunity(input: UpdateNotesOnOpportunityInput!)`

- Return type: `UpdateNotesOnOpportunity`
- Description: Update the notes of an opportunity. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateNotesOnOpportunityInput!` |  | Input to update the note on an opportunity. |

## `updateOfferGroupOnOpportunity(input: UpdateOfferGroupOnOpportunityInput!)`

- Return type: `UpdateOfferGroupOnOpportunity`
- Description: Update the offer group of an opportunity. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-1605: Invalid input. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOfferGroupOnOpportunityInput!` |  | Input to update the offer group on an opportunity. |

## `updateOnSiteJobsAppointment(input: OnSiteJobsUpdateAppointmentInput!)`

- Return type: `UpdateOnSiteJobsAppointment`
- Description: Update an Appointment. The possible errors that can be raised are: - KT-CT-13001: Appointment does not exist. - KT-CT-13035: Request is inactive. - KT-CT-13043: Cannot update appointment as it has terminal status. - KT-CT-13044: Failed to update appointment slot. - KT-CT-13018: Unable to record cancellation_category/cancellation_sub_category. - KT-CT-13039: Cancellation fields require CANCELLED status. - KT-CT-13045: Failed to update appointment assets. - KT-CT-13050: Cannot provide both supply_point_identifier_to_market_name_mapping and supply_point_internal_id when creating assets. - KT-CT-13051: Supply point not found when creating assets. - KT-CT-13052: Multiple supply points found when creating assets. - KT-CT-13058: Mutually exclusive parameters passed in. - KT-CT-13062: Datetime field must be timezone-aware. - KT-CT-13076: Appointment Job Notes must be represented as a string. - KT-CT-130107: Cannot provide both job notes and typed job notes. - KT-CT-130108: Typed job notes are invalid. - KT-CT-130117: Send typedJobNotes instead of jobNotes. - KT-CT-13081: Account users cannot set external references on appointments. - KT-CT-13082: Appointment external reference is already in use for this agent. - KT-CT-13088: Resolution reason code not found. - KT-CT-13089: Resolution reason code is not valid for the appointment status. - KT-CT-13090: Resolution reason code is not valid for the appointment's agent. - KT-CT-13091: Resolution reason code is no longer available. - KT-CT-13092: Resolution reason configuration is invalid. - KT-CT-13093: Resolution reason actions are invalid. - KT-CT-130105: Request status alignment is not allowed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OnSiteJobsUpdateAppointmentInput!` |  | The appointment and its details to update. |

## `updateOnSiteJobsRequest(input: OnSiteJobsUpdateRequestInput!)`

- Return type: `UpdateOnSiteJobsRequest`
- Description: Update an On Site Jobs Request. The possible errors that can be raised are: - KT-CT-13032: Request does not exist. - KT-CT-13035: Request is inactive. - KT-CT-13038: Invalid request status. - KT-CT-13045: Failed to update appointment assets. - KT-CT-13050: Cannot provide both supply_point_identifier_to_market_name_mapping and supply_point_internal_id when creating assets. - KT-CT-13051: Supply point not found when creating assets. - KT-CT-13052: Multiple supply points found when creating assets. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OnSiteJobsUpdateRequestInput!` |  | The input objects required to update a Request. |

## `updateOnSiteJobsVendorComplaint(input: UpdateOnSiteJobsVendorComplaintInputType!)`

- Return type: `UpdateOnSiteJobsVendorComplaint`
- Description: Update the status of a vendor complaint. The possible errors that can be raised are: - KT-CT-13085: Vendor complaint does not exist. - KT-CT-13087: Vendor complaint has terminal status. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOnSiteJobsVendorComplaintInputType!` |  | The update vendor complaint input. |

## `updateOpportunityAddress(input: UpdateOpportunityAddressInput!)`

- Return type: `UpdateOpportunityAddress`
- Description: Update the address of an opportunity. The possible errors that can be raised are: - KT-CT-4415: Only one of streetAddress and structuredStreetAddress may be supplied. - KT-CT-8906: Opportunity not found. - KT-CT-8930: Unable to parse address. - KT-CT-8936: Only one address is required to create an opportunity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOpportunityAddressInput!` |  | Input fields for updating an opportunity's address. |

## `updateOpportunityAssignment(input: UpdateOpportunityAssignmentInput!)`

- Return type: `UpdateOpportunityAssignment`
- Deprecated: Yes (The 'updateOpportunityAssignment' field is deprecated. Use `updateOpportunitySalesDetails` instead. - Marked as deprecated on 2026-09-30. - Scheduled for removal on or after 2027-03-30.)
- Description: Update assignment fields for an Opportunity. The possible errors that can be raised are: - KT-CT-8903: Unable to update opportunity. - KT-CT-8906: Opportunity not found. - KT-CT-8913: Organisation is not valid to be assigned. - KT-CT-8946: A team must also be provided when assigning a user. - KT-CT-8947: The team you specified was not found. - KT-CT-8948: The user you specified was not found. - KT-CT-8949: The selected team does not belong to the specified partner. - KT-CT-8950: The selected user does not belong to the specified partner. - KT-CT-8951: The selected user is not a member of the specified team. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOpportunityAssignmentInput!` |  | Input fields for updating an opportunity's assignment. |

## `updateOpportunityDetails(input: UpdateOpportunityDetailsInput!)`

- Return type: `UpdateOpportunityDetails`
- Description: Update the details of an opportunity. The possible errors that can be raised are: - KT-CT-4415: Only one of streetAddress and structuredStreetAddress may be supplied. - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-8912: Funnel not found. - KT-CT-8930: Unable to parse address. - KT-CT-8931: Extra detail value is invalid. - KT-CT-8965: Updating a funnel-less opportunity via this mutation is not yet supported. - KT-CT-8979: Opportunity has been quoted and can no longer be changed. - KT-CT-8996: Only one supply point is allowed per market on a domestic opportunity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOpportunityDetailsInput!` |  | Input fields for updating the address of a opportunity. |

## `updateOpportunityExtraDetails(input: UpdateExtraDetailsInput!)`

- Return type: `UpdateOpportunityExtraDetails`
- Description: Update the extra details of a opportunity. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-8926: Unable to create opportunity. - KT-CT-8965: Updating a funnel-less opportunity via this mutation is not yet supported. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateExtraDetailsInput!` |  | Input fields for updating the extra details of a opportunity. |

## `updateOpportunityProductSelection(input: UpdateOpportunityProductSelectionInput!)`

- Return type: `UpdateOpportunityProductSelection`
- Description: Update an opportunity's funnel and product offering. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-8912: Funnel not found. - KT-CT-8919: Funnel initial stage not set. - KT-CT-8928: The funnel is not active and cannot be used to create this entity. - KT-CT-8979: Opportunity has been quoted and can no longer be changed. - KT-CT-89102: A sales channel is required for this opportunity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOpportunityProductSelectionInput!` |  | Input fields for updating an opportunity's product selection. |

## `updateOpportunitySalesDetails(input: UpdateOpportunitySalesDetailsInput!)`

- Return type: `UpdateOpportunitySalesDetails`
- Description: Update sales and assignment details for an Opportunity. The possible errors that can be raised are: - KT-CT-8903: Unable to update opportunity. - KT-CT-8906: Opportunity not found. - KT-CT-1111: Unauthorized. - KT-CT-8913: Organisation is not valid to be assigned. - KT-CT-8946: A team must also be provided when assigning a user. - KT-CT-8947: The team you specified was not found. - KT-CT-8948: The user you specified was not found. - KT-CT-8949: The selected team does not belong to the specified partner. - KT-CT-8950: The selected user does not belong to the specified partner. - KT-CT-8951: The selected user is not a member of the specified team. - KT-CT-8964: The selected sales channel does not belong to the specified partner. - KT-CT-89102: A sales channel is required for this opportunity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOpportunitySalesDetailsInput!` |  | Input fields for updating an opportunity's sales details. |

## `updateOpportunityStage(input: UpdateOpportunityStageInput!)`

- Return type: `UpdateOpportunityStage`
- Description: Update the stage of a opportunity. The possible errors that can be raised are: - KT-CT-8903: Unable to update opportunity. - KT-CT-1111: Unauthorized. - KT-CT-8910: Received opportunity current stage is not valid. - KT-CT-8914: Stage not found. - KT-CT-8915: Stages are not in the same funnel. - KT-CT-8916: Current stage mismatch. - KT-CT-8917: Stage transition not allowed. - KT-CT-8918: Stage precondition not met. - KT-CT-8965: Updating a funnel-less opportunity via this mutation is not yet supported. - KT-CT-89107: Contact detail changes require confirmation. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOpportunityStageInput!` |  | Input fields for updating the state of a opportunity. |

## `updateOpportunitySupplyPoints(input: UpdateOpportunitySupplyPointsInput!)`

- Return type: `UpdateOpportunitySupplyPoints`
- Description: Set the supply points on an opportunity, along with the enrollment values collected for each. The list is the full desired set: any supply point currently attached and not listed is removed. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-8907: Lead not found. - KT-CT-8912: Funnel not found. - KT-CT-8937: One or more Supply Points cannot be validated. - KT-CT-8965: Updating a funnel-less opportunity via this mutation is not yet supported. - KT-CT-8968: This supply point is already supplied by us for this customer. - KT-CT-8969: A switch is already in progress for this supply point. - KT-CT-8972: Invalid data. - KT-CT-8973: This supply point's market is not covered by the selected product. - KT-CT-8979: Opportunity has been quoted and can no longer be changed. - KT-CT-8996: Only one supply point is allowed per market on a domestic opportunity. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateOpportunitySupplyPointsInput!` |  | Input fields for setting an opportunity's supply points. |

## `updateOptionsLanguagePreference(input: OptionsLanguagePreferenceInput!)`

- Return type: `UpdateOptionsLanguagePreference`
- Description: Update the language preference for an account. Determines the language in which communications about the account are sent. It does not affect the language seen in the UI. The possible errors that can be raised are: - KT-CT-4123: Unauthorized. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `OptionsLanguagePreferenceInput!` |  | Variables needed to update the language preference for an account. |

## `updatePassword(input: UpdatePasswordInput)`

- Return type: `UpdatePassword`
- Description: Update password of the authenticated user This field requires the `Authorization` header to be set. The possible errors that can be raised are: - KT-CT-5460: Old password is invalid. - KT-CT-5450: Password is invalid. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdatePasswordInput` |  |  |

## `updatePaymentDetails(newPaymentDetails: UpdateAccountPaymentInput)`

- Return type: `UpdatePaymentDetails`
- Description: Update the user payment details. The possible errors that can be raised are: - KT-ES-4120: Invalid data. - KT-ES-1130: Unauthorized. - KT-ES-3910: Payment instruction couldn't be created or was cancelled. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `newPaymentDetails` | `UpdateAccountPaymentInput` |  |  |

## `updatePortfolioOperationsTeam(input: UpdatePortfolioOperationsTeamInput)`

- Return type: `UpdatePortfolioOperationsTeam`
- Description: Update the operations team for a portfolio. The possible errors that can be raised are: - KT-CT-9403: Received an invalid portfolioId. - KT-CT-9401: Received an invalid operationsTeamId. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdatePortfolioOperationsTeamInput` |  | Input fields for updating the operations team. |

## `updateProductPrices(input: UpdateProductPricesInput!)`

- Return type: `UpdateProductPricesOutput`
- Description: Update the prices of a product. The possible errors that can be raised are: - KT-CT-12008: Unable to find the product. - KT-CT-12009: Specified product does not have a specification. - KT-CT-12010: Unable to find the product's specification. - KT-CT-12011: The list of provided prices contains validation errors. - KT-CT-12012: Product prices start date is in the past. - KT-CT-12013: Product prices would overwrite existing prices. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateProductPricesInput!` |  |  |

## `updatePropertyAddress(input: UpdatePropertyAddressInput!)`

- Return type: `UpdatePropertyAddress`
- Description: Update the address of an existing property. The possible errors that can be raised are: - KT-CT-6622: Unauthorized. - KT-CT-6638: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdatePropertyAddressInput!` |  | Input fields for updating the address of a property. |

## `updateQuoteConfiguration(input: UpdateQuoteConfigurationInput!)`

- Return type: `UpdateQuoteConfigurationOutput`
- Description: Update a quote configuration's terms, expiry date, and extra details. The possible errors that can be raised are: - KT-CT-12408: Quote configuration not found. - KT-CT-12409: Term not found in quote configuration. - KT-CT-12410: Invalid extra detail field type. - KT-CT-12411: Extra detail not found in quote configuration. - KT-CT-12412: Duplicate term identifiers provided. - KT-CT-12413: Duplicate extra detail field codes provided. - KT-CT-12414: Unsupported term type. - KT-CT-12415: Schedule missing required identifier. - KT-CT-12416: Item missing required identifier. - KT-CT-12417: Schedule not found in term. - KT-CT-12418: Item not found in schedule. - KT-CT-12419: One or more terms not found. - KT-CT-12420: One or more extra details not found. - KT-CT-12421: No extra detail fields provided for update. - KT-CT-12423: Forecast consumption entry not found. - KT-CT-12424: Quote configuration cannot be edited in its current status. - KT-CT-12425: Cannot update rates request. - KT-CT-12426: Extra detail field code or type is not allowed for this client. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateQuoteConfigurationInput!` |  | Input for updating a quote configuration. |

## `updateSiteworksRequest(input: UpdateSiteworksRequestInputType!)`

- Return type: `UpdateSiteworksRequest`
- Deprecated: Yes (The 'updateSiteworksRequest' field is deprecated. Please use updateOnSiteJobsRequest instead. - Marked as deprecated on 2026-03-01. - Scheduled for removal on or after 2027-02-28.)
- Description: Update a Request. The possible errors that can be raised are: - KT-CT-4231: Unauthorized. - KT-CT-4232: Status passed is not valid. - KT-CT-4233: Request does not exist. - KT-CT-4234: Terminated Request cannot be updated. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateSiteworksRequestInputType!` |  | The input objects required to update a Request. |

## `updateUser(input: UpdateUserInput!)`

- Return type: `UpdateUserMutation`
- Description: Update the account user details of the authenticated user. Only one name field can be updated per day, other fields can be updated freely. This prevents users from switching accounts to someone else (usually when moving homes). All account changes should be handled by operations or the move out journey. New customers are exempt from this rule for the first 31 days. This field requires the `Authorization` header to be set. The possible errors that can be raised are: - KT-CT-5413: Invalid data. - KT-CT-5414: Invalid data. - KT-CT-5467: Contact email not found. - KT-CT-5468: Invalid data. - KT-CT-5469: Invalid data. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `UpdateUserInput!` |  | Input fields for updating user. |

## `validateAddress(input: ValidateAddressInput!)`

- Return type: `ValidateAddress`
- Description: Validate an address without persisting it. Accepts address form values (matching the structure from the addressFields query), runs validation, and returns the full descriptor with cleaned/normalised values and per-field errors so the client can compare submitted vs. normalised data. The possible errors that can be raised are: - KT-CT-4413: The supplied address field descriptor identifier is not recognised. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ValidateAddressInput!` |  | The address field values to validate. |

## `validateAgreementRollover(input: ValidateAgreementRolloverInput!)`

- Return type: `ValidateAgreementRollover`
- Description: Validate an agreement rollover. The possible errors that can be raised are: - KT-CT-13705: Agreement rollover not found. - KT-CT-13706: Agreement rollover has an invalid status for this operation. - KT-CT-13708: Agreement rollover validation error. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ValidateAgreementRolloverInput!` |  | Input fields for validating an agreement rollover. |

## `validateEmail(input: ValidateEmailInput!)`

- Return type: `ValidateEmail`
- Description: Validate whether a user's email address is valid via the Kickbox API. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ValidateEmailInput!` |  |  |

## `validatePhone(input: ValidatePhoneNumberInput!)`

- Return type: `ValidatePhone`
- Description: Validate whether a user's phone number is valid. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ValidatePhoneNumberInput!` |  |  |

## `validateSupplyPoint(input: ValidateSupplyPointInput!)`

- Return type: `ValidateSupplyPoint`
- Description: Validate a supply point against its market's industry validation service and return the supply point details it reports, for review before saving. No supply point data is persisted here; save the reviewed values with `updateOpportunitySupplyPoints`. The possible errors that can be raised are: - KT-CT-8906: Opportunity not found. - KT-CT-8907: Lead not found. - KT-CT-8968: This supply point is already supplied by us for this customer. - KT-CT-8969: A switch is already in progress for this supply point. - KT-CT-8970: The supply point could not be validated. - KT-CT-8971: Supply points in this market cannot be validated. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `ValidateSupplyPointInput!` |  | Input fields for validating a supply point. |

## `varyContractTerms(input: VaryContractTermsInput!)`

- Return type: `VaryContractTermsOutput`
- Description: Vary the terms of a contract. The possible errors that can be raised are: - KT-CT-10003: Contract not found. - KT-CT-10008: The contract is currently undergoing an active journey. - KT-CT-10011: Unable to vary contract terms. - KT-CT-10033: Unable to save term. - KT-CT-10012: Contract variation implies breach. - KT-CT-10037: Contract notes feature is disabled. - KT-CT-10038: Contract note reason not found. - KT-CT-10041: Contract is already rescinded. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `VaryContractTermsInput!` |  |  |

## `verifyCustomer(input: VerifyCustomerInput!)`

- Return type: `VerifyCustomer`
- Description: Verify a customer using the provided verification code and type. The possible errors that can be raised are: - KT-CT-4191: Error while verifying the customer. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `VerifyCustomerInput!` |  |  |

## `verifyEmail(input: VerifyEmailInput!)`

- Return type: `VerifyEmail`
- Deprecated: Yes (The 'verifyEmail' field is deprecated. Please use the 'verifyEmailWithTokenPair' mutation instead. - Marked as deprecated on 2026-10-27. - Scheduled for removal on or after 2027-01-27.)
- Description: Verify user's email address. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `VerifyEmailInput!` |  |  |

## `verifyEmailWithTokenPair(input: VerifyEmailWithTokenPairInput!)`

- Return type: `VerifyEmailWithTokenPair`
- Description: Verify an email address with the verification ID and secret token from a verification email. Returns the email address only when the pair matches a pending, unexpired verification request, which is then completed. Otherwise the email is null. The possible errors that can be raised are: - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `VerifyEmailWithTokenPairInput!` |  | Input for verifying an email address with a token pair. |

## `verifyIdentity(input: VerifyIdentityInput!)`

- Return type: `VerifyIdentity`
- Description: Provide identifying information about an account and user to get a scoped token that will permit access to associate an email address with the account's user. The possible errors that can be raised are: - KT-CT-1145: Account/user details do not match. - KT-CT-1113: Disabled GraphQL field requested.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `VerifyIdentityInput!` |  | Details about the user to be verified. |

## `verifyPayerBankAccountDetails(input: VerifyPayerBankAccountDetailsInput!)`

- Return type: `VerifyPayerBankAccountDetails`
- Description: Verify that a bank account belongs to the named payer. The possible errors that can be raised are: - KT-CT-3940: Invalid data. - KT-CT-3987: Invalid payment method type code. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `VerifyPayerBankAccountDetailsInput!` |  | The payer's bank account details and the payment method type to use. |

## `withdrawDunning(input: WithdrawDunningInputType!)`

- Return type: `WithdrawDunning`
- Description: Withdraw a dunning process for an account The possible errors that can be raised are: - KT-CT-4178: No account found with given account number. - KT-CT-11301: Account not in a dunning process for the given path name. - KT-CT-11302: No active dunning process found. - KT-CT-11303: Multiple active dunning processes found. - KT-CT-11306: Withdrawing the dunning process failed. - KT-CT-1113: Disabled GraphQL field requested. - KT-CT-1111: Unauthorized. - KT-CT-1112: 'Authorization' header not provided.

| Arg | Type | Default | Description |
|---|---|---|---|
| `input` | `WithdrawDunningInputType!` |  | Input variables needed for withdrawing a dunning process for an account. |

