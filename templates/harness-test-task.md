---
type: "Test Template"
title: "Harness test task template"
description: "Soulsteads test plan concept: Harness test task template."
tags: ["soulsteads", "test-plan", "templates"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "templates/harness-test-task.md"
---

# Harness test task template

Use the [test index](../reference/test-index.md) and [run guide](../docs/24-recording-a-run.md) to prepare a single assignment.

- Identify the test ID, named variant, exact builds, run and isolated fixture.
- Read the whole case, including the shared setup in the linked source journey.
- Confirm executor, reviewer, scope, closing time and permission to take any consequential step.
- Link the reviewed prerequisite receipts and identify where to save redacted evidence.
- Stop at human gates. Report the missing decision and the next safe action.

## Run record

Generate the JSON from the checked-out plan. Keep each numbered action paired with its original expectation. The reporting command derives the outcome from the observations and reviewed checks.

```sh
python3 -B scripts/run_record.py create CHAT-SCOPE-03 --variant discord
python3 -B scripts/run_record.py check "$record"
```

For each observation and check fill `actual`, `result` and `evidence`. Use one of `pending`, `pass`, `fail` or `blocked`. A failure condition earns a pass only when verified absent. Record any defect or blocker and keep cleanup visible. The reviewer checks the evidence independently. Return the completed record and its evidence references to the coordinator.

## Pass criteria

- Output JSON complete with evidence and criteria-level results.

## Fail criteria

- Result claimed without evidence or human gate bypassed.
