---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-02: Setup generates valid policy"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-02."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-02"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 196
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-02: Setup generates valid policy

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-01](PRODUCT-MANAGER-MGR-01.md)

**Related journey:** [MGR-02](../tests/MGR-02.md) (same user capability, independently scoped product check).

**User job:** Register components without hand-editing invalid TOML.

### Steps

1. For every Setup component kind, generate instructions.
2. Run check-policy on generated resource.
3. Test app URL with and without trailing slash.

### Pass criteria

- Every offered kind generates valid policy or is not offered.
- Loopback URL normalized or error explains exact format.

### Fail criteria

- ACP/Computer/Chat Connector/Skillstore Rust generate rejected policy.
- Generic invalid node policy with no resource/field.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
