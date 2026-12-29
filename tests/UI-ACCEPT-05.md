---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-05: Private native app handoff over the tailnet"
description: "Executable Soulsteads test case UI-ACCEPT-05."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-05"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 219
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Manager", "Messaging", "Workboard", "Skillstore", "Forge", "Gateway", "Router", "Computer"]
x-soulsteads-role: "Authorized test owner using workstation and phone."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["private-ssh", "private-https"], "required_receipts": ["manager-private-route", "registered-native-services"], "required_roles": ["owner"], "physical_phone_required": false, "required_build_keys": ["manager"], "min_builds": 2}
---

# UI-ACCEPT-05: Private native app handoff over the tailnet

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Open each enrolled dashboard from Manager on a remote device and understand its separate sign-in.

**Products:** Manager, Messaging, Workboard, Skillstore, Forge, Gateway, Router, Computer

**Role:** Authorized test owner using workstation and phone.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Each relevant native service is independently working locally; Manager test inventory has the exact registered resource URL. Test private access only using each product’s documented origin/tunnel mode, and use separate service mappings; no public forwarding.
- Baseline separately records local loopback, SSH-tunnel, actual private HTTPS Serve and physical-device coverage.

- Dispatch readiness: a reviewed case-specific fixture preflight and matching passed `manager-private-route` and `registered-native-services` receipts from the actual selected app/Manager, authorized owner, exact build, private route and device lane are required. A separately qualified fixture may supply these receipts; local-only results do not qualify private access. Do not require an unrelated optional app or physical-phone lane to proceed with a remote desktop lane.

### Steps

1. Open Manager remotely and select a registered app; read intended host, app name, role and its status. Open its visible launch target.
2. Confirm the remote URL targets the server’s actual service, not the phone’s own 127.0.0.1. If the product documents only loopback access, test its supported tunnel route; record no private HTTPS support as target gap.
3. On each real UI, use its documented native login or explicit authorized Vault launch when supported; confirm same registered test object. Do not assume Manager owner credentials work in native apps.
4. Reload, open in separate tab and sign out of native app; verify app-session and Manager-session boundaries, origin and identity are understandable.
5. Pause one disposable native service and refresh Manager; confirm stale/unavailable state and repair path, no misleading green. Restore it and confirm same object.
6. Repeat for actual phone; specifically test Messaging composer streaming, Workboard issue, Router status, Forge run detail, Skillstore search, Gateway status and Computer viewer if supported.


### Expected results

1. Manager identifies the selected app, host, role, status and launch target.
2. The remote URL reaches the server-side service through a supported route; absent private HTTPS support is recorded as a gap.
3. Each native UI authenticates by its documented method and opens the registered fixture identity.
4. Reload, separate tab and native sign-out show understandable app and Manager session boundaries.
5. The stopped fixture becomes stale or unavailable; restoration returns the same registered object.
6. Actual phone evidence records the supported native operations for each listed product separately.

### Negative / recovery cases

- Denied or unavailable native app should not silently reuse another app’s identity; browser navigation only with disposable test roles.
- For unsupported private HTTPS origin, keep local/tunnel lane evidence and mark requested remote route fail/blocked separately.

### Pass criteria

- Every supported app has working authorized remote route, correct target/identity, native sign-in and actual first-use screen.
- Unavailable app and expired session communicate next action; independent services and persisted state survive recovery.
- Unsupported transports or app integrations clearly marked, not counted as pass.

### Fail criteria

- Dead localhost link on remote device, false green, mixed content or invalid-origin loop, mistaken SSO, private data shown after logout, or a diagram/mock counted as working.

### Blocked criteria

- Missing product runtime, authorized remote test device/proxy, real viewer or permitted app credential.

### Evidence

- App-by-app remote access matrix, target alias, local vs remote actual screenshot, role, auth mode, error/recovery screenshot and signed-out reload.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Stop only temporary mappings and disposable app sessions; preserve test records until review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
