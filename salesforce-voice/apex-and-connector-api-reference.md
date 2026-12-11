---
type: note
summary: Catalog of service_cloud_voice Apex interfaces, ConversationVendorInfo flags, Connector API pointers, ECI requirements, and call scenario diagrams.
tags: [salesforce, salesforce-voice, apex, connector-api, reference]
updated: 2026-12-10
---

# Apex & Connector API Reference Summary

Scope: index of all `service_cloud_voice` Apex interfaces, their required `ConversationVendorInfo` capability flags, Connector API SDK pointers, Einstein Conversation Insights (ECI) URL rules, and Call Scenario Diagrams.

## `service_cloud_voice` Apex Interfaces

Every implemented interface must also have its corresponding capability enabled on `ConversationVendorInfo` (otherwise Salesforce will not invoke it). Return `success: true` with the payload on success, or `success: false`, `errorMessage`, and `null` response field on failure.

| Interface | Capability Flag on `ConversationVendorInfo` | Methods & Purpose |
|---|---|---|
| `PartnerConnector` | `namedCredentialSupported` | `connect(ContactCenterInfo)` -> tests Named Credential and returns `Map<String, String>` of partner contact centers |
| `KeyProvider` | `keyProvisioningSupported` / `CapabilitiesSupportsKeyProvisioning` | `getPublicKey(ContactCenterInfo)` -> returns public key and expiration date for provisioning/renewal |
| `PartnerSSO` | `agentSSOSupported` | `setupSamlIdentityProvider(SetupSamlIdpRequest)` and `getConnectedAppSetupParams(ContactCenterInfo)` (ACS, entity, SLO URLs for ECA) |
| `UserSyncing` | `userSyncingSupported` | `addUsersToContactCenter(UserSyncingRequest)` -> atomic user sync returning Salesforce-to-partner user ID map |
| `TransferDestinationProvider` | `partnerTransferDestinationsSupported` | `getQueues(ContactCenterInfo)` -> returns `Map<String, String>` of queue IDs and names for queue mapping |
| `PhoneNumberProvider` | `CapabilitiesSupportsPartnerPhoneNumbers` | `listPhoneNumbers(PhoneNumberRequest)` -> returns `PhoneNumberInfo` list (`phoneNumber`, `countryCode`, `identifier`) |
| `RecordingMediaProvider` | `einsteinConversationInsightsSupported` / `supportsUniversalCallRecordingAccess` | `getSignedUrls(RecordingMediaRequest)` -> returns `RecordingMediaItem(vendorCallKey, signedRecordingUrl, expiryTime, errorCode)` |
| `QueueManager` | `CapabilitiesSupportsQueueManagement` | `supportsQueueUserGrouping(ContactCenterInfo)` |
| `QueueSetup` | `CapabilitiesSupportsQueueManagement` | `listQueues`, `createQueue`, `removeQueue`, `associateUsersAndGroupsWithQueue` |
| `GroupSetup` | `CapabilitiesSupportsQueueManagement` | `listGroups`, `createGroup`, `associateUsersWithGroup` |
| `IntelligenceServiceProvider` | `CapabilitiesSupportsIntelligence` | `getSupportedIntelligenceServicesAndSignalTypes(IntelligenceServiceRequest)` -> `Category` / `Sentiment` signals |
| `UpdateOrgDomainProvider` | — | `updateOrgDomainValues(ContactCenterInfo)` -> notifies vendor of My Domain (`orgDomainVal`) and `scr2Url` changes |
| `VendorConfigProvider` | `CapabilitiesSupportsMultiVendorConfig` | `getVendorConfigDetails(VendorConfigRequest)` -> returns `List<VendorConfigInfo>` (`connectorUrl`, optional `loginUrl`) |
| `VFSProvider` | `phoneNumberProcurementSupported`, `voicemailPersonalizationSupported` | `getAvailablePhoneNumbers`, `getClaimedPhoneNumbers`, `claimPhoneNumber` (E.164), `syncVoicemailRecording` (`VoiceMailGreeting2.GreetingUrl`), `deleteVoicemailRecording` |

## Einstein Conversation Insights (ECI) Recording URL Constraints

- Available in Performance and Unlimited Editions (add-on in Enterprise).
- Enable `einsteinConversationInsightsSupported = true` on `ConversationVendorInfo` and implement `RecordingMediaProvider.getSignedUrls` returning URLs valid for at least **5 minutes** (`expiryTime` in minutes, or `NULL` if non-expiring; set `errorCode` to HTTP error if missing — Salesforce retries everything except `404`).
- Required URL regex patterns:
  - **AWS S3**: `https://[a-z\d\.-]*s3[a-z\d\.-]*amazonaws\.com\S*\.(?P<file_extension>wav|mp3|flac|mp4|m4a)`
  - **Google Cloud Storage**: `https://storage.googleapis.com/[a-z\d\.-]*/\S*\.(?P<file_extension>wav|mp3|flac|mp4|m4a)`

## Service Cloud Connector API & Call Scenario Diagrams

- **Service Cloud Connector API** (`scv-connector-base` SDK): Documentation moved to the standalone [Service Cloud Connector API Reference](https://developer.salesforce.com/docs/service/service-connector-api/overview) (split into Common/Base Connector API and Voice/Interface Methods).
- **Call Scenario Diagrams**: Visual sequence diagrams covering Rep Accepts Inbound, Rep Declines Inbound, Rep Makes Outbound, Rep Transfers a Call, Multiparty Calls (Parts 1 & 2), and Consult Calls live in [Call Scenario Diagrams](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-advanced-call-scenario-diagrams.html).

## References

- [Apex Reference](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-apex-reference.html)
- [Service Cloud Connector API Reference](https://developer.salesforce.com/docs/service/service-connector-api/overview)
- [Einstein Conversation Insights (Call Coaching)](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-einstein-conversation-insights.html)
- [Call Scenario Diagrams](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-advanced-call-scenario-diagrams.html)
