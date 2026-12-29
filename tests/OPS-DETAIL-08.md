---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-08: Timezone locale accessibility matrix"
description: "Executable Soulsteads test case OPS-DETAIL-08."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-08"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 171
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["OPS-DETAIL-07"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Forge", "Gateway", "Manager"]
x-soulsteads-role: "Keyboard or assistive-technology user comparing the same fixture event across locales"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-08: Timezone locale accessibility matrix

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-07](OPS-DETAIL-07.md)

**User job:** Serve whole team

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Forge, Gateway, Manager

**Role:** Keyboard or assistive-technology user comparing the same fixture event across locales

**Severity:** P1

### Preconditions / fixtures

- Actual supported product dashboards and fixture schedule/run/approval with explicit UTC timestamp and sample dates; desktop, emulated mobile and physical device as available; ordinary locale modes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record exact fixture UTC/offset timestamp and product build, locale/timezone/device for a known run/issue/decision.
2. Compare displayed time and age across relevant header/detail/list/export surfaces; verify displayed zone or documented convention.
3. Use supported device timezone/locale change in test browser, compare displayed same event with original timestamp; ensure number/date formats readable.
4. Complete one benign primary action using keyboard only, inspect meaningful focus and controls at zoom and narrow viewport.
5. Where available use actual assistive technology to observe role/status announcements; label emulation and untested lanes independently.

### Expected results

1. The baseline evidence identifies one exact event and timestamp with its tested build, device, timezone and locale.
2. Each supported presentation maps to the same event instant with an explicit or documented timezone and understandable freshness.
3. Changing locale or timezone preserves event identity and instant while rendering the date, numbers and labels in the supported readable convention.
4. The keyboard-only fixture operation produces its expected result with meaningful focus and reachable controls at both zoom and narrow width.
5. Actual assistive technology announces the observed role and status where available. Emulated or unavailable lanes have separate evidence labels.

### Negative / recovery cases

- Switch locale and timezone on the same fixture without generating a new event. Verify its stable ID and underlying timestamp, then return to the original locale and confirm both time display and keyboard focus remain usable.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Same underlying event remains identifiable and time convention explicit across locale changes
- Numbers/date and freshness meaningful without source-code knowledge
- Primary action keyboard/zoom usable, with actual device/assistive evidence separately labelled

### Fail criteria

- Ambiguous/wrong timezone or age implies wrong order/status
- Focus/zoom hides required action or simulated lane claimed real assistive proof
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Underlying fixture timestamps, locale/device matrix, comparable screenshots, keyboard/focus and actual assistive observations.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
