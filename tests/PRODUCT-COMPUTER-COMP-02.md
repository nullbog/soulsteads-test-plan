---
type: "Soulsteads Test Case"
title: "PRODUCT-COMPUTER-COMP-02: Report survives chat"
description: "Executable Soulsteads test case PRODUCT-COMPUTER-COMP-02."
tags: ["soulsteads", "test-case", "computer", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-COMPUTER-COMP-02"
x-soulsteads-source: "products/computer.md"
x-soulsteads-phase: "computer"
x-soulsteads-order: 185
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-COMPUTER-COMP-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-COMPUTER-COMP-02: Report survives chat

Source: [products/computer.md](../products/computer.md)

Depends on: [PRODUCT-COMPUTER-COMP-01](PRODUCT-COMPUTER-COMP-01.md)

**Related journey:** [COMP-02](../tests/COMP-02.md) (same user capability, independently scoped product check).

**User job:** Agent creates report; human retrieves tomorrow.

### Steps

1. Init/start workspace.
2. Import CSV/input.
3. Agent creates report.
4. Stop workspace.
5. Restart and open report/viewer.
6. Take browser control and hand back.

### Pass criteria

- Files persist after stop/session loss.
- Viewer key private/session-bound.
- Control owner explicit at all times.

### Fail criteria

- Closing viewer silently returns/changes control.
- Report location unknown after session ends.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
