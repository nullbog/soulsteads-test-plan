---
type: "Soulsteads Test Case"
title: "UI-DETAIL-05: Navigation and deep links"
description: "Executable Soulsteads test case UI-DETAIL-05."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-05"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 176
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard and applicable native UIs"]
x-soulsteads-role: "Authorized owner and separate read-only fixture user"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-05: Navigation and deep links

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

**User job:** Share exact state

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard and applicable native UIs

**Role:** Authorized owner and separate read-only fixture user

**Severity:** P1

### Preconditions / fixtures

- Actual seeded issue/run/skill/app resource, distinct test owner and supported read-only role; no secrets in URL.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open known object through app list; capture documented deep link and identity.
2. Open link in new authorized tab, confirm same item and expected login-or-landing state.
3. Sign out then revisit via normal navigation; sign in as same authorized user and confirm item lands appropriately.
4. Open ordinary supported separate read-only identity; verify allowed view and actions correctly labeled.
5. Delete/archive only benign fixture via explicit owner approval or use nonexistent fixture ID supported by UI; verify not-found/recovery and back navigation.


### Expected results

1. The list opens the known object and its documented link identifies it.
2. A new authorized tab reaches the same object or its expected login gate.
3. After sign-out and same-user sign-in, navigation returns to the intended object.
4. The read-only identity sees only its permitted view and clearly labeled actions.
5. The absent or approved archived fixture shows a recoverable not-found state and back navigation works.

### Negative / recovery cases

- Open a nonexistent fixture ID and use back navigation; the UI reports not-found without exposing another object.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Deep link points at exact object, app identity and authorization boundary clear.
- Signed-out/role-dependent views behave as documented; no secret-bearing URL.
- Missing object has meaningful recovery; normal back/navigation maintains scope.

### Fail criteria

- Wrong object or origin, private content after sign-out, unauthorized role mislabeled or dead-end missing item.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Object ID, redacted URL, authorized and role-specific view, not-found and recovery.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
