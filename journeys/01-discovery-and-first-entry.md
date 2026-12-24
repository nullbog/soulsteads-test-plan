---
type: "Test Journey"
title: "Discovery and first entry"
description: "Soulsteads test plan concept: Discovery and first entry."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/01-discovery-and-first-entry.md"
---

# Discovery and first entry

A new team understands the category, chooses the right wedge, installs it, and reaches a first artifact.



## WEB-01: Five-second category test

**User job:** A team lead decides whether Soulsteads fits their problem.

### Steps

1. Open production website.
2. Read hero only for five seconds.
3. Say what Soulsteads is, who it is for, and first click.

### Pass criteria

- Answer includes team/shared agent work, not only personal assistant.
- First click leads to Messaging, Workboard, or another runnable wedge.

### Fail criteria

- User thinks it is only a chatbot, model host, or machine monitor.
- Hero leads to architecture before a job.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-02: Choose by task

**User job:** Find the right tool for chat, shared work, approvals, skills,

### Steps

1. Use every task filter.
2. Open each product card.
3. Compare card claim with README/release/live UI.

### Pass criteria

- Counts change; no no-op filter.
- Each card names surface, maturity, install path, first result.
- Workboard is not undersold as read-only if editable.

### Fail criteria

- Filter counts identical without explanation.
- Website claims contradict live behavior.
- Screenshot/demo absent where decision is made.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-03: Mobile discovery

**User job:** Evaluate Soulsteads from phone.

### Steps

1. Open website at 390x844.
2. Open/close menu.
3. Reach install/quickstart for Messaging and Workboard.

### Pass criteria

- No horizontal overflow.
- Primary actions reachable without excessive scroll.

### Fail criteria

- Menu traps focus, content overflows, install path buried.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## START-01: Canonical install path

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
