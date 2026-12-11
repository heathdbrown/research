---
type: note
summary: Omni-Channel flows, queue/rep mapping, rep status syncing, missed/error call handling, Unified Routing, and call transfers.
tags: [salesforce, salesforce-voice, routing, omni-channel, transfers]
updated: 2026-12-10
---

# Routing, Presence Syncing & Call Transfers

Scope: routing inbound/outbound calls via External Routing or Unified Routing, syncing rep presence, handling missed/failed calls, and configuring call transfers.

## Omni-Channel Flows, Channels & Mapping

- **Omni-Channel Flows**: Invoke `POST /telephony/v1/voiceCalls/{CALL_ID}/omniFlow` (creates a `PendingServiceRouting` / PSR record). Always call `Clear Routing` (`/telephony/v1/voiceCalls/{CALL_ID}/clearRouting`) to remove orphaned PSRs if a call is abandoned or declined.
- **Contact Center Channels**: Configure under **Partner Telephony Contact Centers -> Contact Center Channels**. Set `CapabilitiesSupportsPartnerPhoneNumbers = true` in `ConversationVendorInfo` and implement `service_cloud_voice.PhoneNumberProvider.listPhoneNumbers()` to populate phone numbers dynamically.
- **Queue Mapping**: Set `partnerTransferDestinationsSupported = true` in `ConversationVendorInfo` and implement `service_cloud_voice.TransferDestinationProvider.getQueues()`.
- **Rep Mapping**: Set `userSyncingSupported = true` in `ConversationVendorInfo` and implement `service_cloud_voice.UserSyncing`; mappings are stored in `CallCenterRoutingMap`.
- **Voice Extension FlexiPage**: Admins can customize softphone controls via a Voice Extension FlexiPage in Lightning App Builder and enable it per Contact Center.

## Rep Statuses & Two-Way Syncing

- **Infinite Wrap-Up Rule**: Keep the telephony system in infinite wrap-up after calls (including ACW) so reps stay `NotAvailableForRouting` until `SetAgentStatus` fires when closing the VoiceCall tab or going online.
- **Two-Way Sync**: During `init()`, `callCenterConfig.userPresenceStatuses` maps `statusId` -> `{ statusName, hasChannels, isOffline, statusId }` (`"0"` is reserved for `Offline`). From connector to Omni-Channel, call `publishEvent({ eventType: "SET_AGENT_STATUS", payload: new AgentStatusInfo({ statusId }) })` (ignored if rep is on a call). From Omni-Channel to vendor, handle `setAgentStatus()`.

## Handling Missed Calls & Call Errors (`HANGUP` Ownership)

- **Do NOT emit `HANGUP` from partner connector** when the base connector already sends it (rep clicks **End Call**, rep **Declines**, or **Blind Transfer**), or duplicate `HANGUP` events will break the softphone.
- **DO emit `HANGUP` via `publishEvent()`** when:
  - End user disconnects mid-conversation: `call.reason = "ended"`.
  - Missed call or system/network error: `call.reason = "error"`, `call.closeCallOnError = false` (keeps conversation open in `New` state unless you want it closed), and set `call.agentStatus` to `MissedCallAgent`, `FailedConnectAgent`, or `FailedConnectCustomer`.
- Configure automatic presence updates on decline/timeout in Setup under **Presence Configuration Settings**.

## External Routing vs. Unified Routing

- **External Routing (Default)**: Partner identifies target rep or executes Omni-Channel Flow, then sends `CALL_STARTED` for that rep.
- **Unified Routing**: Set `CapabilitiesSupportsUnifiedRouting = true` in `ConversationVendorInfo` (irreversible once `true`; admins enable per Contact Center). Place calls in a holding queue on the telephony side; Salesforce owns inbound/outbound routing, skills-based routing, and transfers:
  - Flow: `POST /telephony/v1/voiceCalls` -> Execute Omni-Channel Flow -> Omni pushes `AgentWork` -> on `ACCEPT_CALL`, vendor connector establishes audio stream (on audio failure, server calls `reroute`) -> on customer drop, server calls `clearRouting`.
  - **Desk Phone Unified Routing**: Connector listens for `WORK_ASSIGNED` -> rings desk phone -> emits `CALL_CONNECTED` on answer, or hangup + `cancelAndReroute` on miss/decline.
  - **Transfer via Route Voice Call API**: `PATCH /telephony/v1/voiceCalls/route/{voiceCallId}` with `{ routingTarget, fallbackQueue, flowInputParameters }` to route to an Agent ID, Queue ID, or Flow ID (`executeOmniFlow` cannot be used for BYOT Unified Routing transfer-to-flow).
  - **Request Callback API**: `POST /voiceCalls/{voiceCallId}/requestCallback` with `{ callbackNumber, vendorCallKey?, isPreviewCallback? }`.

## Call Transfers & Phone Contact Search

- **Estimated Wait Times**: Set `CapabilitiesResult.hasQueueWaitTime = false` for Salesforce calculation (requires >= 1 accepted call in the last 10 minutes; pass `queueId`, `queueTimestamp`, `queueName` in `CallInfo`) or `true` to supply `Contact.queueWaitTime` (seconds). *Unified Routing uses Salesforce calculations exclusively.*
- **Agent Availability**: Set `AgentConfigResult.hasAgentAvailability = true` to supply availability on `Contact` (unsupported in Unified Routing), or `false` so Salesforce resolves via `CallCenterRoutingMap` (`Available` = Voice channel + 100% capacity, `Busy`, `Offline`).
- **Customize Destination List**: Set `PhoneContactsResult.contactTypes` to restrict transfer tabs (`Agent`, `Contact`, `Queue`, `Flow`).
- **Transfer to Omni-Channel Flow**: Set `CapabilitiesResult.hasTransferToOmniFlow = true`; `addParticipant()` receives `{Namespace}__{FlowApiName}`, creates a `Transfer` `VoiceCall`, and invokes Execute Omni Flow (or `routeVoiceCall` under Unified Routing).
- **Transfer to Queue**: On `Create VoiceCall`, set `initiationMethod = "Transfer"` and `queue` to the Salesforce Queue ID or vendor external queue ID.
- **Blind Transfer**: Set `CapabilitiesResult.hasBlindTransfer = true`, handle `addParticipant(contact, call, true)` (base connector sends `HANGUP` for the first call; hardphone blind transfers emit `PARTICIPANT_ADDED`).
- **Click-to-Dial Transfers**: `lightning:clickToDial` lets reps add or blind-transfer to clicked numbers while on a call (disabled once call ends or a participant is already added).
- **Phone Contact Search**: Set `AgentConfigResult.hasContactSearch = true` for server-side `getPhoneContacts({ contains, limit: 50, offset })` pagination; `false` loads up to 1,000 contacts for client-side pseudo-search. *Unified Routing ignores `hasContactSearch`, fetches agents/queues/flows directly, and caps external contacts at 1,000.*

## References

- [Route Calls](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-route.html)
- [Unified Routing](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-unified-routing.html)
- [Handling Missed Calls and Call Errors](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-handled-missed-calls.html)
- [Transfer Calls](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-transfer.html)
- [Phone Contact Search](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-phone-contact-search.html)
