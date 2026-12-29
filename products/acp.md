---
type: "Product Test Surface"
title: "ACP"
description: "Soulsteads test plan concept: ACP."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/acp.md"
---

# ACP

Protocol/client building block for agent hosts.



## PRODUCT-ACP-ACP-01: ACP workspace boundary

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
