---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-09: Messaging web chat, command picker and continuity"
description: "Executable Soulsteads test case UI-ACCEPT-09."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-09"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 223
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Messaging", "Harness and/or supported Hermes/OpenClaw", "Model Router where configured"]
x-soulsteads-role: "Single owner; desktop and mobile."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-09: Messaging web chat, command picker and continuity

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Talk to a real supported backend and switch model/backend without losing the conversation.

**Products:** Messaging, Harness and/or supported Hermes/OpenClaw, Model Router where configured

**Role:** Single owner; desktop and mobile.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual Private Workspace at exact release or dev/source SHA, approved disposable backend with harmless deterministic reply, distinct available model/backend labels where supported, fixture folder with README and harmless report file.
- Use normal UI and real service; no fake transcript. Local loopback model fixture is functional UI proof, live model quality separate.

### Steps

1. Sign in and capture empty chat; identify selected backend/model/workspace and composer. Send a unique harmless question; observe pending, tool activity (if enabled), final reply and cleared waiting state.
2. Type `/model`, select a visible option from picker with mouse, keyboard and mobile tap; verify visible committed change or clear confirmation and first subsequent request uses chosen available model. Do not treat a highlighted menu as executed.
3. Repeat `/backend` on disposable supported alternate, observe required new-chat confirmation; cancel once and verify original chat/backend remains; then confirm and verify correct new session and reply.
4. Send a bounded long fixture job, watch progress/allowed tool previews, use the UI stop control, observe stopped state and send another harmless turn. Ensure no duplicate submission and retained transcript.
5. Reload, switch tab and restart service per test fixture; confirm previous transcript/session according to documented contract and no stale waiting state.
6. Repeat at desktop, 411x814 folded and 749x654 unfolded emulation and actual phone IME; capture keyboard open, menu selection, streaming and send.


### Expected results

1. The empty chat identifies available session context; the unique request reaches a final reply and clears waiting.
2. The selected model is visibly committed or requires explicit confirmation, and the next request uses the supported selection.
3. Cancel retains the original chat/backend; confirmation creates the documented new session and yields a real reply.
4. The bounded job shows its supported progress and stops without duplicate submission; a later turn works with transcript retained.
5. Reload, tab switch and restart follow the documented transcript/session contract without a stale waiting indicator.
6. Desktop, both emulated sizes and the actual phone capture usable IME, picker, streaming and send behavior separately.

### Negative / recovery cases

- Unavailable backend or model shows actionable reason and preserves prior session; tool arguments are not expected unless privacy setting explicitly allows them.
- Source dev behavior is not released v0.7.0 behavior; record UI dispatch and actual provider/session result separately.

### Pass criteria

- Real first reply and stop/recovery; `/model` and `/backend` actions either commit or display documented confirmation/error, not silent no-op.
- Correct identity, transcript continuity, no duplicate messages or phantom tool results, privacy defaults retained.
- Composer/picker usable at each tested viewport with physical result separately labeled.

### Fail criteria

- Selection not sent, misleading model/backend label, stale busy state, lost conversation, duplicated replies, hidden composer, or private arguments visible contrary to settings.

### Blocked criteria

- Unavailable compatible backend/model or only mocked service; actual device unavailable means physical lane blocked.

### Evidence

- Exact Messaging/ref/backend, transcript IDs, before/after selector and actual reply, sanitized tool/status evidence, stop and reload screenshots, physical device/viewport.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Close disposable workspace, stop only its fixture backend, retain redacted transcripts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
