---
type: "Soulsteads Test Case"
title: "ADMIN-01: Team deployment guide"
description: "Executable Soulsteads test case ADMIN-01."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-01"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 79
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-01: Team deployment guide

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

**User job:** Deploy for a small team safely

### Steps

1. Follow guide on clean host
2. Configure TLS/reverse proxy or loopback-only
3. Invite second user/agent

### Pass criteria

- Guide states limits
- Second identity completes job

### Fail criteria

- Single-operator product claimed team-ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
