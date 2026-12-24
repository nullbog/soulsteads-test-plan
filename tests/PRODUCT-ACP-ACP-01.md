---
type: "Soulsteads Test Case"
title: "PRODUCT-ACP-ACP-01: ACP workspace boundary"
description: "Executable Soulsteads test case PRODUCT-ACP-ACP-01."
tags: ["soulsteads", "test-case", "acp", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-ACP-ACP-01"
x-soulsteads-source: "products/acp.md"
x-soulsteads-phase: "acp"
x-soulsteads-order: 182
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-ACP-ACP-01: ACP workspace boundary

Source: [products/acp.md](../products/acp.md)

**Related journey:** [ACP-01](../tests/ACP-01.md) (same user capability, independently scoped product check).

**User job:** Developer connects editor/app to Harness.

### Steps

1. Run probe outside granted workspace.
2. Run probe inside workspace.
3. Ask question.
4. Deny permission; cancel a turn; try wrong executable.

### Pass criteria

- Outside-workspace error names cwd/grant fix.
- Inside probe/ask streams and completes.
- Permission denial/cancel states explicit.

### Fail criteria

- Error requires source-code knowledge.
- Env/secrets inherited unexpectedly.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
