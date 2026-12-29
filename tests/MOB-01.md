---
type: "Soulsteads Test Case"
title: "MOB-01: Mobile primary flows"
description: "Executable Soulsteads test case MOB-01."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MOB-01"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 42
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOURNEY-05"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["All browser products"]
x-soulsteads-role: "Signed-in owner on a narrow phone viewport"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MOB-01: Mobile primary flows

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-05](JOURNEY-05.md)

**User job:** Complete primary decisions from a phone.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All browser products

**Role:** Signed-in owner on a narrow phone viewport

**Severity:** P1

### Preconditions / fixtures

- Actual signed-in test dashboards and harmless fixture task, emulated 390x844 plus 411x814 folded/749x654 unfolded and physical phone if approved.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open actual login and primary dashboard at each viewport; record controls/overflow and identity
2. Complete Messaging send/picker/stop; Workboard review; Manager first setup/status using supported test operations
3. Complete supported compact Router alias/status, Skillstore review/search, Forge run detail, Gateway benign decision and Computer viewer if available
4. Open/cancel dialogs; activate keyboard, observe composer/primary buttons remain usable; rotate/resize and confirm documented state retention
5. Repeat representative action on physical phone and distinguish device evidence; use private authorized route if remote
6. Review each actual outcome and any unsupported deep-configuration path as explicit limitation

### Expected results

1. The user can identify the active account, reach sign-in and see the primary action at each width without horizontal scrolling.
2. The selected chat receives one turn and shows its stop state. The review decision persists and Manager displays the intended local resource.
3. Each supported view displays the selected object's identity and outcome. Unavailable viewer or role fixtures have independent blocked entries.
4. Cancel returns to the original state. The on-screen keyboard leaves the focused field and submit action reachable, and rotation preserves the documented draft or selection.
5. The physical-device entry identifies the route and device and contains a completed action verified after refresh. Emulation has a separate record.
6. Each product has a result for the primary task and a separate list of unsupported or desktop-only operations.

### Negative / recovery cases

- Open the keyboard while editing the longest field, then dismiss it. The draft remains intact and the primary action becomes reachable without a reload.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Primary supported actions and dialogs usable without horizontal page overflow
- Keyboard/fold/resize does not hide action or silently lose work; state verified
- Physical and emulated results separate, unsupported feature lanes explicit

### Fail criteria

- Menu/keyboard hides composer or controls; scrolling prevents decision
- Actual UI unavailable yet passed using screenshot or desktop emulation claimed physical
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per app viewport/device/browser/DPR, before/during/after screenshots and real action/object result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
