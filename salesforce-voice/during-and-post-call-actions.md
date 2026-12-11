---
type: note
summary: Queue/group sync, pending status changes, real-time transcription and signals, supervisor listen/barge, recordings, ACW, MOS, desk phones, headsets, and call replay.
tags: [salesforce, salesforce-voice, transcription, recordings, supervisor]
updated: 2026-12-10
---

# During-Call & Post-Call Actions, Devices & Replay

Scope: mid-call actions (queue/group sync, status changes, transcription, signals, supervisor monitoring), post-call workflows (recordings, CTR sync, ACW, MOS), device support, and page-refresh replay.

## During-Call Actions

- **Queue & Group Management**: Opt in via Salesforce Support -> Setup -> **Partner Telephony** -> **Update Partner Telephony Queues and Groups** -> set `CapabilitiesSupportsQueueManagement = true` and `IntegrationClassId` in `ConversationVendorInfo` -> implement `service_cloud_voice.QueueManager` (`supportsQueueUserGrouping`), `QueueSetup` (`listQueues`, `createQueue`, `removeQueue`, `associateUsersAndGroupsWithQueue`), and `GroupSetup` (`listGroups`, `createGroup`, `associateUsersWithGroup`).
- **Pending Status Change**: Set `CapabilitiesResult.hasPendingStatusChange = true` so reps can change status mid-call via `setAgentStatus(..., enqueueNextState)`. Winter '24+: handle `SET_AGENT_STATUS` between `CALL_STARTED` and `CALL_CONNECTED` (before accept/decline).
- **Real-Time Transcription**: Add **Enhanced Conversation** to the VoiceCall Lightning page. Send transcripts with JWT via **Create Transcript API**, **Create Transcripts in Bulk API**, or Connect REST API.
  - For transfers, pass the `parentVoiceCall`'s `vendorCallKey`.
  - For unmerged consult calls, use the consult VoiceCall's `vendorCallKey`; after merging with a multiparty call, use the first multiparty VoiceCall's `vendorCallKey`.
- **Real-Time Signals**: Set `CapabilitiesSupportsIntelligence = true` in `ConversationVendorInfo` and implement `service_cloud_voice.IntelligenceServiceProvider` (`getSupportedIntelligenceServicesAndSignalTypes`) returning `IntelligenceServiceResponse` with `IntelligenceSignalType` (`Category`, `Sentiment`).
- **Supervisor Listen In & Barge In**:
  - Assign **Salesforce Voice Contact Center Supervisor** + **Agent (Partner Telephony)** permissions, add supervisor to the Contact Center, add Omni-Channel Supervisor to the Lightning console, and set `CapabilitiesResult.hasSupervisorListenIn = true` (plus `hasSupervisorBargeIn = true` to allow unmuted barge-in).
  - Softphone calls `superviseCall(supervisedCallInfo)` -> Connected, and `supervisorDisconnect(call)`. Hardphone triggers `SUPERVISOR_CALL_STARTED` -> `SUPERVISOR_CALL_CONNECTED` -> `SUPERVISOR_HANGUP`.
  - Barge-in transcripts use `POST /voiceCalls/${vendorCallKey}/messages` with `senderType: "SUPERVISOR"`. Recording toggle requires `hasRecord`, `callInfo.recordEnabled`, `hasSupervisorListenIn`, `hasSupervisorBargeIn`, and connected call state.

## Post-Call Actions

- **Call Recordings**:
  - Update via `Update VoiceCall` API with `recordingLocation` (<= 1,000 chars; domain must be in Salesforce **Trusted URLs**), `totalHoldDuration` (0 if hold excluded), and `agentInteractionDuration` (player total = sum of these two; `callDurationInSeconds` is `endTime - startTime`).
  - Dynamic/expiring URLs: set `CapabilitiesResult.hasSignedRecordingUrl = true` and implement `getSignedRecordingUrl(recordingUrl, vendorCallKey, callId)`.
  - Mid-call pause/resume: implement `pauseRecording(call)` and `resumeRecording(call)`.
  - **Universal Call Recording Playback**: set `supportsUniversalCallRecordingAccess = true` in `ConversationVendorInfo`, connect the Contact Center, implement `RecordingMediaProvider.getSignedUrls`, and enable **Let any Salesforce user listen to this contact center's recordings** (note: Salesforce warns users outside the contact center can hear unredacted recordings).
- **Post-Call Contact Record Sync**: Call `Update VoiceCall` (`https://{org_domain_name}.my.salesforce-scrt.com/telephony/v1`, JWT-signed, asynchronous) to update post-call fields (`callDuration`, `numberOfHold`, `disconnectReason`). Set `disconnectReason: "CALLBACK"` when a caller schedules a callback and disconnects so it is not marked abandoned.
- **After Conversation Work (ACW)**: Emit `AFTER_CALL_WORK_STARTED` via `publishEvent()` with `{ callId }` whenever the rep enters wrap-up (do not emit on missed calls without wrap-up), implement `wrapUpCall()`, and emit `WRAP_UP_ENDED` (`{ callType, callId, callStatus: 'ended' }`) if using Sales Engagement cadences.
- **Mean Opinion Score (MOS, ITU-T G.107)**: Set `config.supportsMos` in `setAgentConfig()`, publish `UPDATE_AUDIO_STATS` during the connected call, and set `isAudioStatsCompleted: true` on the final event to store the G.711 MOS on `VoiceCall`.

## Desk Phones, Headsets & Call Replay

- **Desk Phone Support**: Return `phones: ["SOFT_PHONE", "DESK_PHONE"]` and `selectedPhone` from `getAgentConfig()`, and `SetAgentConfigResult` from `setAgentConfig()`. Hardphone events must explicitly call `publishEvent()` / `publishError()` (`MUTE_TOGGLE`, `HOLD_TOGGLE`, `RECORDING_TOGGLE`, `SWAP`, `CONFERENCE`, `ADD_PARTICIPANT`) and set `call.callInfo.isSoftphoneCall = false` (and `acceptEnabled: false`, `declineEnabled: false`) to prevent event loops.
- **Headset Support (HID)**: Set `VoiceCapabilitiesResult.isHidSupported = true`, add device-specific HID parsers (demo connector has samples in `src/hid` for Plantronics Blackwire 5220 and Jabra Evolve Link Ms), and explicitly call `publishEvent()` / `publishError()`.
- **Replay Active Calls on Refresh**: Implement `getActiveCalls()` backed by **server-side** call state (not localStorage) so refreshes replay `CALL_STARTED` or `CALL_CONNECTED`. To handle replay manually instead, set `CallInfo({ isReplayable: false })`.

## References

- [During Call Actions](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-during-calls.html)
- [Post-Call Actions](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-postcall.html)
- [Desk Phone Support](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-advanced-desk-phone-support.html)
- [Enable Headset Support](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-enable-headset.html)
- [Replay Active Calls on Refresh](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-advanced-replay-active-calls.html)
