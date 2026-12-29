---
type: "Soulsteads Test Case"
title: "MGR-SETUP-12: Upgrade backup remove"
description: "Executable Soulsteads test case MGR-SETUP-12."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-12"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 124
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-11"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of a disposable maintenance fixture"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-12: Upgrade backup remove

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-11](MGR-SETUP-11.md)

**User job:** Maintain suite safely

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Manager

**Role:** Owner of a disposable maintenance fixture

**Severity:** P0

### Preconditions / fixtures

- Exact supported Manager build, selected disposable local enrolled product with known role/config and harmless recipe, verified original artifact and separate backup. Preserve distinction between Manager install receipt and real app readiness.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Backup
2. Upgrade one product
3. Verify recipe
4. Rollback/remove preserving state


### Expected results

1. A readable fixture backup is created without changing the source state.
2. The selected product upgrades through its documented path or reports a supported refusal.
3. The recipe’s actual native operation and existing state are checked after the upgrade.
4. The documented rollback or removal preserves the intended fixture state and reports its outcome.

### Negative / recovery cases

- Preview existing installation and documented maintenance/rollback implications, then operate only on intended fixture after explicit consent. If Manager does not support maintenance for a particular product/build, record truthful limitation and documented owner steps instead of assuming authority. Compare record/credentials and actual recipe after restore.

### Pass criteria

- Version/state preserved
- Audit recorded

### Fail criteria

- Data/key loss risk

### Blocked criteria

- No supported Manager maintenance route, exact installed binary/receipt unknown, unavailable candidate, no verified backup or consent, or compatible runtime cannot start.

### Evidence

- Manager preview, original/new/restored digest and binary path, backup receipt, actual native app recipe and state readback, sanitized audit entries.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Return fixture to agreed version/state via supported route; keep backup; remove only explicitly authorized disposable installation; no real keys or services modified.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
