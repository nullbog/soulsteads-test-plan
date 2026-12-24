---
type: "Soulsteads Test Case"
title: "MGR-SETUP-02: Read-only detection"
description: "Executable Soulsteads test case MGR-SETUP-02."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-02"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 114
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-02: Read-only detection

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-01](MGR-SETUP-01.md)

**User job:** Detect existing tools safely

### Steps

1. Run detection on machine with Hermes/OpenClaw/CLIs/services
2. Review findings
3. Approve or skip changes

### Pass criteria

- No writes before approval
- Versions/paths/ports accurate

### Fail criteria

- Silent config change or false detection

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
