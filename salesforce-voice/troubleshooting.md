---
type: runbook
summary: Troubleshooting guide and connector debug logging for Salesforce Voice with Partner Telephony.
tags: [salesforce, salesforce-voice, troubleshooting, debugging]
updated: 2026-12-10
---

# Troubleshooting & Connector Logging

Diagnostic steps for common Salesforce Voice with Partner Telephony failures, plus connector log collection.

## 1. Enable & Download Connector Logs

1. In `getCapabilities()` (`CapabilitiesResult`), set `debugEnabled: true`.
2. Log from connector code using `scv-connector-base`:
   ```javascript
   import { log, Constants } from 'scv-connector-base';
   log({ message: "Log this error" }, Constants.LOG_LEVEL.ERROR);
   log({ anyobject: 1 }, Constants.LOG_LEVEL.INFO);
   ```
3. In Omni-Channel **Settings -> Debugging**, click **Download agent debug information** to save the log text file.

## 2. Common Failure Modes

- **Omni-Channel does not show `AgentWork` (or goes blank on incoming call)**:
  - Verify the `CALL_STARTED` payload has no invalid data and the rep is online in an Omni-Channel status mapped to the phone channel.
  - Check `trust.salesforce.com` for Omni-Channel disruptions; refresh the page to reload server-created `AgentWork`.
- **Omni-Channel shows duplicate calls**:
  - Connector is emitting more than one `CALL_STARTED` event for the same call.
- **Connector fails to load / login fails in Omni-Channel**:
  - Confirm org has Salesforce Voice Partner Telephony licenses, the rep has the Partner Telephony permission set, and the rep is added to the Contact Center.
  - Inspect `CallCenter` `adapterUrl` (populated from `ConversationVendorInfo` referenced by the Contact Center XML) and confirm it is reachable.
  - Verify browser microphone permissions are allowed and **CORS** / CSP permits the connector iframe host.
- **Partner Telephony Setup / Contact Center List View node missing in Setup**:
  - Org lacks the Salesforce Voice Partner Telephony license or the feature is not enabled.
- **Phone controls fail (`accept`, `hold`, `transfer`)**:
  - Open browser DevTools console and filter for `[sdk]` and `[connector]` log lines.
  - Enable Salesforce **Debug Mode** for unminified JS.
  - Compare payloads against the **Voice Call Simulator** (`remote.html`).
  - For **Demo Connector Summer '26 and later**, inspect server-side `RemoteStorage` via REST instead of browser `localStorage`:
    ```sh
    curl http://localhost:8080/api/users/{username}/activeCalls
    curl http://localhost:8080/api/users/{username}/agentConfig
    curl http://localhost:8080/api/users/{username}/capabilities
    curl http://localhost:8080/api/users/{username}/callInfo
    ```

## References

- [Salesforce Voice with Partner Telephony Troubleshooting](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-troubleshooting.html)
- [Download Connector Logs](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-connector-logs.html)
- [Use the Demo Connector](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-demo-connector.html)
