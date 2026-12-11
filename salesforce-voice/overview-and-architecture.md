---
type: note
summary: Architecture, editions, Voice Resiliency, and release highlights for Salesforce Voice with Partner Telephony.
tags: [salesforce, salesforce-voice, partner-telephony, architecture]
updated: 2026-12-10
---

# Salesforce Voice with Partner Telephony — Overview & Architecture

Scope: architectural model, editions, resiliency requirements, and recent breaking changes for telephony providers integrating their telephony system with Salesforce Voice (formerly Service Cloud Voice).

## Editions & Audience

- **Intended audience**: telephony providers building a connector and managed package so customers can integrate their telephony system with Salesforce Voice. (Org admins implementing an existing setup use the Salesforce Voice with Telephony Providers Implementation Guide; adding Messaging uses Bring Your Own Channel for CCaaS.)
- **Availability**: Lightning Experience in **Performance**, **Enterprise**, **Unlimited**, and **Developer** Editions; Sales Cloud, Service Cloud, and Government Cloud as an add-on license. Government Cloud supports only Amazon Connect and Partner Telephony.
- **Naming**: Service Cloud Voice was rebranded to **Salesforce Voice** (Summer '26); metadata/API identifiers (such as `ServiceCloudVoice`, `scv-connector-base`, `service_cloud_voice`) still use the legacy name.

## Core Architecture

A Partner Telephony integration connects three surfaces:

1. **Managed Package & Metadata (`ConversationVendorInfo`)** — distributes the vendor's `ConversationVendorInfo` record (`vendorType: ServiceCloudVoicePartner`), capability flags, `connectorUrl`, `customLoginUrl`, optional `customConfig` object, `NamedCredential`, LMS bridge component, and an Apex integration class implementing `service_cloud_voice` interfaces. See [package-and-org-setup.md](package-and-org-setup.md) and [apex-and-connector-api-reference.md](apex-and-connector-api-reference.md).
2. **Client-Side Connector (`scv-connector-base`)** — runs inside the Omni-Channel utility iframe (external HTTPS host or packaged Visualforce page), translating between Salesforce and the telephony system via the Service Cloud Connector API (`publishEvent`, `publishError`, `TelephonyConnector`). See [connector-and-authentication.md](connector-and-authentication.md).
3. **Server-to-Server Telephony Integration REST API (SCRT2)** — calls `https://{org_domain_name}.my.salesforce-scrt.com/telephony/v1` signed with RSA SHA256 JWT (private key paired with `reqTelephonyIntegrationCertificate` on the Contact Center) to create/update `VoiceCall` records, send transcripts, execute Omni-Channel flows, and clear routing. See [call-start-and-dialing.md](call-start-and-dialing.md) and [routing-and-transfers.md](routing-and-transfers.md).

## Voice Resiliency

Voice Resiliency keeps inbound calling, outbound calling, transfers, and callbacks working if conversation entity creation fails (for example, exceeding conversation limits or background service disruption):

1. If `POST /telephony/v1/voiceCalls` fails, perform up to **three retries**.
2. If retries still fail, **still route the call** to the rep or queue and emit the `CALL_STARTED` event through the connector.
3. Note: in Voice Resiliency mode, consult calls are supported, but no entity association is created between the consult call and multiparty call, and no consult-start notification appears in the conversation component.

## Recent Guide & Platform Highlights

- **Summer '26**: Demo connector storage moved from browser `localStorage` to server-side `RemoteStorage` with REST endpoints (`/api/users/{username}/{storageKey}`); External Client Apps (ECA) replace Connected Apps for Dev Hub and rep SSO (starting Spring '26, new Connected Apps require Salesforce Support approval).
- **Spring '26**: Added Unified Routing for Desk Phone, outbound telephony error code mapping (`error.type`), and ending a consult call during an ongoing multiparty call.
- **Winter '26**: Added multiple connector/login URL support via `service_cloud_voice.VendorConfigProvider`; renamed Contact Trace Record (CTR) to Contact Record.
- **Spring '25 – Summer '25**: Unified Routing expanded to outbound calls, skills-based routing, and call transfers; added `Disable Call Actions`, `Headset Support`, and `Multiparty Calls and Consult Calls`; Connector API moved to the standalone Service Cloud Connector API Reference.
- **Winter '25**: Event/error constants migrated (e.g., `VOICE_EVENT_TYPE.CALL_CONNECTED`, `SHARED_ERROR_TYPE.LOGIN_REQUIRED`); `CapabilitiesResult`/`getCapabilities` split into `SharedCapabilitiesResult`/`VoiceCapabilitiesResult` and `getSharedCapabilities`/`getVoiceCapabilities`.

## References

- [Overview — Salesforce Voice with Partner Telephony Developer Guide](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-dev-guide.html)
- [Recent Changes](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-changes-to-guide.html)
- [Add Support for Voice Resiliency](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-voice-resiliency.html)
