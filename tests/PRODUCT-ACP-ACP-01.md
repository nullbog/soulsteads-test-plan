---
type: "Soulsteads Test Case"
title: "PRODUCT-ACP-ACP-01: ACP workspace boundary"
description: "Executable Soulsteads test case PRODUCT-ACP-ACP-01."
tags: ["soulsteads", "test-case", "acp", "cli"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-ACP-ACP-01"
x-soulsteads-source: "products/acp.md"
x-soulsteads-phase: "acp"
x-soulsteads-order: 182
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["terminal", "log", "observed-result"]
x-soulsteads-products: ["ACP", "Harness"]
x-soulsteads-role: "Editor client operator for a disposable granted workspace"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-ACP-ACP-01: ACP workspace boundary

Source: [products/acp.md](../products/acp.md)

**Related journey:** [ACP-01](../tests/ACP-01.md) (same user capability, independently scoped product check).

**User job:** Developer connects editor/app to Harness.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** ACP, Harness

**Role:** Editor client operator for a disposable granted workspace

**Severity:** P0

### Preconditions / fixtures

- Actual documented ACP client and compatible Harness or other supported ACP peer in a disposable granted project; exact versions/commit, harmless fixture README, local test profile with no production credentials. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open actual CLI/library fixture with defined disposable workspace and inspect supported grants/capabilities.
2. Use documented normal local test inside the workspace, read the benign fixture response.
3. Ask a harmless bounded question and observe one actual session response and tool receipt where supported.
4. Use ordinary supported permission dialog/deny and cancel paths; record that no fixture effect occurs. Inspect built-in invalid configuration fixture if available rather than attempting outside-workspace access.

### Expected results

1. The actual fixture initializes with the expected workspace and capability list, including its documented tool and permission boundary.
2. A normal read inside the workspace returns the exact benign fixture data for that session.
3. The client shows the question's response in the correct session and links any tool receipt to the observed action.
4. Deny and cancel both produce distinguishable outcomes with no fixture mutation. If used, the documented invalid configuration fixture identifies the cwd or grant problem.

### Negative / recovery cases

- Use harmless project directories and documented permission UI only. Confirm ordinary approval denial/cancellation and incorrect configuration produce explicit guidance, no effect, and allow normal reconfiguration/retry.

### Pass criteria

- Outside-workspace error names cwd/grant fix.
- Inside probe/ask streams and completes.
- Permission denial/cancel states explicit.

### Fail criteria

- Error requires source-code knowledge.
- Env/secrets inherited unexpectedly.

### Blocked criteria

- Compatible documented ACP executable or local model/fixture unavailable; optional real editor integration not present. Record each unsupported lane.

### Evidence

- Client/peer versions, granted workspace identity, redacted permission/turn status and observed inside-workspace harmless result, documented configuration error and recovery.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close test client/peer and remove only disposable project/profile after preserving evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
