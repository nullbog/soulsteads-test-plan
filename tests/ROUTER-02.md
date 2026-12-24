---
type: "Soulsteads Test Case"
title: "ROUTER-02: Credential separation"
description: "Executable Soulsteads test case ROUTER-02."
tags: ["soulsteads", "test-case", "03-talk-to-an-agent", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ROUTER-02"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "03-talk-to-an-agent"
x-soulsteads-order: 15
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["ROUTER-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ROUTER-02: Credential separation

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

Depends on: [ROUTER-01](ROUTER-01.md)

**User job:** Operate Router without exposing inference access.

### Steps

1. Enroll first owner.
2. Save operator key.
3. Try inference key in dashboard.
4. Try dashboard credential for inference.
5. Reload/sign out/mobile.

### Pass criteria

- Credentials rejected in wrong surface with clear copy.
- Recovery/reset path documented in UI.

### Fail criteria

- One credential silently works everywhere.
- Generated key loss has no recovery guidance.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
