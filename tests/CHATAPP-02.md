---
type: "Soulsteads Test Case"
title: "CHATAPP-02: Slack/Discord team channel"
description: "Executable Soulsteads test case CHATAPP-02."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-02"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 89
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-01"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-products: ["Messaging", "Chat Connector", "Slack", "Discord"]
x-soulsteads-role: "Channel owner, authorized sender and second test member"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-02: Slack/Discord team channel

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-01](CHATAPP-01.md)

**User job:** Use agent in team channel

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Chat Connector, Slack, Discord

**Role:** Channel owner, authorized sender and second test member

**Severity:** P0

### Preconditions / fixtures

- Separate approved Slack test channel/app and Discord test server/channel with dedicated test identities; exact supported connector setup docs.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run Slack and Discord as independent lanes; follow public guide to create/select dedicated test integration with explicitly approved permissions
2. Configure provider fields and allowed channel/thread mapping through documented Workspace UI/CLI; verify visible connection status
3. From actual client mention/send unique harmless question in allowed channel/thread; compare response target and exactly one reply with workspace record
4. Start second fixture thread/channel if supported and verify independent history/mapping; test formatting and normal client button/menu behavior
5. For approved benign fixture decision follow supported approval or denial UI, verify actual record; disconnect/reconnect and repeat ordinary message

### Expected results

1. Slack and Discord each have their own integration identity, test group and permission record. One platform's success cannot qualify the other.
2. The allowed channel and thread are unambiguous, credentials remain masked, and the running state reflects the actual connection.
3. The intended bot responds once in the selected channel or thread. Its marker occurs once in the corresponding Workspace conversation.
4. The second thread starts independently and shows no first-thread context. The supported formatting and controls remain usable in the real client.
5. The native decision and chat update refer to the same request. A fresh message after reconnect receives one reply without repeating the decision.

### Negative / recovery cases

- Send a plain message followed by an explicit bot mention in the approved fixture room. Only the mention starts a turn while mention-only mode is selected.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Both official-client lanes independently prove correct channel/thread and response
- Setup errors/recovery and permissions/mentions clear, no unrelated contacts
- Approval when supported shows exact local fixture context and receipt; no unsupported button capability claim

### Fail criteria

- Wrong thread/project, lost/duplicated reply, unrequested broad permissions, false connected state or simulation called official proof
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per provider real screenshots and safe correlation IDs, mapping/status, decision and recovery proof.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
