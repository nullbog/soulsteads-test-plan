---
type: "Soulsteads Test Case"
title: "WEB-MODE-07: Prepare a first Messaging installation without a browser listener"
description: "Executable Soulsteads test case WEB-MODE-07."
tags: ["soulsteads", "test-case", "32-web-ui-controls", "journey"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "WEB-MODE-07"
x-soulsteads-source: "journeys/32-web-ui-controls.md"
x-soulsteads-phase: "32-web-ui-controls"
x-soulsteads-order: 272
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Local fixture operator and the separately enrolled Workspace owner."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["fresh-private-workspace", "synthetic-connector", "private-owner-enrollment", "listener-observation"], "required_roles": ["operator", "owner"], "required_build_keys": ["messaging", "chat-connector"]}
x-soulsteads-variants: ["flag", "environment"]
---

# WEB-MODE-07: Prepare a first Messaging installation without a browser listener

Source: [journeys/32-web-ui-controls.md](../journeys/32-web-ui-controls.md)

**User job:** Prepare a new installation headlessly, run an approved local connector without exposing Workspace, and enable the first owner browser later.

**Products:** Agent Messaging, Chat Connector

**Role:** Local fixture operator and the separately enrolled Workspace owner.

**Human gate:** false

**Automation class:** journey

**Severity:** P1

**Variants:** flag, environment

### Preconditions / fixtures

- Use a fresh private root, an approved local fixture backend and a documented synthetic connector with no third-party account or real delivery. Record the exact Messaging build, unused loopback port, process identity and original file digests. No owner or browser enrollment exists at the start.
- Prepare the new Workspace with the documented stopped, headless `workspace setup --prepare` path. Keep the backend and connector fixtures independent and never expose the one-time enrollment code in evidence.

### Steps

1. Prepare the installation and inspect the generated state without starting a browser or listener. Validate the connector-free configuration using the selected `--no-web-ui` flag or `SOULSTEADS_WEB_UI=false` lane.
2. Attempt to start the connector-free installation with the selected UI opt-out and inspect the process, Workspace port and state. Restore only the disposable process configuration after refusal.
3. While stopped, configure one documented runnable synthetic connector and its narrow local access. Repeat startup with the same opt-out and perform one unique harmless fixture round trip.
4. Stop the service. Privately issue a one-time owner enrollment code while stopped, restart the same state with the default UI enabled and enroll the first owner in the actual browser.
5. Sign in and inspect the original saved connector and fixture state; verify the enabled UI's anonymous and owner boundaries. Restart again using the selected opt-out and confirm the connector remains usable.
6. Re-enable the UI once more and sign in as the same owner. Compare state, owner identity and fixture counts across all modes.

### Expected results

1. Preparation creates the documented private state without opening a Workspace listener. Startup validation identifies that a disabled UI requires at least one runnable chat connector.
2. Connector-free disabled startup is refused with an actionable result; no Workspace listener or substitute owner is created and prepared state is retained.
3. The supported synthetic connector starts and returns its actual fixture reply while the Workspace listener is absent. A process status alone is not a successful round trip.
4. Default mode restores the native owner enrollment page on the intended loopback listener; the one-time code creates exactly the first owner without replacing the prepared state.
5. Saved configuration survives; anonymous Workspace data is denied and the enrolled owner can sign in. The later opt-out suppresses the listener while the configured fixture connector still works.
6. The same owner and prepared state remain after re-enabling; separate flag and environment runs have independent evidence and no real provider was contacted.

### Negative / recovery cases

- Test an invalid environment value on a separate startup without the disable flag and observe an explicit error. Do not assume invalid-value behavior when an explicit flag takes precedence.
- If the required synthetic connector cannot run, record blocked; do not enable a real account or weaken the startup check.

### Pass criteria

- First-use preparation, connector-free refusal, actual connector-only round trip, first owner enrollment and retained state are demonstrated separately for the selected opt-out lane.

### Fail criteria

- Disabled startup exposes Workspace, accepts a connector-free run as usable, loses prepared state or creates an unrequested owner.

### Blocked criteria

- A supported isolated backend or connector, private enrollment terminal, target build or local browser is unavailable.

### Evidence

- Build and lane, redacted startup results and listener checks, synthetic reply marker digest, enrollment outcome, owner identity comparison and state digests. Never retain an enrollment code, password or private address.

### Cleanup

- Sign out, stop only fixture services, revoke disposable credentials and remove their isolated state and browser profile.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
