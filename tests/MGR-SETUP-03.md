---
type: "Soulsteads Test Case"
title: "MGR-SETUP-03: Install from Software"
description: "Executable Soulsteads test case MGR-SETUP-03."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-03"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 115
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner staging approved fixture packages"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-03: Install from Software

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-02](MGR-SETUP-02.md)

**User job:** Install needed products easily

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Owner staging approved fixture packages

**Severity:** P0

### Preconditions / fixtures

- Source build supporting pinned local stage installation; public v0.2.0 baseline recorded, per-product approved exact release assets and platform.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Software, select host and compare product availability, version, install form, and external dependency instructions
2. For each supported product verify actual artifact checksum and stage owner-approved fixture package; inspect preview before applying
3. Cancel one preview and verify no receipt or file changes; then approve exact supported fixture install
4. Record actual executable location/digest for each product and confirm package-only stage state
5. Follow ordinary product setup, service and first-use checks separately; unsupported preview/library lanes are not installed products


### Expected results

1. Software identifies the selected host, supported products, versions and external prerequisites.
2. Each staged approved artifact has a matching checksum and a specific preview.
3. Cancel creates no receipt or file change; the approved fixture install proceeds separately.
4. Each receipt matches the actual executable path and digest and describes the package stage.
5. Native setup, service and first use are verified separately; unsupported lanes remain uninstalled.

### Negative / recovery cases

- Cancel the staged package preview; the intended path and receipt remain absent before an independently approved retry.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Supported package installation yields correct version/digest/host receipt
- Catalog/staged/installed/configured/running/verified separately recorded
- Missing support is truthful, cancel no-op, no silent upgrade

### Fail criteria

- Manager claims install without receipt, wrong platform/artifact, unsupported component shown installable or package receipt presented as ready
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-product/host receipt matrix, previews and actual first-use evidence links.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
