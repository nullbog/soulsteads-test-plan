---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-08: Manager guided setup, Vault and service lifecycle"
description: "Executable Soulsteads test case UI-ACCEPT-08."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-08"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 222
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Manager plus actual Workboard and Messaging; expand to Router/Skillstore/Gateway/Forge where supported"]
x-soulsteads-role: "Fixture owner and test read-only user."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-08: Manager guided setup, Vault and service lifecycle

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Configure the tools I have, launch each app safely, and repair an enrolled service without hunting for secret files.

**Products:** Manager plus actual Workboard and Messaging; expand to Router/Skillstore/Gateway/Forge where supported

**Role:** Fixture owner and test read-only user.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Installed binaries/services from prior test or independent documented install, supported managed UI versions and exact role grants. Use dedicated dummy credential records; real access keys stay private.

### Steps

1. Open Setup, select a first team job and local machine; verify required product fields and prerequisites before generating policy. Preview generated change, validate, cancel once, then confirm fixture-only change.
2. Register Workboard and Messaging apps using actual service addresses; open Applications and independently verify both apps respond. Record any required owner terminal steps as handoffs.
3. Open Vault only when credential storage is needed. Create/lock/unlock disposable Vault using documented flow, bind an approved native app credential by explicit resource identity if integration supports it. Check labels and missing/manual states.
4. Launch native app through documented flow; verify authenticated account/project and sign out of native app without treating Manager as universal SSO.
5. From Services select only a test service explicitly permitted for control; inspect exact name/target and effect; cancel restart and observe no state change; then approved restart and verify native app first operation.
6. Open Activity/Overview to compare observed vs desired state, sanitized receipt and any unresolved configuration; repeat after Manager restart.


### Expected results

1. The selected job and machine show prerequisites; cancel preserves state and only the confirmed fixture preview is applied.
2. Registered app addresses correspond to independently responding Workboard and Messaging services; terminal handoffs are recorded.
3. The disposable Vault locks/unlocks and, where supported, binds only the approved resource; missing/manual states remain visible.
4. The native app shows its own authenticated identity and can sign out independently of Manager.
5. Cancel leaves the test service unchanged; the approved restart is confirmed by an actual native operation.
6. Activity and Overview distinguish observed and desired state and retain sanitized receipts and unresolved configuration after restart.

### Negative / recovery cases

- Wrong credential or locked Vault gives clear manual recovery, no automatic alternate credential. Resource lacking control offers no mutation.
- Treat source-only Vault adapter/support or unsupported app as target gap, not proof of native sign-in.

### Pass criteria

- Setup generates valid policy and names next action; cancel leaves fixture unchanged.
- Vault/App bind supported paths preserve correct identity and do not expose credentials; unsupported paths honest.
- Service restart on exact enrolled fixture verified by real first operation, not merely process status.

### Fail criteria

- Invalid generated policy, vague target, unexpected restart on cancel, hidden Vault/login state, credential printed, app link wrong, no distinction between console and native session, or green despite service failure.

### Blocked criteria

- Required build, credentials, supported app binding, or owner approval unavailable.

### Evidence

- Setup preview/validation, cancel and approved receipt, blank Vault screens, redacted app binding identity, service and app before/after, Activity state.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only test bindings and stop the test service if requested; never rotate real credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
