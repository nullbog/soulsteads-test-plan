---
type: "Test Checklist"
title: "Full-suite run"
description: "Soulsteads test plan concept: Full-suite run."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/full-suite-run.md"
---

# Full-suite run

1. Record release/main/website versions.
2. Run [UI-first acceptance 29](../journeys/29-ui-first-acceptance.md) on a fresh supported machine and separately on exact source/candidate; then run journeys 01–28 (group by prerequisite, not blindly in file order). Record blocked lanes, fixture-based vs live provider and physical-device evidence.
3. Run each affected product page independently. Cover [chat routing and ordinary settings](../journeys/30-chat-routing-and-settings.md), [product and suite containers](../journeys/31-container-installation.md), [web controls](../journeys/32-web-ui-controls.md) and [Harness on local models](../journeys/33-harness-workflows.md). Use the [index](../reference/test-index.md) to account for each required variant.
4. Repeat primary actions on mobile and keyboard-only.
5. Complete result summary with time to first reply, time to first Done issue, sign-ins, keys copied, CLI escapes.
6. File defects with severity and evidence. Compare the [run report](../docs/24-recording-a-run.md) against the full plan and list pending and missing records independently.

**Pass:** No P0/P1 open; blocked items have named prerequisites. **Fail:** Any release-gate criterion fails.

## Pass criteria

- Every required checklist item is checked with evidence linked.
- Any unchecked item is explicitly marked blocked with owner and next step.
- No P0/P1 failure is hidden by a partial pass.

## Fail criteria

- A required item is unchecked without blocked reason.
- Evidence is missing, stale, or from a different build/baseline.
- A known failure is marked pass without retest evidence.

## Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
