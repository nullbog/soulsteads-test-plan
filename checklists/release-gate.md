---
type: "Test Checklist"
title: "Release gate"
description: "Soulsteads test plan concept: Release gate."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/release-gate.md"
---

# Release gate

Must pass: WEB-01, WEB-02, START-01, ID-01, ID-02, MSG-01, BOARD-03, SKILL-02, FORGE-01, GATE-02, MGR-02, MGR-03, JOURNEY-01, JOURNEY-05, A11Y-01, MOB-01, SEC-01.

For claimed UI-first onboarding, also require the applicable P0 cases in [journey 29](../journeys/29-ui-first-acceptance.md), including actual published curl installation (01–02), product auth (03), authorized private Tailscale/remote access (04–05 when advertised/requested), Manager setup (06–08), real Messaging/chat delivery (09–10), reviewed Workboard (11), benign Gateway decisions (15), Computer handoff if advertised (16), complete team job (18), mobile/keyboard (19), and productive autonomy (21). A missing prerequisite blocks the corresponding claim; desired source-only functionality cannot make a published-release lane pass. Require each applicable P1 product workflow before claiming complete suite acceptance; explicitly record any unshipped feature as a target gap.

For any claim about [provider delivery or native chats](../journeys/30-chat-routing-and-settings.md), [container operation](../journeys/31-container-installation.md), [browser controls](../journeys/32-web-ui-controls.md) or [local model workflows](../journeys/33-harness-workflows.md), attach the matching case and variant records. Identify the exact distribution tested. Treat a source-built image, a published image and a binary installer as independent evidence. A protocol fixture cannot establish account delivery.

Release fails if setup generates rejected config, approval target is ambiguous, first team job requires source knowledge, website/live disagree, sign-in recovery is missing, primary action is hidden, reload/restart loses work without warning, timestamps make fresh state look stale, mobile primary flow overflows, or observer/outsider can mutate/see private state.

## Pass criteria

- Every required checklist item is checked with evidence linked.
- Any unchecked item is explicitly marked blocked with owner and next step.
- No P0/P1 failure is hidden by a partial pass.

## Fail criteria

- A required item is unchecked without blocked reason.
- Evidence is missing, stale, or from a different build/baseline.
- A known failure is marked pass without retest evidence.

## Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
