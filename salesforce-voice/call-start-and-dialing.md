---
type: note
summary: Inbound call creation, record linking, callbacks, dialers, phone book, voicemails, call control visibility, outbound errors, and multiparty/consult calls.
tags: [salesforce, salesforce-voice, voice-calls, callbacks, multiparty]
updated: 2026-12-10
---

# Call Start, Dialing, Callbacks & Multiparty Calls

Scope: initiating inbound/outbound calls, record creation and linking, callbacks, voicemails, UI call control toggles, outbound error mapping, and multiparty/consult calls.

## Inbound Call Creation & Record Linking

- **SCRT2 Endpoint**: `https://{org_domain_name}.my.salesforce-scrt.com/telephony/v1` authenticated with RSA SHA256 JWT (signed by the telephony server's private key matching `reqTelephonyIntegrationCertificate`).
- **Create VoiceCall (`POST /telephony/v1/voiceCalls`)**: Creates the `VoiceCall` record prior to routing. Pass IVR data or `RecordTypeId` inside `callAttributes` (e.g., `{"callAttributes": "{\"RecordTypeId\": \"012300000012BYNQAG\"}"}`).
- **Record Linking**:
  - Add **Voice Calls** single related list to Case/object Lightning Record Pages.
  - Configure **Channel-Object Linking** rules for the Phone channel and add **Object-Linking Notifications** as a background utility item in App Manager.
  - Use **Flow Builder** for custom Case/Contact linking on VoiceCall.

## Callbacks

- **Queued Callbacks**: Publish `Constants.VOICE_EVENT_TYPE.QUEUED_CALL_STARTED` via `publishEvent()` with `PhoneCall({ callType: 'callback', callInfo: { initialCallId: previousVendorCallKey }, ... })`. Passing `initialCallId` links the callback `VoiceCall` (`VC2.previousCall = VC1`, `VC1.nextCall = VC2`); optional if no prior inbound call exists.
- **Click-to-Dial / ContactRequest Callbacks (API v60.0+)**:
  1. Create `ContactRequest` (`IsCallback = true`) and `AgentWork`.
  2. When rep accepts, they either click-to-dial (creates a callback `AgentWork`) or click **Transfer**, in which case the partner emits `TRANSFER_CALLBACK_REQUEST` and Salesforce sends `add_participant` with `isBlindTransfer=true`.
  3. Listen for `AgentWorkClosed` to release rep capacity.

## Outbound Dialers & Phone Book

- **Preview (Push) Dialer**: `PREVIEW_CALL_STARTED` is unsupported since Winter '23. Build a preview dialer component calling the Aura Toolkit API `startPreviewCall`, which creates a `VoiceCall` with `CallType = Outbound` and `CallOrigin = Preview`.
- **Progressive Dialer**: Dials the customer first; once answered, runs the inbound flow (`createVoiceCall` -> `CALL_STARTED` -> accept/decline).
- **Phone Book (`hasPhoneBook = true` in `CapabilitiesResult`)**:
  - `dial()` maps contact type `agent` to `callType = InternalCall` (rep `participantType = Initial_Caller`, receiving rep `Agent`) and `queue` to `Outbound`.
  - Requires **Voice Call (`VoiceCall`)** Change Data Capture enabled in Setup and a read-only sharing rule on `VoiceCall` for phone book reps (because ownership shifts to Rep 2 on `InternalCall`). Passing `participantId` in transcripts ensures both rep names appear. Transferring an `InternalCall` to a third rep creates a `VoiceCall` with `callType = Transfer`.

## Voicemails

1. Create `VoiceCall` (`POST /telephony/v1/voiceCalls`) or update it (`isActiveCall: true`) with `callOrigin: "Voicemail"`.
2. Send transcript (`Create Transcript` API), execute Omni-Channel Flow (`dialedNumber` routing config; flows can branch on `VoiceCall.CallOrigin`), and finalize with `Update VoiceCall` (`isActiveCall: false` + recording details).

## Hiding, Disabling & Line-Specific Call Controls

- **Hide per-call buttons**: Set `false` on `CallInfo.show*` (e.g., `showAddCallerButton`) for Mute, Record, Add Caller, Blind Transfer, Merge, Swap (keypad is always shown).
- **Disable capabilities / controls**: In `getVoiceCapabilities()` (`VoiceCapabilitiesResult`), set `isDialPadDisabled` or `isPhoneBookDisabled` to `true`; in `CallInfo`, set `endCallDisabled: true` (can be updated mid-call via `CALL_UPDATED`).
- **Line-specific participant removal**: Set `CallInfo.removeParticipantVariant` to `ALWAYS`, `NEVER`, or `ALWAYS_EXCEPT_ON_HOLD`.

## Map Telephony Errors to Outbound Call Errors

In `dial()`, intercept provider errors, set `error.type = Constants.VOICE_ERROR_TYPE.<CONSTANT>`, and return `Promise.reject(error)`. Unset/null defaults to `CAN_NOT_START_THE_CALL`.

Supported constants: `AGENT_AT_MAXIMUM_CAPACITY`, `AGENT_NOT_INITIALIZED`, `PHONE_NUMBER_NOT_VALID`, `PHONE_NUMBER_NOT_VALID_E164_FORMAT`, `AREA_CODE_NOT_IN_DIALABLE_LIST`, `UNAUTHORIZED_SERVICE_CALL`, `OUTBOUND_QUEUE_MISCONFIGURED`, `CALL_THROTTLED`, `TIMEOUT_ERROR`, `UNABLE_TO_CONNECT_TO_AGENT`.

## Multiparty Calls & Consult Calls

Requires Salesforce Support to enable org permissions **Salesforce Voice: Multi-party conferencing** and **Salesforce Voice: Multi-party consult**. Supports up to **6 participants** (including rep and customer) plus a supervisor listening/barging in.

- **Add participants**: In `addParticipant()`, create a `Transfer` `VoiceCall`; setting `callAttributes.isAutoMergeOn = true` renders participants in a collapsible call group instead of two separate warm-transfer calls.
- **Per-participant mute/remove**: Pass the target `call` to `mute(call)` / `unmute(call)` (with `MuteToggleResult.isGlobal`: `true` for rep, `false` for participant) and `endCall(call, agentErrorStatus)`. Ending all participants at once is unsupported.
- **Consult calls**: Set `VoiceCapabilitiesResult.hasConsult = true`. `dial(contact, dialOptions)` receives `dialOptions.isConsultCall = true` (creates `CallType = Consult`). Do not invoke `hold()` for the call group; optionally keep hold music off so group participants can keep talking. Pass `contactId: call.callId` in `RecordingToggleResult` for `pauseRecording`/`resumeRecording`.
- **End or merge consult**: `endCall()` updates `activeCalls` and fires `HANGUP` (if consult ends or 0 active calls remain) or `PARTICIPANT_REMOVED`. To merge, `conference()` resolves `HoldToggleResult({ isCallMerged: true, calls })` (or deskphone publishes `PARTICIPANTS_CONFERENCED`).
- **Key limitations**: Incompatible with Salesforce Voice Toolkit API, Omni-Channel Unified Routing, keyboard shortcuts/headset controls, and standard-navigation apps.

## References

- [Start Calls](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-start-calls.html)
- [Manage Multiparty Calls and Consult Calls](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-multiparty-consult-calls.html)
- [Map Telephony Error Codes to Salesforce Outbound Call Errors](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-outbound-error.html)
- [Send Voicemails to Reps](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-voicemail.html)
