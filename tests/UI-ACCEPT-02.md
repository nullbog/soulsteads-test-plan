---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-02: Installer failure, recovery, upgrade and removal"
description: "Executable Soulsteads test case UI-ACCEPT-02."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-02"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 216
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Manager and each advertised curl-installable product"]
x-soulsteads-role: "Host owner, separate clean and occupied disposable setups."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-02: Installer failure, recovery, upgrade and removal

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Understand exactly why an installation did not succeed and recover without losing data.

**Products:** Manager and each advertised curl-installable product

**Role:** Host owner, separate clean and occupied disposable setups.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Record public product install URL, release pin, contract (binary/service/demo), supported OS and dependencies. Seed one harmless record before upgrade.
- Use supported test doubles or an isolated fixture for missing prerequisite, occupied port, and interrupted script/asset transfer; no modifications to public installer or real state.

### Steps

1. For every advertised root or script installer, check clean supported path and compare expected receipt to actual installed version/digest; distinguish CLI-only and service.
2. On separate unsupported fixtures, attempt documented preflight with missing user session, dependency or incompatible host; observe clear reason, no unexpected state or an exact partial-state receipt.
3. Exercise failed empty/partial transfer and retry from a clean state; no success receipt means fail or expected refusal. Verify a complete transfer produces the documented first-use receipt.
4. Use documented upgrade method on prior supported build; confirm version/digest changes and seeded record survives. If upgrade is refused, verify the refusal protects data and points to an explicit supported method.
5. Restart service where applicable and open UI with existing credentials; confirm record and service state.
6. Run documented removal only from disposable fixture; distinguish binary, unit and retained data; verify no running process when removal promises to stop it.


### Expected results

1. Each supported path’s receipt, actual digest and service or CLI-only outcome are recorded.
2. Each unsupported fixture reports its specific blocker and either leaves no unexpected state or identifies partial work.
3. A partial transfer does not produce a false success receipt; a complete retry gives the documented first-use receipt.
4. The supported upgrade changes the verified binary while preserving the seed, or safely refuses with an explicit path.
5. The restarted service accepts the existing credential and shows the seeded record.
6. Removal affects only the disposable fixture and reports the retained data, removed unit/binary and promised process state.

### Negative / recovery cases

- Repeat on each supported architecture; unsupported Windows/macOS host runtime paths must be labeled rather than faked.
- Automation uses a completed, verified download and status, not bare curl pipeline exit; do not bypass checksum or service safety checks.

### Pass criteria

- Each product has an exact outcome, observable success receipt and a recovery instruction.
- No state changes on preflight refusal beyond explicitly documented artifacts; prior record and existing login survive supported upgrade.
- Removal behavior matches docs and never deletes retained records silently.

### Fail criteria

- No receipt, false success, overwrites different binary silently, unexpected service activation, data loss, unclear rollback, or user is instructed to weaken host permissions.

### Blocked criteria

- Missing actual prior/new release, supported test host, or documented removal/upgrade path; mark that lane blocked or desired-feature fail according to baseline.

### Evidence

- Per-product/OS table, exact URL, old/new digest, sanitized terminal receipt/error, original/retained item ID, service status and screenshots of recovery.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Restore the disposable snapshot; do not remove a real installation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
