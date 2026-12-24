---
type: "Soulsteads Test Case"
title: "FORGE-02: Schedule lifecycle"
description: "Executable Soulsteads test case FORGE-02."
tags: ["soulsteads", "test-case", "forge", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FORGE-02"
x-soulsteads-source: "products/forge.md"
x-soulsteads-phase: "forge"
x-soulsteads-order: 187
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["FORGE-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FORGE-02: Schedule lifecycle

Source: [products/forge.md](../products/forge.md)

Depends on: [FORGE-01](FORGE-01.md)

**User job:** Automate recurring readiness.

### Steps

1. Create hourly schedule in America/Chicago.
2. Check timing.
3. Pause, resume, run once, edit, delete.
4. Reload/sign in again.

### Pass criteria

- Next due local time and timezone clear.
- Paused/deleted states explicit; history retained.
- Session reload behavior explained.

### Fail criteria

- Header UTC conflicts with local detail without label.
- Delete confirmation/result unclear.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
