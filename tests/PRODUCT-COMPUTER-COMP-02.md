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
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-COMPUTER-COMP-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Computer"]
x-soulsteads-role: "Workspace operator and viewer owner verifying handback"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-COMPUTER-COMP-02: Report survives chat

Source: [products/computer.md](../products/computer.md)

Depends on: [PRODUCT-COMPUTER-COMP-01](PRODUCT-COMPUTER-COMP-01.md)

**Related journey:** [COMP-02](../tests/COMP-02.md) (same user capability, independently scoped product check).

**User job:** Agent creates report; human retrieves tomorrow.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Computer

**Role:** Workspace operator and viewer owner verifying handback

**Severity:** P0

### Preconditions / fixtures

- Supported actual Linux host/container engine with approved preloaded disposable image; actual guest browser/desktop separately supported, harmless CSV/report and dedicated workspace. No public viewer. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Init/start workspace.
2. Import CSV/input.
3. Agent creates report.
4. Stop workspace.
5. Restart and open report/viewer.
6. Take browser control and hand back.

### Expected results

1. The workspace initializes and starts with the expected name and running state.
2. The input file is visible in the workspace with the expected name and contents.
3. The report exists at the intended location and contains the result derived from the imported input.
4. Stopping changes the workspace lifecycle state and retains the persistent workspace data.
5. Restart and viewer access reopen the same report with identical contents through the documented private session scope.
6. The viewer shows the active controller when the human takes control and again after handback.

### Negative / recovery cases

- Close viewer during explicit human control and verify documented state remains safe; restore viewer and return control through supported UI. If guest browser unsupported, no new tab/mock substituted.

### Pass criteria

- Files persist after stop/session loss.
- Viewer key private/session-bound.
- Control owner explicit at all times.

### Fail criteria

- Closing viewer silently returns/changes control.
- Report location unknown after session ends.

### Blocked criteria

- Missing engine/image or actual managed guest launch, unavailable desktop/viewer or optional KVM; assess workspace persistence independently.

### Evidence

- Workspace ID, input/report checksum before/after restart, actual viewer screenshot, same session/tab identity and ownership before/after handback, engine/browser provenance.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Explicitly return control and stop/remove only disposable workspace once evidence retained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
