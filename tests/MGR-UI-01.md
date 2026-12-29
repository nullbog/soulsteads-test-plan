---
type: "Soulsteads Test Case"
title: "MGR-UI-01: Sign-in and enrollment UI"
description: "Executable Soulsteads test case MGR-UI-01."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-01"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 125
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "First owner or legacy-key fixture operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-01: Sign-in and enrollment UI

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Enter console safely

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** First owner or legacy-key fixture operator

**Severity:** P0

### Preconditions / fixtures

- Fresh and enrolled accounts, released access-key and source owner-code paths; separate browser profiles.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open exact running login screen, record title, supported methods and help location; distinguish release Access key from source owner enrollment.
2. Use documented host-local disposable proof; complete supported enrollment or legacy sign-in, then verify first account screen.
3. Enter an incorrect test credential, observe specific recoverable feedback, then correct it without exposing the value.
4. For source owner mode, verify reissue or expired/replayed fixture code via ordinary supported UI, then normal sign-in; do not reset existing account.
5. Reload and open another tab, sign out and reopen; verify documented session lifetime, no stale private state, and normal relogin.


### Expected results

1. The running screen identifies its build-specific sign-in methods and help.
2. The supported proof reaches the correct first account or legacy console.
3. An incorrect fixture credential is rejected with recoverable feedback; the corrected credential works.
4. On owner-mode builds, expired, reissued or replayed proof is refused without resetting an existing account.
5. Reload, another tab and sign-out follow the documented session boundary; normal relogin works.

### Negative / recovery cases

- Submit an invalid or expired fixture proof; private content stays hidden and valid documented sign-in remains available.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Correct prompt for version and role; proof/code vs access key clearly distinguished.
- Wrong input feedback is recoverable; no account reset, legacy path retained as documented.
- Session lifecycle and signed-out state visible; actual account usable after reload/relogin.

### Fail criteria

- Unclear credential origin, wrong prompt for release, retained private state after sign-out, or enrollment replay represented as success.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Blank enrollment/login, invalid input with no secret, first signed-in Overview, logout and relogin; exact build provenance.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
