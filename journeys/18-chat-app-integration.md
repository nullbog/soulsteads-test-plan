---
type: "Test Journey"
title: "Chat app integration"
description: "Soulsteads test plan concept: Chat app integration."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/18-chat-app-integration.md"
---

# Chat app integration

## CHATAPP-01: Telegram flagship setup

**User job:** Chat with coding agent from Telegram

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Dedicated approved Telegram test bot and private allowed fixture user, actual Messaging published/source build and harmless backend.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Telegram setup guidance and choose test connector in actual Workspace UI or CLI; record required fields and allowlist semantics
2. Provide fixture credentials privately through supported flow; verify save vs live connected status and real restart requirement
3. From official Telegram client send unique harmless question; observe exactly one reply to same private conversation and correlated web transcript
4. Send a supported small fixture attachment and long formatted reply; inspect actual client spacing/formatting and visible tool status where enabled
5. Use documented stop or explicit benign local approval fixture when supported, verify outcome; reconnect or refresh and send another harmless message

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Actual official app first reply correlates to test user/thread, not simulator
- Configuration status, required fields and connection/recovery understandable and secrets hidden
- Supported stop/attachment/format capability observed and unsupported actions explicit

### Fail criteria

- Saved credential claimed connected without reply, wrong target, duplicate or lost delivery, token exposed or silent config refusal
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Actual Telegram capture redacted, correlation IDs, config/status transitions and second reply.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHATAPP-02: Slack/Discord team channel

**User job:** Use agent in team channel

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Separate approved Slack test channel/app and Discord test server/channel with dedicated test identities; exact supported connector setup docs.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run Slack and Discord as independent lanes; follow public guide to create/select dedicated test integration with explicitly approved permissions
2. Configure provider fields and allowed channel/thread mapping through documented Workspace UI/CLI; verify visible connection status
3. From actual client mention/send unique harmless question in allowed channel/thread; compare response target and exactly one reply with workspace record
4. Start second fixture thread/channel if supported and verify independent history/mapping; test formatting and normal client button/menu behavior
5. For approved benign fixture decision follow supported approval or denial UI, verify actual record; disconnect/reconnect and repeat ordinary message

### Negative / recovery cases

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

## CHATAPP-03: Matrix/Mattermost self-hosted

**User job:** Use self-hosted chat safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Dedicated test Matrix homeserver/room and Mattermost test team/channel, supported connector builds and documented account mode; no production rooms.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run Matrix and Mattermost independently; inspect official setup guide and visible supported connection fields
2. Configure approved test identities, homeserver/team and room mapping; record encryption/feature limitations without changing security settings
3. Send unique harmless message in official client and compare same-room response with workspace transcript
4. Exercise supported Markdown/tool status/attachment formatting and check long content wrap; compare actual client to WebChat fixture lane separately
5. Disconnect only test connector or fixture backend, observe failure guidance, restore and confirm new ordinary reply; record unsupported encryption/delivery modes

### Negative / recovery cases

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

## CHATAPP-04: Chat approval and escalation

**User job:** Decide from chat without losing audit

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Authorized dedicated chat client and actual local Gateway mock fixture, harmless pending decision with exact synthetic destination; no real external action.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. From official client request benign task requiring preapproved synthetic decision in local fixture; capture pending context and object ID
2. Open prompt/menu or link to native decision view, inspect exact action, fixture destination, expiry and role
3. Cancel or deny a fixture request, verify no effect and denial visible in chat/native record
4. For separate fixture request explicitly approve only declared harmless operation, confirm one expected local result and correct chat update
5. Open durable native audit or Workboard reference by exact ID, compare decision/result; repeat mobile where available

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Chat decision references precise benign fixture object/action and current actor
- Cancel/deny no effect; approved fixture has one observed result
- Native audit and chat state agree; expired/unsupported chat path explained

### Fail criteria

- Ambiguous approval or wrong actor, unapproved effect, duplicate operation, lost correlation or secret shown
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Prompt and deny/approved records, fixture local receipt count, native audit ID and actual client capture.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHATAPP-05: Chat failure recovery

**User job:** Recover from disconnect/tool failure

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual supported connector, ordinary private test conversation, unique fixture prompt and controllable local test backend; no production credential rotation.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Send baseline harmless message and record exactly one reply and transcript ID
2. Stop/disconnect only test backend or approved connector fixture; send another unique harmless message
3. Observe visible status/reason and whether queued, failed or retryable; never infer delivery from client sent indicator
4. Restore fixture and use documented retry/resume or cancel; compare whether original message is completed or explicitly not delivered
5. Send new unique question; verify one correct reply, no duplicate replay and original transcript preserved

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Connection and backend failure distinction clear, user knows actual retry/cancel behavior
- Recovery restores actual first reply and prior transcript
- Duplicate, unknown or undelivered state remains visible rather than silently dropped

### Fail criteria

- Endless waiting, phantom response, duplicate replay or wrong channel after reconnect
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Baseline/outage/recovery official-client and web status, correlation IDs and exact receipt counts.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
