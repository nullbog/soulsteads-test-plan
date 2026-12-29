---
type: "Soulsteads Test Case"
title: "FORGE-03: Operator surfaces"
description: "Executable Soulsteads test case FORGE-03."
tags: ["soulsteads", "test-case", "06-scheduled-readiness", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FORGE-03"
x-soulsteads-source: "journeys/06-scheduled-readiness.md"
x-soulsteads-phase: "06-scheduled-readiness"
x-soulsteads-order: 26
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["FORGE-02"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Forge"]
x-soulsteads-role: "Forge operator reviewing fixture configuration and workflow state"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FORGE-03: Operator surfaces

Source: [journeys/06-scheduled-readiness.md](../journeys/06-scheduled-readiness.md)

Depends on: [FORGE-02](FORGE-02.md)

**User job:** Configure providers/runners/plugins/settings safely.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Forge

**Role:** Forge operator reviewing fixture configuration and workflow state

**Severity:** P1

### Preconditions / fixtures

- Actual Forge using dedicated disposable PostgreSQL and no external model; exact release/source, fixture runner/provider or documented no-model examples.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Sign in and navigate Agents, Queues, Approvals, Operations, Skills, Providers, Settings, Transfer and Plugins only where present; record absent/disabled surfaces
2. Inspect empty and populated operator views; identify advanced controls versus ordinary workflow task guidance
3. Find supported provider/runner/plugin configuration via visible navigation; check labels, examples and validation before save
4. Enter harmless invalid fixture input, observe meaningful field guidance; cancel and compare original config
5. If supported and explicitly authorized, save a benign local fixture config and verify receipt/selected status; use test run to verify resulting behavior
6. Return to workflow view and confirm settings mutation is not represented as completed workflow

### Expected results

1. The operator inventory records the exact tabs present and distinguishes unavailable surfaces from pages reached successfully.
2. Empty views offer relevant first setup actions, while populated views identify actual configured objects and distinguish advanced controls from ordinary workflow work.
3. The supported configuration location is reachable through visible navigation and labels each required prerequisite before save.
4. The invalid value is identified by field, and cancel returns to the baseline configuration with the previous values intact.
5. The approved fixture configuration returns a saved confirmation with its selection. A separate local test run corroborates behavior.
6. The workflow page continues to identify the actual run outcome and reports configuration activity separately.

### Negative / recovery cases

- Enter an unsupported fixture provider value and cancel after the field error. Reopening the view shows the saved provider choice, and the workflow history contains no new run.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Advanced surfaces labeled and grouped/searchable as supported
- Field validation/error/allowed prerequisites understandable, cancel preserves config
- Actual configured status and real test workflow result distinguished

### Fail criteria

- Long undifferentiated settings list, duplicate action labels or opaque raw field
- Unsupported plugin install falsely offered; save mutates unselected fixture or exposes credentials
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- View/navigation matrix, blank/invalid form, cancel and approved local receipt, real workflow result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
