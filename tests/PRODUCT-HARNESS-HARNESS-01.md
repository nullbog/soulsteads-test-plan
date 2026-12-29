---
type: "Soulsteads Test Case"
title: "PRODUCT-HARNESS-HARNESS-01: Inspectable agent session"
description: "Executable Soulsteads test case PRODUCT-HARNESS-HARNESS-01."
tags: ["soulsteads", "test-case", "harness", "cli"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-HARNESS-HARNESS-01"
x-soulsteads-source: "products/harness.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 192
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["terminal", "log", "observed-result"]
x-soulsteads-products: ["Harness", "Model Router"]
x-soulsteads-role: "Agent operator reviewing a run and its goal evidence"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-HARNESS-HARNESS-01: Inspectable agent session

Source: [products/harness.md](../products/harness.md)

**Related journey:** [HARNESS-01](../tests/HARNESS-01.md) (same user capability, independently scoped product check).

**User job:** Run agent and review what happened.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Harness, Model Router

**Role:** Agent operator reviewing a run and its goal evidence

**Severity:** P1

### Preconditions / fixtures

- Actual published or exact source Harness CLI/TUI, disposable Home/workspace and deterministic loopback model or approved harmless test alias, separate Router fixture if needed. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Configure Harness through Router alias.
2. Run one-shot task.
3. Open chat; use /help, /status, /session, /skill, /exit.
4. List sessions and open human summary.
5. Check goal status for goal and non-goal sessions.

### Expected results

1. The configured alias and advertised capabilities match the model and tool requirements of the fixture task.
2. The one-shot command returns an outcome and records an identifiable session with observable tool activity where the task requires it.
3. The chat commands provide usable help, session and status information, expose the documented skill action, and exit cleanly.
4. The selected session's human summary shows its agent, model, workspace, tool outcomes, state and reported usage.
5. Goal status identifies the selected fixture goal and its disposition. The non-goal lookup reports its absence clearly.

### Negative / recovery cases

- Try documented unavailable fixture alias or invalid config, record plain-language error and session state; correct via supported path and complete harmless prompt, reopen same session.

### Pass criteria

- Summary shows agent, model, workspace, tools, status, usage.
- Capabilities has plain-language summary before JSON.
- Human error remains human with --human.

### Fail criteria

- First success is only large JSON.
- TUI/config entry point undiscoverable.

### Blocked criteria

- Compatible model fixture, Router alias, actual PTY/TUI or session feature unavailable; distinguish supported release and source-only commands.

### Evidence

- Binary/package digest or SHA, actual terminal screenshots, redacted config/capability summary, session/goal IDs and harmless reply/resume state.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop local model fixture and remove only test profile/workspace after preserving journals.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
