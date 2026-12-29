---
type: "Soulsteads Test Case"
title: "MGR-UI-09: Applications handoff"
description: "Executable Soulsteads test case MGR-UI-09."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-09"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 133
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager and registered native app"]
x-soulsteads-role: "Manager owner and native app user"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-09: Applications handoff

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Open native apps confidently

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager and registered native app

**Role:** Manager owner and native app user

**Severity:** P1

### Preconditions / fixtures

- Actual registered Workboard, Messaging and optional native dashboards at supported private endpoints; one unavailable fixture and one expired test login.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Applications; compare selected machine/app identity and URL with actual registered record.
2. Select working app; check launch target, sign-in mode and origin; open actual native UI, sign in using its documented credential.
3. Repeat from approved remote/tailnet device using supported route and verify remote URL is not client-local localhost.
4. Expire/sign out native session, reopen through Manager; show exact native auth/manual recovery or supported explicit Vault handoff.
5. Stop one disposable app and refresh; check unavailable state, restore, reopen same object.


### Expected results

1. The displayed app, machine and URL match the registered fixture.
2. The launch opens the intended native origin and uses its documented sign-in method.
3. The approved remote route opens the server’s intended app rather than client-local localhost.
4. After native sign-out, reopening requires the correct native recovery or explicitly supported Vault handoff.
5. Stopping the app produces an unavailable observation; restoration reopens the same object.

### Negative / recovery cases

- Expire the native session and reopen the handoff; native authentication is required rather than silently assuming Manager authority.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Correct app/host and account; native sign-in/SSO distinction honest.
- Remote target works through documented private access; expired session clear.
- App unavailable state agrees with observed resource; recovery works.

### Fail criteria

- Wrong host/identity, dead remote localhost URL, green despite unavailable service, silent credential reuse or hidden native sign-in.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Application row and destination identity, local/remote target screenshots, native login and stale/recovery.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
