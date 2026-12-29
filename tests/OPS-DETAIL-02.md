---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-02: Backup restore drill"
description: "Executable Soulsteads test case OPS-DETAIL-02."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-02"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 165
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["OPS-DETAIL-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Forge", "Skillstore", "Agent Home", "Gateway", "Manager"]
x-soulsteads-role: "Backup operator restoring an isolated snapshot and exercising restored apps"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-02: Backup restore drill

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-01](OPS-DETAIL-01.md)

**User job:** Recover team state

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Forge, Skillstore, Agent Home, Gateway, Manager

**Role:** Backup operator restoring an isolated snapshot and exercising restored apps

**Severity:** P0

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Backup all products
2. Delete disposable state
3. Restore
4. Run smoke jobs

### Expected results

1. Each supported product backup returns an artifact or receipt whose identity, schema or version and expected scope can be checked.
2. The explicit fixture cleanup removes only the selected disposable data, with the protected backups still readable.
3. Restoring from the recorded artifacts recovers the intended service identities, fixture records and associated evidence.
4. The restored products complete their selected smoke jobs and the resulting fixture state matches the baseline data it should have retained.

### Negative / recovery cases

- Select a deliberately incomplete disposable backup set. Verify the missing artifact is identified before claiming restoration; repeat with the verified full set and complete a smoke operation using a restored object.
- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Restore verified by jobs

### Fail criteria

- Backup unusable

### Blocked criteria

- Any necessary backup/restore feature unavailable or unverified; missing storage, version compatibility, dedicated restore target or explicit consent. Report each product blocked separately.

### Evidence

- Per-product scope/version and backup receipts, original and separate restored record readbacks, first-use smoke evidence and preserved original control.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop separate restored fixture and remove only explicitly approved disposable target; preserve verified backup and original fixture until owner-authorized cleanup.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
