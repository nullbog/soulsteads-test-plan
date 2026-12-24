---
type: "Soulsteads Test Case"
title: "MGR-05: Software, MCP, Vault"
description: "Executable Soulsteads test case MGR-05."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-05"
x-soulsteads-source: "journeys/08-operate-the-suite.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 35
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-05: Software, MCP, Vault

Source: [journeys/08-operate-the-suite.md](../journeys/08-operate-the-suite.md)

Depends on: [MGR-04](MGR-04.md)

**User job:** Install/check tools and store secrets safely.

### Steps

1. Open Software with one local machine.
2. Check local installs.
3. Open MCP Registry empty state.
4. Create Vault passphrase.

### Pass criteria

- Catalog snapshot vs installed version labeled.
- One-machine check prerequisite defaulted/explicit.
- MCP empty state gives enrollment next step.
- Vault has confirm passphrase and loss warning.

### Fail criteria

- Check buttons disabled with unclear prerequisite.
- MCP observation implies protocol verification.
- Vault passphrase typo can lock credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
