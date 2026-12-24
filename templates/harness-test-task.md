---
type: "Test Template"
title: "Harness test task template"
description: "Soulsteads test plan concept: Harness test task template."
tags: ["soulsteads", "test-plan", "templates"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "templates/harness-test-task.md"
---

# Harness test task template

Test ID:
Baseline/builds:
Automation class:
Human gate:

## Instructions

Run exactly this named test. Follow steps in order. Capture evidence for every criterion. Do not invent results. Stop at human gates. Mark blocked when prerequisites are missing.

## Output JSON

```json
{
  "test_id": "",
  "result": "pass|fail|blocked",
  "baseline": "",
  "builds": {},
  "evidence": [],
  "criteria": [{"text": "", "result": "pass|fail|blocked"}],
  "notes": "",
  "known_failure": false,
  "severity": ""
}
```

## Pass criteria

- Output JSON complete with evidence and criteria-level results.

## Fail criteria

- Result claimed without evidence or human gate bypassed.
