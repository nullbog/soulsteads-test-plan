---
type: "Soulsteads Test Case"
title: "MGR-UI-15: Vault UI"
description: "Executable Soulsteads test case MGR-UI-15."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-15"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 139
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Vault"]
x-soulsteads-role: "Fixture Vault owner and native app user"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-15: Vault UI

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Store credentials safely

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager, Vault

**Role:** Fixture Vault owner and native app user

**Severity:** P0

### Preconditions / fixtures

- Fresh disposable Vault, separate dummy credential record and supported explicitly bound native dashboard; no raw secret capture.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Vault empty, identify create/unlock and recovery limitations; choose fixture passphrase and confirm through normal UI.
2. Lock/unlock, refresh, verify lock state and that protected details are not shown while locked.
3. Add a labeled dummy credential with explicit resource binding and supported role; inspect confirmation without exposing value.
4. Launch supported fixture app using documented bound credential flow, verify correct native identity; unsupported app shows manual/missing state.
5. Lock or sign out of Vault, reopen app and Manager; verify documented session boundary and no unintended credential reuse.


### Expected results

1. The empty Vault explains creation/unlock and recovery limits and accepts the disposable setup.
2. Locked state conceals protected details; authorized unlock restores the permitted view.
3. The dummy credential has the intended label and explicit binding without displaying its value.
4. The supported fixture launch reaches the expected native identity; unsupported bindings are labeled.
5. Lock or sign-out enforces the documented boundary without unintended credential reuse.

### Negative / recovery cases

- Lock the Vault and reopen its view; protected credential content is unavailable until authorized unlock.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Passphrase confirmation/loss warning and lock state understandable.
- Explicit binding names correct app/resource and supported sign-in result; secrets redacted.
- Lock/unlock and refresh preserve state, without silent credential selection.

### Fail criteria

- Missing confirmation, credential visible, wrong target/login, lock ignored, or unsupported launch called SSO.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Blank Vault screen, locked/unlocked state and redacted binding/status, actual supported native login.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
