---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-10: Chat connector setup and actual client first reply"
description: "Executable Soulsteads test case UI-ACCEPT-10."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-10"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 224
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Messaging / Chat Connector: Telegram", "Slack", "Discord", "Mattermost", "Matrix", "WhatsApp where shipped"]
x-soulsteads-role: "Test bot/app owner and separate authorized test user."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-10: Chat connector setup and actual client first reply

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Configure my chat app from the web UI or CLI and receive one real agent reply.

**Products:** Messaging / Chat Connector: Telegram, Slack, Discord, Mattermost, Matrix, WhatsApp where shipped

**Role:** Test bot/app owner and separate authorized test user.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- For each advertised connector, obtain explicit authorization for dedicated test bot/workspace/room and harmless message; source and deployed versions known. Record credentials by label only; no production accounts, broad permissions or public rooms.
- Separate simulator/WebChat, official app real delivery and unsupported/preview lanes. Follow actual setup guide linked from project.

### Steps

1. From Workspace configuration choose each advertised connector, identify required fields and provider setup instructions. Check existing status vs empty/disabled; fill test credentials through intended UI/CLI privately.
2. Save configuration, verify status and whether documented live application or restart is required. If target requires no restart, verify existing service PID/session remains and configuration becomes active. Never claim saved means provider connected.
3. In the official test app, send a unique harmless question in intended private chat/channel/thread; verify correct identity and exactly one reply in same destination with expected transcript.
4. Send long Markdown/code, attachment within documented limits, tool activity/status and normal stop if supported; compare readable rendering, spacing and thread routing with web UI.
5. From fixture authorized user, disconnect/reconnect or rotate test credential through documented flow; verify stale/failed status, repair, and next real reply without unintended session reset.
6. Repeat for Telegram, Slack, Discord, Matrix, Mattermost, WhatsApp only where supported; record unsupported operations, E2EE/platform limits and official client evidence separately.


### Expected results

1. Each advertised connector shows its required fields, provider instructions and actual existing or disabled state; fixture credentials stay private.
2. Saved configuration reports whether restart or live application is needed; connection is not claimed until observed.
3. The official test client receives exactly one reply from the expected identity in the intended private destination and thread.
4. Supported formatting, attachments, status and stop render readably and stay in the intended thread.
5. The documented disconnect or rotation exposes failure/recovery and the next real reply without unintended session loss.
6. Each supported provider has separate official-client evidence and explicit unsupported or E2EE/platform limitations.

### Negative / recovery cases

- Missing token/invalid field or provider connection gives actionable status; no raw secret in UI screenshot or logs. Do not test by sending to unrelated users.
- A connector simulator pass is not real Slack/Discord/Telegram proof, and a saved credential does not establish delivery.

### Pass criteria

- Each supported connector completes authorized official-client round trip, correct identity and thread, exactly one reply; setup help and status truthful.
- Bad configuration and recovery clear; current ability to apply live without restart measured against desired behavior per build.
- Attachment and formatting evidence from actual client; caveats documented.

### Fail criteria

- Never-sent command, silent failure, wrong channel/thread, duplicate delivery, leaked token, false connected state, misleading simulated/native label, or required restart hidden.

### Blocked criteria

- No dedicated test provider account/approval, unsupported connector or service; mark each separately, do not infer from simulator.

### Evidence

- Per-provider build/config screen (redacted), official client message/reply and thread ID, web transcript correlation, before/after status, service PID or restart evidence.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Disconnect only test bot, revoke only fixture credentials with owner authorization, retain redacted evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
