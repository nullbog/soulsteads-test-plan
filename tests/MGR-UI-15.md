---
type: "Soulsteads Test Case"
title: "MGR-UI-15: Vault UI"
description: "Executable Soulsteads test case MGR-UI-15."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-15"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 139
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-14"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-15: Vault UI

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-14](MGR-UI-14.md)

**User job:** Store credentials safely

### Steps

1. Create vault passphrase
2. Confirm/loss warning
3. Unlock/lock/refresh
4. Use credential launch binding

### Pass criteria

- Confirm passphrase
- Lock state clear
- Secrets redacted

### Fail criteria

- No confirm or secret exposure

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
