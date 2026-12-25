---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-02: Setup generates valid policy"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-02."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-02"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 196
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-02: Setup generates valid policy

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-01](PRODUCT-MANAGER-MGR-01.md)

**Related journey:** [MGR-02](../tests/MGR-02.md) (same user capability, independently scoped product check).

**User job:** Register components without hand-editing invalid TOML.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual Manager source/release (distinguish legacy Setup vs newer Software), owned disposable local host, component kind test matrix, no real service mutation. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Setup and enumerate each offered component kind; capture supported choices and exact version
2. Choose fixture machine and each kind in turn; inspect required fields, generated preview and expected operator handoff
3. Run documented check-policy on generated fixture resource; record exact validation outcome and resource identity
4. Repeat supported app URL inputs with/without trailing slash; observe correct normalized target or useful field-specific error
5. Cancel invalid or unwanted preview and confirm existing inventory unchanged
6. For one approved valid fixture preview apply through documented workflow, reload resource and independently verify actual native service rather than merely valid config
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every offered kind produces accepted policy or explicit unsupported explanation
- URL handling and validation identify exact resource/field; no hidden config guessing
- Preview, cancel and resulting approved resource have consistent identity; readiness separate
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- ACP/Computer/Chat Connector/Skillstore Rust or other offered kind generates rejected config
- Generic invalid policy, incorrect target or mutation on cancel
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-kind matrix, redacted preview/check-policy outputs, URL test results, before/after approved fixture resource. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
