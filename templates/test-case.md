---
type: "Test Template"
title: "TEST-ID: Title"
description: "Author a test with numbered actions and observable expected results."
tags: ["soulsteads", "test-plan", "templates"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-path: "templates/test-case.md"
---

# Test author checklist

Copy the block below into a journey. Replace every placeholder, choose one automation class, and list the exact independent variants. Add a named fixture rule in `reference/dispatch-prerequisites.json`. Use one outcome per action and four or more actions. Leave actual results blank in the plan.

```markdown
## <TEST-ID>: <Observable goal>

**User job:** <goal in the actor's words>
**Products:** <components and interfaces>
**Role:** <authorized actor>
**Automation class:** <browser, chat, cli, api, journey, human or static>
**Human gate:** <true or false>
**Severity:** <P0 to P3>
**Variants:** <distinct lowercase names separated by commas>

### Preconditions / fixtures

- <exact build, isolated baseline, role, data, time limit and ready signal>

### Steps

1. <capture the baseline>
2. <perform the bounded action>
3. <exercise a failure or cancellation>
4. <reload or independently verify the final state>

### Expected results

1. <observable starting state and stable identifier>
2. <specific value, count or response>
3. <failure visible to the user and effects that must be absent>
4. <expected persisted state and identity>

### Negative / recovery cases

- <negative input, recovery action and its observable result>

### Pass criteria

- <conditions that all must hold>

### Fail criteria

- <specific failure or unexpected effect>

### Blocked criteria

- <missing prerequisite and evidence to resume>

### Evidence

- <redacted references for each positive and negative observation>

### Cleanup

- <owned resources to restore or remove and how to confirm>

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
```

## Pass criteria

- The case has all required fields, numbered outcomes and a fixture rule for its variants.

## Fail criteria

- Missing or ambiguous observations, placeholders, or a prefilled result.
