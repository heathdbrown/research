---
type: runbook
summary: Step-by-step setup for Dev Hub, scratch orgs, 2GP managed packages, Quick Start, certificates, and production orgs.
tags: [salesforce, salesforce-voice, sfdx, 2gp, setup]
updated: 2026-12-10
---

# Package & Org Setup (2GP, Quick Start & Production)

Prerequisites: Salesforce CLI (`sf`), Git, Node.js/npm, OpenSSL, and orgs with **Salesforce Voice Partner Telephony** licenses.

## 1. Scratch Orgs (Recommended for Package Development)

In `config/project-scratch-def.json`, enable Partner Telephony by adding `ServiceCloudVoicePartnerTelephony` under `features` with a quantity between `1` and `50`.

## 2. Dev Hub & Namespace Orgs (2GP Managed Package)

1. **Dev Hub Org**: Create a Developer Edition org -> enable Lightning Experience -> Setup -> **Dev Hub** -> **Enable** (irreversible) -> enable **Unlocked Packages and Second-Generation Managed Packages**.
2. **Namespace Org**: Create a separate Developer Edition org -> enable Lightning Experience -> create a disposable namespace (cannot be changed or reused once associated) -> register it in Dev Hub via **Namespace Registry** -> set `"namespace"` in `sfdx-project.json`.
3. **External Client App (ECA)** (recommended over Connected App as of Spring '26): In Dev Hub, create a local ECA for OAuth, retrieve **Consumer Key** and **Secret** from **External Client App Manager -> Settings -> OAuth Settings**, and authenticate:
   ```sh
   sf org login web --set-default-dev-hub --alias <HUB_ORG_ALIAS> --client-id <CLIENT_ID> --instance-url https://login.salesforce.com
   ```

## 3. SFDX Project & `ConversationVendorInfo`

1. Clone `https://github.com/salesforce/scv-partner-telephony-quickstart` (`git clone --recurse-submodules ...`) and ensure `sf update` is current and `sfdx-project.json` uses API version `53.0` or later (earlier versions fail on `ConversationVendorInfo`).
2. Replace `REPLACE_WITH_NAMESPACE_NAME` across the project with your namespace.
3. Configure `force-app/main/default/ConversationVendorInformation/*.ConversationVendorInformation-meta.xml`:
   - `vendorType`: `ServiceCloudVoicePartner`
   - `developerName`: must match filename; `masterLabel`: display name shown in Contact Center setup
   - `connectorUrl`: external HTTPS URL or `/apex/<namespace>__<vfPageName>`
   - `customLoginUrl`: telephony login iframe URL (when not using headless SSO)
   - `bridgeComponent`: `<package-namespace>:<lmsBridgeName>` (e.g., `ns:lwcBridge` or `ns:AuraBridge`)
   - `customConfig` / `customIconId` (SVG static resource) / `namedCredential` / `integrationClass`
   - Capability flags (most require `namedCredentialSupported = true`): `namedCredentialSupported`, `keyProvisioningSupported`, `agentSSOSupported`, `userSyncingSupported`, `partnerContactCenterListSupported`, `partnerTransferDestinationsSupported`, `einsteinConversationInsightsSupported`.
   - Note: `clientAuthMode`, `serverAuthMode`, and `integrationClassName` are deprecated in API v53.0+.
4. Optionally include `ServiceCloudVoiceSettings`, `OmniChannelSettings`, and `MyDomainSettings` metadata so subscriber orgs inherit them.

## 4. Build, Promote & Install the Package

```sh
# Create 2GP managed package
sf package create --name "<Package Name>" --path force-app --package-type Managed --error-notification-username <Dev Hub Username>

# Create beta version
sf package version create --package "<Package Name>" --code-coverage --installation-key-bypass --wait 20

# Promote to released (requires "Promote a package version to released" perm in Dev Hub; one-time per version)
sf package version promote --package "<Package>@<Version>"
sf package version report --package "<Package>@<Version>"

# Test in scratch org & install
sf org create scratch --definition-file config/project-scratch-def.json --target-org <Dev Hub Username>
sf package install --package "<Package>@<Version>" --target-org <Target Org Username>
```

## 5. Generate Unique Per-Org Self-Signed Certificate (OpenSSL)

> **Security rule**: Generate a unique key pair **per org installation**. Sharing a key pair lets the private key holder call Salesforce Voice APIs for any org sharing that public key. Subscriber orgs can also rotate keys on demand.

```sh
mkdir certificates && cd certificates
openssl genrsa -des3 -passout pass:<your_password> -out server.pass.key 2048
openssl rsa -passin pass:<your_password> -in server.pass.key -out server.key
rm server.pass.key
openssl req -new -key server.key -out server.csr
openssl x509 -req -sha256 -days 365 -in server.csr -signkey server.key -out server.crt
```

`server.crt` goes into `reqTelephonyIntegrationCertificate` during Contact Center setup; `server.key` signs JWTs on the telephony server.

## 6. Quick Start Partner Telephony Package

Install `quick-start-partner-telephony` (`04tB00000007T1S`) to auto-enable My Domain, Omni-Channel, and external Salesforce Voice:

- `reqVendorInfoApiName = quickStartPT__quickStartPartnerTelephony` — uses `lwcBridge` and expects local connector at `https://127.0.0.1:8080`.
- `reqVendorInfoApiName = quickStartPT__quickStartPTVFConnector` — uses `AuraMessageBridge` and packaged Visualforce connector, with a local SCRT server on `http://127.0.0.1:3030/` (must enable `cors` in `server.js`).

## 7. Production Org & Permission Sets

1. **Assign permissions**:
   - **Salesforce Voice Contact Center Admin for External Telephony Provider**
   - **Salesforce Voice Contact Center Agent for External Telephony Provider** (plus auto-generated **Partner Telephony Permission Set** containing **Available for Voice** presence status)
   - Optional recording permissions: **View Call Recording**, **Control Call Recording**.
2. **Lightning Console App**: **App Manager -> New Lightning App** -> Console navigation -> add **Omni-Channel** to the Utility Bar -> add **Voice Calls** navigation item.
3. **Create Contact Center** (Partner Telephony Setup wizard or XML import):
   - Wizard runs: select vendor -> enter display/internal name -> optional `customConfig` layout -> optional `NamedCredential` (`PartnerConnector.connect`), SSO (`PartnerSSO`), and partner contact center selector (`partnerContactCenterListSupported`). Note: the wizard does not prompt for the public key, so update the Contact Center details afterward (unless using automated key provisioning).
   - XML import limits: max **500 sections** per XML and **1,000 items** per section. Required sections: `reqGeneralInfo` (`reqDisplayName`, `reqInternalName`, `reqVendorInfoApiName`) and `reqHvcc` (`reqTelephonyIntegrationCertificate`, `reqLongDistPrefix`). Additional custom sections must use names other than `reqGeneralInfo` / `reqHvcc`.

## References

- [Publish Partner Telephony Package](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-setup-publish-telephony-package.html)
- [Create a Salesforce DX Project](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-sfdx-project.html)
- [Create and Deploy Your Package](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-deploy-package.html)
- [Generate a Self-Signed Certificate with OpenSSL](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-generate-certificate.html)
- [Get Started with the Quick Start Partner Telephony Package](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-quick-start-package.html)
- [Set Up Salesforce Voice with Partner Telephony in Your Org](https://developer.salesforce.com/docs/service/voice-pt-dev-guide/guide/voice-pt-setup-svc-org.html)
