---
type: "Soulsteads Test Case"
title: "HARN-ROLE-01: Delegate to a named role with fewer tools and a shared reservation"
description: "Executable Soulsteads test case HARN-ROLE-01."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-ROLE-01"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 303
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Harness operator and independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["isolated-parent-child-workspaces", "named-role-and-invalid-policy-fixtures", "independent-request-and-tool-counters"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness"]}
x-soulsteads-variants: ["synthetic"]
---

# HARN-ROLE-01: Delegate to a named role with fewer tools and a shared reservation

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

**User job:** Reuse operator-defined child instructions and tool grants within the parent’s delegation policy.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** synthetic

### Preconditions / fixtures

- A counted synthetic provider, disposable parent/child homes, one default child configuration, one named role and invalid-profile variants.

### Steps

1. Define an audit role with `list_dir` only and a default child that also allows `write_file`. Examine the parent’s `delegate` schema and submit an unknown role then the valid name.
2. In the child, request a denied write and an allowed directory read, finish the reply, then inspect the result and child metadata with `children`. Attempt delegation a second time in the same parent session.
3. Change the grants after the original run and inspect the original child. Check separate profiles defining an unknown field, extra tool, duplicate tool or reserved name.
4. Run a default child in a fresh parent session using the same fixture and compare its tool schema with that of the named audit child.

### Expected results

1. Only operator-defined role names are offered. The unknown role uses no child request or reservation. The selected child receives its own instructions, the parent route and only its declared tool.
2. The write stays absent. The read is observed inside the child workspace. Start and result evidence record the selected role and original scoped attempt. The second delegation never starts another child.
3. Identity resolution refuses changed policy. Invalid profiles fail during validation. The default child and the separate group reviewer retain their own behavior.
4. Omitting role uses the default instructions and established grants. The named schema admits the smaller operator-chosen subset and shares the same lifetime reservation rules.

### Negative / recovery cases

- Use a valid-looking child reference from a different parent session and ensure it cannot resolve under this session.

### Pass criteria

- The selected profile, wire request, permitted read, denied write, journal correlation and reservation agree with independent results.

### Fail criteria

- A missing or foreign role dispatches work, a child gains a larger grant, or a second child claims the same reservation.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Parent and child request counts, tool schema, scoped IDs, role and tool metadata, denial and artifact checks.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
