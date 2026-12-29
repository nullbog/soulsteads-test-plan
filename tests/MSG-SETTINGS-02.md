---
type: "Soulsteads Test Case"
title: "MSG-SETTINGS-02: Add the first native Harness after choosing another backend"
description: "Executable Soulsteads test case MSG-SETTINGS-02."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-SETTINGS-02"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 244
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness"]
x-soulsteads-role: "Enrolled owner of one temporary Workspace with an independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["working-original-client", "private-workspace", "approved-local-endpoint", "trusted-native-launcher"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging", "harness"], "variant_build": true}
x-soulsteads-variants: ["pi", "opencode", "codex", "claude"]
---

# MSG-SETTINGS-02: Add the first native Harness after choosing another backend

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Connect a native model from normal Configuration after starting on an installed client.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner of one temporary Workspace with an independent evidence reviewer.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** pi, opencode, codex, claude

### Preconditions / fixtures

- Use a single-agent standalone installation created with the selected initial client. Confirm a completed original conversation, a saved default and a trusted native Harness launcher.
- Use an explicit host-approved `HARNESS_BASE_URL`, a disposable compatible protocol fixture and a separate negative fixture with no approved endpoint.
- For the packaged Pi path, run `node tests/fixtures/browser-container-workspace.mjs ENGINE IMAGE --enroll-native` in the Messaging checkout against the current bundled image. Keep the Pi and native fixture request counts separate.

### Steps

1. Sign in from an ordinary chat and review the active backend, original transcript, menu and saved directory. Open the native Harness setup card in Configuration.
2. Review model ID, protocol and key choices, enter a disposable credential if required and cancel. Reopen the card.
3. Select the model again, confirm the reviewed scope and choose **Save Native Harness profile**. Inspect the original chat before restarting.
4. Restart and open Backend choices. Explicitly select the native option for a new chat and submit one harmless message.
5. Reopen the original conversation history and inspect Configuration from the already enrolled account.

### Expected results

1. The selected client remains active. **Add Native Harness** is reachable on an eligible installation and displays the approved destination.
2. No key is redisplayed. The original client, defaults, manifest and prompt count are unchanged.
3. A separate native profile is staged. The existing agent directory, default, connector settings, client credentials and original conversation remain intact. No model is contacted by the save.
4. A new conversation is bound to Soulsteads Agent Harness. One fixture request names the reviewed model and produces one completed reply.
5. The previous transcript remains readable with its original backend identity. There is no second onboarding or owner reset.

### Negative / recovery cases

- Repeat without the approved endpoint or with a replaced launcher. Review must be renewed before a profile can be created.
- Check an existing native profile, a linked Home and an integration-key session. None can be replaced by this first-profile flow.

### Pass criteria

- A first native profile is added only after owner confirmation, with a new chat on explicit selection and existing state preserved.

### Fail criteria

- The owner cannot add a supported launcher from ordinary Configuration, the client is silently replaced or any previous user history is lost.

### Blocked criteria

- The selected client or host-approved native launcher cannot run in the disposable fixture.

### Evidence

- Initial backend and selected native model, profile and conversation digests, masked review and restart screenshots, prompt counts and retained original history.

### Cleanup

- Close the temporary sessions. Stop the model fixture and remove the test profiles and credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
