---
type: "Soulsteads Test Case"
title: "MGR-02: Setup generates valid policy"
description: "Executable Soulsteads test case MGR-02."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-02"
x-soulsteads-source: "journeys/08-operate-the-suite.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 32
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-02: Setup generates valid policy

Source: [journeys/08-operate-the-suite.md](../journeys/08-operate-the-suite.md)

Depends on: [MGR-01](MGR-01.md)

**User job:** Register components without hand-editing invalid TOML.

### Steps

1. For every Setup component kind, generate instructions.
2. Run check-policy on generated resource.
3. Test app URL with and without trailing slash.

### Pass criteria

- Every offered kind generates valid policy or is not offered.
- Loopback URL normalized or error explains exact format.

### Fail criteria

- ACP/Computer/Chat Connector/Skillstore Rust generate rejected policy.
- Generic invalid node policy with no resource/field.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
