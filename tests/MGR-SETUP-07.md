---
type: "Soulsteads Test Case"
title: "MGR-SETUP-07: Set up scoped actions"
description: "Executable Soulsteads test case MGR-SETUP-07."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-07"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 119
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-06"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-07: Set up scoped actions

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-06](MGR-SETUP-06.md)

**User job:** Configure Gateway safely

### Steps

1. Choose policy template
2. Issue workload key
3. Test auto/approval/revoke

### Pass criteria

- Exact approval/audit
- Secret stays Gateway-side

### Fail criteria

- Broad credential sharing

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
