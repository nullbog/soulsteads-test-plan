---
type: "Soulsteads Test Case"
title: "CHATAPP-03: Matrix/Mattermost self-hosted"
description: "Executable Soulsteads test case CHATAPP-03."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-03"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 90
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-02"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-products: ["Messaging", "Chat Connector", "Matrix", "Mattermost"]
x-soulsteads-role: "Homeserver administrator and approved room member"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-03: Matrix/Mattermost self-hosted

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-02](CHATAPP-02.md)

**User job:** Use self-hosted chat safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Chat Connector, Matrix, Mattermost

**Role:** Homeserver administrator and approved room member

**Severity:** P0

### Preconditions / fixtures

- Dedicated test Matrix homeserver/room and Mattermost test team/channel, supported connector builds and documented account mode; no production rooms.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run Matrix and Mattermost independently; inspect official setup guide and visible supported connection fields
2. Configure approved test identities, homeserver/team and room mapping; record encryption/feature limitations without changing security settings
3. Send unique harmless message in official client and compare same-room response with workspace transcript
4. Exercise supported Markdown/tool status/attachment formatting and check long content wrap; compare actual client to WebChat fixture lane separately
5. Disconnect only test connector or fixture backend, observe failure guidance, restore and confirm new ordinary reply; record unsupported encryption/delivery modes

### Expected results

1. Each provider exposes the relevant server address, account, credential and room or channel settings for its own deployment.
2. The saved target belongs to the chosen server or team. The operator can identify encryption and delivery limitations before sending.
3. The originating room receives exactly one reply containing its marker. The matching transcript names that same provider and target.
4. Text remains readable and supported artifacts and statuses are visible in the official client. Synthetic WebChat observations have a separate result.
5. The interruption is visible, recovery produces one fresh reply and no earlier message is repeated. Unsupported modes remain explicitly listed.

### Negative / recovery cases

- Choose an unavailable fixture room before selecting the valid room. The first attempt reports its scope problem and no message is delivered to another room.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Each official-client lane proves one real round trip with correct room/account
- E2EE/unsupported capabilities labeled accurately; no weakening security
- Failure/reconnect preserves intended mapping and no duplicate reply

### Fail criteria

- Wrong room/identity, false connected, unsupported E2EE claimed working, formatting unusable or secrets in evidence
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Client/version and mode, config/status redacted, official message/thread IDs and recovery screenshot.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
