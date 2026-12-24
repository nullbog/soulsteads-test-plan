---
type: "Soulsteads Test Case"
title: "START-01: Canonical install path"
description: "Executable Soulsteads test case START-01."
tags: ["soulsteads", "test-case", "onboarding", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "START-01"
x-soulsteads-source: "journeys/01-discovery-and-first-entry.md"
x-soulsteads-phase: "onboarding"
x-soulsteads-order: 4
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["WEB-03"]
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# START-01: Canonical install path

Source: [journeys/01-discovery-and-first-entry.md](../journeys/01-discovery-and-first-entry.md)

Depends on: [WEB-03](WEB-03.md)

**User job:** Install one wedge without choosing between contradictory commands.

### Steps

1. Follow website quickstart only.
2. Record prerequisites discovered late.
3. Start product as ordinary user.
4. Open UI and reach first artifact.

### Pass criteria

- One canonical command/path.
- Platform limits stated before install.
- First screen names next action.

### Fail criteria

- README/website/release commands disagree.
- Source build required despite prebuilt binary.
- Root/systemd/PostgreSQL/Podman requirement discovered only by failure.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
