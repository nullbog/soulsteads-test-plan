---
type: "Soulsteads Test Case"
title: "MSG-DISCORD-01: Import Discord native command bindings from ordinary owner settings"
description: "Executable Soulsteads test case MSG-DISCORD-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-DISCORD-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 293
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Enrolled Workspace owner and independent access reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["enrolled-owner-browser", "connector-revision-and-legacy-access", "scoped-binding-import-fixture", "synthetic-discord-gateway"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "browser"]}
x-soulsteads-variants: ["local"]
---

# MSG-DISCORD-01: Import Discord native command bindings from ordinary owner settings

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Configure the exact Discord application, guild and command IDs from an already enrolled Workspace.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled Workspace owner and independent access reviewer.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** local

### Preconditions / fixtures

- Use a disposable Messaging service with configuration writes enabled, an enrolled owner, a separate legacy access-key context, an existing Discord connector, an exact channel/thread allowlist and two browser tabs. Prepare a synthetic Discord gateway and valid, duplicate, mismatched and malformed binding imports.
- Record current config digest, connector revision, private channel policy and restart status. Preserve an unrelated connector in the same fixture so changes can be compared.

### Steps

1. Run `node tests/fixtures/browser-discord-bindings.mjs MESSAGING_BINARY ACP_FIXTURE` from the Messaging checkout with the documented Chromium and Playwright setup. Independently enter ordinary **Configuration → Configure Discord → Advanced** as the owner without re-enrollment.
2. Import the reviewed Discord bindings for one application and guild. Inspect the preview and save in the ordinary connector panel. Read back the selected IDs and the unchanged allowed channels and unrelated connector.
3. Attempt a malformed or ambiguous import, duplicate IDs, mismatched application or guild fields, and a save from a stale tab. Independently attempt the change through the legacy access-key context.
4. Restart the disposable service as required for connector configuration. Send one provisioned synthetic interaction with exact application/guild/command/channel IDs. Repeat with a different ID and with an excluded physical thread.
5. Check the saved state after reinstalling the disposable fixture or reopening the settings, and verify the normal addressed text path still works.

### Expected results

1. The fixture completes through the normal owner browser, and the binding import is an ordinary advanced connector setting. A separate legacy session does not obtain owner privileges.
2. The valid import changes only the reviewed binding fields. The channel allowlist, other backend settings and credentials stay unchanged. Saving does not register commands with Discord or start inference.
3. Invalid imports and stale or unauthorized saves are rejected without a partial binding update. The legacy write is forbidden and the approved config digest remains current.
4. Only the exact permitted synthetic registration reaches its native action. A wrong guild, application, command or disallowed physical thread cannot open a picker or mutate a session. This establishes replay behavior separately from browser persistence.
5. The saved binding survives restart and remains editable in ordinary settings. The text-control path remains available with its original access policy.

### Negative / recovery cases

- A thread ID must match its physical channel binding. A parent channel cannot substitute. Test a different owner revision and an unregistered or global command against the synthetic gateway.

### Pass criteria

- Ordinary owner settings persist only the reviewed binding, enforce authorization and render a usable native action from an exact synthetic registration.

### Fail criteria

- Import partially changes the wrong connector or allowlist, an unauthorized or stale user saves, or an exact scope check is missing.

### Blocked criteria

- The owner fixture, editable connector panel, Chromium, opted-in route or synthetic gateway is absent.

### Evidence

- Browser build, fixture revision, masked before/after fields and code/state outcomes, restart observation, provider replay counters and unchanged private grant fields.

### Cleanup

- Close both browser contexts and remove the isolated workspaces, mock gateway state and local binding file.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
