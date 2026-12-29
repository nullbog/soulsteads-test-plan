---
type: "Test Journey"
title: "Identity and recovery"
description: "Soulsteads test plan concept: Identity and recovery."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/02-identity-and-recovery.md"
---

# Identity and recovery

Users know who they are, which credential they hold, what it can do, how long session lasts, and how to recover.



## ID-01: Wrong credential recovery

**User job:** Recover from pasting the wrong key/token/password.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager, Messaging, Workboard, Forge, Gateway, Skillstore, Model Router

**Role:** User of the documented sign-in surface with the intended fixture role

**Severity:** P1

### Preconditions / fixtures

- Fresh disposable product profile with documented owner or user credential setup and isolated browser. Compare actual published version versus source; different products may require different credential types. Use a test credential under tester ownership.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Submit empty credential.
2. Submit wrong credential.
3. Read error and help.
4. Submit correct credential.

### Expected results

1. Empty input shows which credential field is required and leaves the sign-in form ready for correction.
2. The wrong fixture credential is rejected, with an error that does not identify any protected account or resource.
3. The help locates the authorized credential source and identifies which key applies to the current role and surface.
4. The correct fixture credential signs in from the same form and shows the intended identity or role.

### Negative / recovery cases

- Only exercise the ordinary sign-in form with empty and designated incorrect test input; use the documented correct credential route once. Do not enumerate, guess or repeatedly try credentials. If the product has an explicit lockout or delay, stop and record it rather than circumventing it.

### Pass criteria

- Error says credential not accepted and where correct one comes from.
- Help distinguishes owner, worker, reviewer, viewer, operator credentials.
- Correct credential signs in without restart.

### Fail criteria

- Generic error with no source/recovery.
- User cannot tell which key to use.
- Wrong credential locks account without explanation.

### Blocked criteria

- No test login, exact supported build, documented credential setup or owner consent to establish a disposable account; a legacy key-only build is not a pass for a separate owner-password scenario.

### Evidence

- Blank form, sanitized validation messages, correct credential type/source guidance, visible signed-in role; no raw credential, setup code or URL containing sensitive data.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out and close test profile; remove the disposable account/state only under approved cleanup.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ID-02: Session lifetime

**User job:** Know whether reload/restart keeps them signed in.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager, Messaging, Workboard, Forge, Gateway, Skillstore, Model Router

**Role:** Signed-in fixture user checking access after reload, restart and logout

**Severity:** P0

### Preconditions / fixtures

- Disposable supported user account, isolated browser profiles and known harmless protected record. Record session-lifetime contract, actual release/source and whether restart persistence is documented.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Sign in.
2. Reload.
3. Open new tab/deep link.
4. Restart service.
5. Sign out and press Back.

### Expected results

1. Successful sign-in displays the intended identity or role and admits the authorized view.
2. Reload either retains the same authorized session or presents the documented reauthentication state without losing the intended destination.
3. The new tab or copied link opens the intended authorized view or asks for sign-in as documented for that session.
4. After restart the retained or expired session is apparent and agrees with the stated session lifetime.
5. After sign-out the browser's Back navigation returns to an unauthenticated or blocked state with edit access refused.

### Negative / recovery cases

- Use normal refresh, new tab and navigation controls, then ordinary sign-out; check expected signed-out state through regular app navigation. Restart only the explicitly approved disposable service. If session persistence is not documented, record actual behavior rather than assuming it is a defect.

### Pass criteria

- Session behavior matches UI/docs.
- Sign-out prevents edit access via Back/deep link.
- Identity/role visible after sign-in.

### Fail criteria

- Reload signs out without prior explanation.
- Back restores edit access after sign-out.
- Signed-in role invisible.

### Blocked criteria

- No supported auth UI, no test account, service lifecycle inaccessible, or restart is not approved. Separate session expiry from environment interruption.

### Evidence

- Before/after session status and role, sanitized browser captures across reload/tab/restart/sign-out, protected fixture record identity and whether ordinary navigation remains signed out.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out of all test tabs and restore test service to initial state if changed; remove only approved disposable profile.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ID-03: Observer and outsider boundary

**User job:** Share visibility without sharing control.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Manager

**Role:** Observer or viewer and independently offboarded fixture identity

**Severity:** P0

### Preconditions / fixtures

- Two ordinary supported roles on an isolated test instance: documented read-only observer/viewer and independently authorized owner, with a benign record. Separate unregistered test user profile if supported.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Sign in via ordinary UI as documented observer/viewer in disposable instance; identify role and allowed actions.
2. Check whether write/approval/key/policy controls are correctly absent or visibly disabled for that role.
3. Use documented session/offboarding flow for separate fixture identity and observe normal sign-in result; no unauthorized data probing.
4. Reopen an ordinary authorized fixture link and record role-aware landing and any documented access refusal.

### Expected results

1. The observer view identifies its role and permits reading the fixture records within that role's documented scope.
2. Restricted controls are absent or disabled with visible role guidance where applicable.
3. The offboarded fixture identity receives the ordinary refusal for a missing or revoked session, with private resources omitted from the response.
4. An authorized link reaches the expected fixture view for the current role, or provides the documented refusal without disclosing private project details.

### Negative / recovery cases

- Compare ordinary UI visibility and enabled/disabled controls using supported role sign-in only. Do not probe undocumented endpoints or attempt to evade access restrictions. Use the normal application route to check signed-out/revoked status and stop on a denied action; verify the known harmless record remains unchanged.

### Pass criteria

- Observer can read allowed state; write actions absent/disabled with reason.
- Outsider learns no private project/key/approval existence.

### Fail criteria

- Viewer can mutate or approve.
- Private names/state leak in errors.

### Blocked criteria

- Product lacks the claimed observer or outsider role, fixtures cannot be established, or identity/permission scope is not confirmed; distinguish unsupported role from failed role behavior.

### Evidence

- Role labelled screenshots and normal supported navigation/result, control availability and record unchanged readback; redact account and object labels if private.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out; remove only fixture identities via documented owner-approved lifecycle; leave unrelated permissions untouched.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
