---
type: note
summary: Demo connector, Connector API, Voice Call Simulator, SSO/login page, key provisioning, Partner Settings UI, multi-URL config, custom errors, and LMS/Toolkit bridges.
tags: [salesforce, salesforce-voice, connector-api, sso, lms]
updated: 2026-12-10
---

# Connector, Authentication & UI Customization

Scope: connecting the telephony system to Salesforce via the Service Cloud Connector API, authenticating reps, and customizing the connector/Omni-Channel UI.

## Demo Connector (`byo-demo-connector`)

- **Purpose**: Reference sample with telephony API mocks and the **Voice Call Simulator** (`https://<host>:8080/remote.html`). Salesforce supports demo connector features, not custom connector code debugging.
- **Run locally**:
  1. Clone `https://github.com/salesforce-misc/byo-demo-connector.git` and run `npm install`.
  2. Place your OpenSSL `private.key` at `src/server/private.key` (see [package-and-org-setup.md](package-and-org-setup.md)).
  3. Run `npm start` (or separately `npm run client` and `npm run server`). Default ports: **8080** (SSL connector web server / `adapterUrl`) and **3030** (SCRT2 REST API connector for call creation, transcription, and recording).
  4. Accept the self-signed certificate in the browser by visiting `https://<serverURL>:8080/remote.html`.
- **Summer '26 Storage Breaking Change**:
  - Replaced browser `localStorage` with server-side `RemoteStorage` (in-memory, scoped by username; resets on server restart — use persistent storage in production).
  - Storage keys: `activeCalls`, `agentConfig`, `capabilities`, `contactTypes`, `callInfo`.
  - All storage methods (`getActiveCallsObj()`, `handleSocketMessage()`, `remoteStorage.getItem()`, `remoteStorage.setItem()`) are async (`await`).
- **Voice Call Simulator (`remote.html`)**: Simulates softphone & hardphone flows across **Agent Settings**, **Call Transcript**, **Call Simulator** (initial state, Omni controls, inbound/outbound/add participant/callback, active calls), **Login Settings**, **Call Recording** (URL <= 1,000 chars, Trusted URL `media-src`), **Messages** (LMS bridge), **Errors** (`Display an error`), and **MOS**.

## Hosting the Connector as a Visualforce Page

1. In the connector repo, run `npm run build:dev` (or `npm run build:prod`) to emit `dist/`.
2. Add the built JS to `force-app/main/default/staticresources` with `-meta.xml`.
3. Create a Visualforce page in `force-app/main/default/pages/` using `<apex:page><apex:includeScript value="{!$Resource.REPLACE_WITH_CONNECTOR_RESOURCE_NAME}"/></apex:page>`.
4. Set `adapterUrl` / `reqAdapterUrl` in `ConversationVendorInfo` to `/apex/<namespace>__<vfPageName>`.
5. Calls to SCRT2 (`salesforce-scrt.com/telephony/v1`) still require either a standalone server signing requests with JWT or an Apex REST Web Service called by the Visualforce connector.

## Authentication (SSO & Custom Login Page)

### Single Sign-On (SAML 2.0 via External Client App)

1. Setup -> **Identity Provider** -> enable and click **Download Metadata**.
2. Create a **Local External Client App (ECA)** (recommended over Connected App as of Spring '26) and configure SAML 2.0 settings and policies; assign permitted profiles/permission sets under **External Client App Manager -> Policies**.
3. **Headless SSO**: During `init(ssoConfig)`, Salesforce passes the `.callCenter` config to the connector iframe. Authenticate via `ssoConfig` and return `Promise.resolve(new InitResult({}))` (or `Promise.reject(...)`, which dispatches `CAN_NOT_LOG_IN`).

### Custom Telephony Login Page (Non-SSO)

1. Set `<customLoginUrl>` in `ConversationVendorInfo`.
2. In `init()`, return `InitResult` with `showLogin: true` and optional `loginFrameHeight` (default `350`). Omni-Channel loads `scvVendorLoginUrl` from `callCenter` `customSettings` in an iframe.
3. Publish login outcome:
   ```javascript
   publishEvent({ eventType: Constants.SHARED_EVENT_TYPE.LOGIN_RESULT, payload: new GenericResult({ success: true }) });
   ```
4. Trigger session-timeout logout from the connector:
   ```javascript
   publishEvent({ eventType: Constants.SHARED_EVENT_TYPE.LOGOUT_RESULT, payload: new LogoutResult({ success: true, loginFrameHeight: 350 }) });
   ```

## Automated Key Provisioning & Multi-URL Support

- **Key Provisioning**: Set `CapabilitiesSupportsKeyProvisioning = true` in `ConversationVendorInfo` and implement `service_cloud_voice.KeyProvider.getPublicKey(ContactCenterInfo)`. Triggered during Connect Account and **Update Key** (details or list action). Expired keys show a red circle-slash icon; keys expiring within 5 days show a yellow warning icon.
- **Multiple Connector / Login URLs** (Winter '26+): Set `CapabilitiesSupportsMultiVendorConfig = true` in `ConversationVendorInfo` and implement `service_cloud_voice.VendorConfigProvider.getVendorConfigDetails(VendorConfigRequest)` returning `VendorConfigResponse` (`List<VendorConfigInfo>` pairing mandatory `connectorUrl` with optional `loginUrl`). Do not repeat the default CVI URLs in the response; entries with a null `connectorUrl` are ignored.

## Partner Settings UI & Custom Error Messages

- **Partner Settings LWC**: Set `TelephonySettingsComponent` in `ConversationVendorInfo` to `{namespace}:{componentName}`. The LWC renders inside Omni-Channel **Additional Settings** and must expose `@api save()` and `@api cancel()` hooks.
- **Custom Error Messages**: Reject failed Connector API promises with a `CustomError` (referencing a Custom Label formatted `<namespace>.<labelName>`, or `c.<labelName>` when unnamespaced) or use `publishError`. Note: if the label cannot be resolved, Salesforce shows `We couldn’t find [namespace.customErrorLabel].` instead of falling back to the generic label.

## Communicating with Lightning Components

- **LMS Bridge (Recommended — more secure and flexible)**: Set `bridgeComponent` in `ConversationVendorInfo` (production) or `messageBridgeComponentFqn` in `CallCenter.customSettings` (local testing). Must have no UI markup.
  - **Aura**: Implements `service_cloud_voice:messageBridge`, references `{namespace}__{channel}__c`, implements `publishMessage`, invokes `v.handleMessage`, filters `source != 'CONNECTOR'` to avoid echo.
  - **LWC**: Imports `@salesforce/messageChannel/{channel}__c` (no namespace), exposes `@api publishMessage(message)` and `@api handleMessage`, subscribes with `APPLICATION_SCOPE`, filters `source != 'CONNECTOR'`.
  - Connector receives bridge messages only after full initialization.
- **Salesforce Voice Toolkit API**: Subscribes to predefined events (`CALL_STARTED`, `CALL_CONNECTED`, `PAUSE_RECORDING`) and triggers telephony actions from visible page/utility components. Not supported inside `lightning:backgroundUtilityItem` components such as the LMS Bridge.

## References

- [Connect Telephony System to Salesforce](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-connect-telephony-salesforce.html)
- [Use the Demo Connector](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-demo-connector.html)
- [Set Up Single Sign-On](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-sso.html)
- [Develop a Telephony System Login Page](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-telephony-login-page.html)
- [Configure Multiple Connector URLs](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-multiurl.html)
- [Customize Error Messages](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-custom-messages.html)
- [Use the Lightning Message Service Bridge](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-advanced-use-lightning-bridge.html)
- [Use the Salesforce Voice Toolkit API](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-advanced-use-toolkit-api.html)
