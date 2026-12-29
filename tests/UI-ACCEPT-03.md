---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-03: First owner setup and session lifecycle across dashboards"
description: "Executable Soulsteads test case UI-ACCEPT-03."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-03"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 217
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Manager", "Messaging", "Workboard", "Skillstore", "Forge", "Gateway", "Model Router; Computer session viewer separately"]
x-soulsteads-role: "Host owner then ordinary user; new isolated browser profiles."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-03: First owner setup and session lifecycle across dashboards

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Create one owner login and know which credential belongs to which app.

**Products:** Manager, Messaging, Workboard, Skillstore, Forge, Gateway, Model Router; Computer session viewer separately

**Role:** Host owner then ordinary user; new isolated browser profiles.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Fresh disposable state per product, old already-enrolled fixture, app-specific owner enrollment or legacy key documented for exact release/source. No production tokens.
- Record checklist by product: code-based owner, legacy key, named member, session-bound viewer, unsupported. Do not assume global SSO.

### Steps

1. Open each actual running login page before entering credentials; capture blank screenshot and confirm help says where the documented local proof comes from.
2. Follow the documented first-owner path on source build that provides it: host issues private code, enter username/password, submit; verify code can only be used once and setup becomes normal sign-in. For released legacy-only build, verify key sign-in and mark new enrollment unavailable against target.
3. Verify invalid credentials show non-destructive, actionable feedback and no private content; use correct credential and open first product page.
4. Refresh and reopen a tab, sign out, then reload/back; verify no previous private content remains and ordinary login works. Record session persistence policy rather than demanding every product share one session.
5. Restart exact service with same state, sign in again; verify seeded account and record retained. Attempt new setup from the existing-account screen; no reset of existing record.
6. Compare actual installed login screens and docs, record missing one-time enrollment as target gap, not release pass.


### Expected results

1. Each actual blank login screen and its documented local proof guidance are captured.
2. A supporting source build accepts the one-time owner proof once and transitions to normal sign-in; legacy-only enrollment is recorded as unavailable.
3. Invalid credentials reveal no private content and offer recoverable feedback; correct credentials reach the product.
4. Refresh, tab, sign-out and back follow each product’s documented session policy without exposing stale private content.
5. Restart retains the seeded account and record; existing-account setup cannot reset them.
6. Differences between installed screens, documentation and the target enrollment requirement are recorded without claiming a release pass.

### Negative / recovery cases

- Use only disposable incorrect/expired/reissued codes where supported, no raw secrets in screenshots, logs or URLs.
- Computer: verify per-session viewer identity and explicit closure semantics; do not require a global owner account unless the selected build advertises one.

### Pass criteria

- Each supported onboarding and normal login flow completes; wrong credential recovery and one-time proof semantics are observable.
- Logout clears local private content; ordinary relogin/restart works; legacy API/MCP credentials remain supported when documented.
- Each screen is matched to exact release/source and role; no secret or ambiguous cross-app key.

### Fail criteria

- Credential confusion, repeat enrollment, existing account replaced, stale signed-out data visible, source-only screenshot presented as released, or missing required new enrollment silently accepted.

### Blocked criteria

- No actual service or local setup proof; unavailable owner flow is a target failure when it is a requirement, not a successful legacy test.

### Evidence

- Per product build SHA or package digest, blank enrollment and sign-in/screenshots desktop and mobile, redacted result of logout/relogin/restart, exact role and seeded record ID.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Discard only disposable accounts/setup codes and sessions; keep evidence redacted.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
