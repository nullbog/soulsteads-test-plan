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



## ACP-01: ACP workspace boundary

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
