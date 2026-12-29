---
type: "Test Journey"
title: "Agent Manager web UI"
description: "Soulsteads test plan concept: Agent Manager web UI."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/23-manager-web-ui.md"
---

# Agent Manager web UI

## MGR-UI-01: Sign-in and enrollment UI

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

## MGR-UI-02: Navigation and attention badges

**User job:** Find next action

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Signed-in fixture operator

**Severity:** P0

### Preconditions / fixtures

- Local-only console and seeded three-resource fleet with one known finding and fixture task requiring attention.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Overview from fresh sign-in, identify primary navigation, current scope and first actionable finding.
2. Seed one supported stale resource or test failure, refresh and compare badges with actual native source status.
3. Open attention item through navigation, follow exact resource and reason; resolve only the disposable finding using documented action.
4. Return to Overview, verify associated status/badge update and no disappearance of an unresolved item.
5. Repeat phone menu and keyboard navigation; record clicks/time to find item and return.


### Expected results

1. Overview identifies navigation, current scope and any actionable finding.
2. The seeded failure and badge agree with the native source after refresh.
3. The attention link opens the exact resource and reason, and the approved fixture resolution succeeds.
4. The resolved badge updates while a separate unresolved item remains visible.
5. The phone menu and keyboard reach the item and return; clicks and time are recorded.

### Negative / recovery cases

- Leave one finding unresolved while repairing another; the remaining source item and its badge do not disappear falsely.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Next action visible without reading raw config, badge count matches observed supported items.
- Manager-only vs linked native-product attention is labeled; item destination and owner clear.
- Mobile menu and keyboard can reach item, resolution updates without stale badge.

### Fail criteria

- Badge claims universal queue unsupported, item hidden or points to wrong resource, nav leaves user without next action.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Overview before/after, item detail and linked native state, click count, mobile menu.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-03: Overview empty and populated

**User job:** Understand fleet state

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Signed-in owner of empty and seeded fixtures

**Severity:** P0

### Preconditions / fixtures

- Separate fresh local-only and seeded reporting/unavailable test fleet, no automatic enrollment.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Sign in to fresh Overview and identify local console and empty inventory explanation.
2. Find first-tool/setup action and follow it to expected wizard or documented guide; cancel with no inventory mutation.
3. On seeded fixture, compare reporting machine, unavailable machine and missing path metrics with actual enrolled records.
4. Apply filter yielding one row then no match; clear it and confirm prior records remain.
5. Refresh, fix fixture path via supported setup, observe changed metric and timestamp, reload.


### Expected results

1. Fresh Overview identifies the local console and explains the empty team inventory.
2. The first-tool action reaches the documented path; cancel leaves inventory unchanged.
3. Machine and missing-path metrics agree with the seeded records and their actual state.
4. A single-result filter and no-match state are distinguishable; clearing restores the records.
5. The repaired fixture changes the relevant metric and freshness timestamp after refresh and reload.

### Negative / recovery cases

- Apply a no-match filter and clear it; inventory reappears instead of being mistaken for an empty installation.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Fresh empty state explains that Manager is running but no agents are enrolled.
- Overview metrics are truthful and meaningful, findings name concrete next action.
- Filter and recovery preserve inventory and update status.

### Fail criteria

- False green, empty-state dead end, filters dominate, resource totals contradict source or filters look like missing data.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty and populated Overview, filter/no-match and resolved finding screens.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-04: Agents logical grouping

**User job:** See agent dependencies

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of two synthetic agent profiles

**Severity:** P1

### Preconditions / fixtures

- Two named test profiles on distinct machines with one shared enrolled test service.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Agents and locate each known profile; verify name, kind, machine and observed/control state.
2. Inspect first profile’s resource groups and the shared service; compare second profile’s resources.
3. Follow one missing-path finding to the exact machine/resource and documented repair guidance.
4. Open shared service action and cancel; verify impact context is sufficient and service unchanged.
5. Refresh and return after fixture repair, ensuring resource identity/finding still matches.


### Expected results

1. Known profiles show their fixture names, kinds, machines and observation/control labels.
2. Each profile’s resource groups and the shared service match the seeded associations.
3. The missing-path finding identifies the correct machine and resource with documented repair guidance.
4. The action identifies its shared-service impact; cancel leaves the service unchanged.
5. After repair, refresh retains the same resource identity and reports its current finding state.

### Negative / recovery cases

- Cancel a shared-service action and verify both profiles still report the unchanged service.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Logical agent vs service/native identity clear; correct grouping and shared impact visible.
- Finding can be traced to exact resource, owner and next action.
- Cancel and refresh preserve correct profile identities and no accidental control.

### Fail criteria

- Resources assigned to wrong agent/machine, finding disappears without repair, or user cannot tell shared service impact.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Agent detail for both profiles, shared resource ID, cancel and updated finding.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-05: Machines reporting

**User job:** Know machine reachability

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of local and remote fixture machines

**Severity:** P0

### Preconditions / fixtures

- Local and authorized remote test machine enrolled using supported host identity; one disconnected fixture.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Machines; compare local/remote names, reported address, last observed time and status.
2. Select Add machine; enter harmless test host via supported UI and inspect required owner/identity fields and validation.
3. With fixture authorization enroll and refresh; verify stable machine record, independent of hostname display.
4. Disconnect test machine normally, wait documented refresh interval, verify stale vs unavailable state and reason.
5. Reconnect and refresh; confirm same record returns reporting, no duplicate or false ready.


### Expected results

1. Machine names, addresses, observation times and statuses match the local and remote fixtures.
2. The supported form identifies required owner and host identity fields and validates input.
3. The approved enrollment creates one stable machine record with its displayed identity.
4. Disconnect produces the documented stale or unavailable state and reason after the observation interval.
5. Reconnect returns that same record to reporting without a duplicate or unsupported readiness claim.

### Negative / recovery cases

- Disconnect the second fixture and refresh; the machine is stale or unavailable rather than falsely healthy, then reconnects under the same ID.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Machine identity/last-known state and next repair step clear.
- Successful supported enrollment visible and remote status agrees with actual fixture.
- Disconnect/reconnect preserves stable record; absent observation not labeled healthy.

### Fail criteria

- Unexplained offline state, wrong target, duplicate machine, unsupported enrollment guessed, or stale reported as fresh.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Machine rows before/after enroll, disconnected reason, timestamps and recovery.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-06: Storage view

**User job:** Inspect storage safely

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of synthetic storage resources

**Severity:** P1

### Preconditions / fixtures

- Test machine with one owned existing path, one harmless missing path and empty storage configuration.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Storage with empty fixture and identify how to register a supported resource.
2. On populated fixture verify machine, path, existence/free-space observation and scope labels against known test values.
3. Search existing path and missing path; no-match clear action restores records.
4. Follow missing path finding to exact resource and safe fix guidance; do not create arbitrary host paths.
5. Correct the fixture through documented registration or local owner action and refresh, compare status and timestamp.


### Expected results

1. The empty Storage view identifies its supported registration path or documentation.
2. The populated observation identifies the fixture machine, path, free space/existence and scope accurately.
3. Search returns matching records and a no-match state; clearing restores the list.
4. The missing-path finding opens its exact resource and safe repair guidance.
5. The documented correction changes the observed status and freshness timestamp on refresh.

### Negative / recovery cases

- Search a missing path and then clear the filter; the exact finding remains linked and unrelated records return.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Capacity/path observations clear, machine and status distinguished from control.
- Filters/empty state actionable; missing path has concrete next step.
- Fix updates the exact resource without affecting other records.

### Fail criteria

- Raw path with no next action, conflated missing/unobserved, empty data mistaken for zero capacity, or secrets in path evidence.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty view, known resource/path existence, filter and repaired status.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-07: Containers view

**User job:** Observe/control enrolled containers

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Read-only observer and authorized test-container operator

**Severity:** P0

### Preconditions / fixtures

- Rootless supported test container runtime, one enrolled read-only fixture and one controlled disposable container where explicitly permitted.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open empty Containers view, identify how it is populated and whether observation/control are available.
2. Open read-only enrolled container and compare status with actual fixture engine; verify no mutation control offered.
3. For explicitly controlled test container, open supported lifecycle action; inspect exact name/machine/effect, cancel and verify no change.
4. If authorized, perform harmless lifecycle operation on test container and confirm actual engine state, not dashboard prediction.
5. Refresh after container is stopped or unavailable and recover; record status freshness and explanation.


### Expected results

1. The empty view explains enrollment and distinguishes observation from available control.
2. The read-only record matches the fixture engine and offers no unauthorized mutation control.
3. The lifecycle preview names the exact container, machine and effect; cancel leaves it unchanged.
4. The authorized fixture operation produces the corresponding actual engine state.
5. Stopping and restoring the fixture yields understandable status and freshness changes.

### Negative / recovery cases

- Cancel a controlled fixture action and confirm engine state is unchanged; the read-only resource offers no mutation control.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Observed vs controlled containers distinguished; exact resource confirmation and cancellation clear.
- Authorized fixture action reflected by actual runtime state and Manager observation.
- Missing runtime/registration labeled, not claimed empty fleet.

### Fail criteria

- Observe-only control exposed, wrong target ambiguous, cancel changes state, or healthy status contradicts actual engine.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Container list/detail, role distinction, cancel and authorized fixture outcome, engine-state receipt.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-08: Services view

**User job:** Understand running vs enrolled services

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of a controllable disposable service

**Severity:** P0

### Preconditions / fixtures

- One real enrolled Linux user service with control enabled, one observational resource, and foreground/non-enrolled app.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Services and compare supported resource type, service name/machine and observation state with actual service manager.
2. Locate foreground or non-enrolled app in applicable view; confirm zero service rows is not treated as no running processes.
3. Open controlled fixture restart dialog, inspect exact target and shared dependencies, cancel and confirm no change.
4. With permission restart only test service and verify actual service status then native app first operation.
5. Stop or disconnect fixture and refresh state; restore and confirm same enrollment.


### Expected results

1. Service rows identify the actual enrolled service, machine and observed state.
2. A foreground or non-enrolled process is not falsely represented as an enrolled service.
3. The restart dialog names the target and shared impact; cancel does not change it.
4. The authorized restart is confirmed by the service manager and a native app operation.
5. Disconnect or stop changes the observation; restoration returns the same enrollment.

### Negative / recovery cases

- Cancel a restart and verify the service was not restarted; only an independently approved fixture restart changes its state.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Enrolled/observed/reachable/controlled and foreground distinctions clear.
- Cancel is no-op, approved restart exact and native app responds after it.
- Failed/stale state visible without false green.

### Fail criteria

- Wrong service selected, unexplained zero count, restart advertised without permission, or process status mistaken for app health.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Service list/detail, exact target and cancel receipt, service status and native app response.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-09: Applications handoff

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

## MGR-UI-10: Software catalog/install

**User job:** Install/configure/verify products

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner staging a disposable package

**Severity:** P0

### Preconditions / fixtures

- Exact released vs source Manager; owner-staged supported Linux artifact with manifest and checksum, another missing/unsupported product.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Software catalog (or legacy Setup), note local/selected machine, product status and release/source maturity.
2. Select supported staged release, inspect version/platform/path, preview exact package, cancel and verify no installation receipt.
3. After explicit fixture consent apply package install; compare actual installed executable/digest and record receipt.
4. Open installed product; follow real configure/start/sign-in and first-use steps; record manual setup vs Manager action separately.
5. Select unsupported platform/missing artifact and verify actionable refusal; repeat check on existing install without duplicate mutation.


### Expected results

1. The catalog identifies the selected host, product state and release/source maturity.
2. The preview names the supported package, version, platform and path; cancel creates no receipt.
3. The approved fixture install receipt matches the actual executable and digest.
4. Configuration, startup, sign-in and first use are verified independently of package installation.
5. Unsupported or missing artifacts produce a useful refusal without duplicating an existing install.

### Negative / recovery cases

- Choose a missing artifact or cancel its preview; no receipt or replacement binary appears and the existing install remains intact.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Catalog, staged, installed, configured, running and first use separately observable.
- Receipt version/digest/target matches actual artifact, user sees prerequisites and next step.
- Unsupported or missing package explicit; cancel no-op, existing install not overwritten silently.

### Fail criteria

- Installed falsely ready, wrong host/asset/version, no prerequisite, unexplained disable or unauthorized acquisition.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Software catalog, preview/cancel, verified receipt, actual app first result, unsupported reason.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-11: MCP Registry

**User job:** Enroll MCP servers

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager, MCP fixture server

**Role:** Registry owner and fixture server operator

**Severity:** P1

### Preconditions / fixtures

- Local registered fixture MCP server using supported documented transport; separate port-only resource; no external tool effect.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open empty MCP Registry; identify enrollment action or explicit documentation.
2. Register approved local test server with correct resource type, inspect validation and exact scoped identity.
3. Open registry detail and compare observed port and documented protocol verification, record tools only if app explicitly verifies them.
4. Stop fixture server and refresh; distinguish unavailable from missing/unknown verification.
5. Restore server and confirm observed status with a harmless supported capability check, not just port reachability.


### Expected results

1. The empty registry identifies supported enrollment or directs the user to documentation.
2. The approved server is registered under the intended local identity and resource type.
3. Detail matches the observed port; tools are claimed only when protocol verification actually reports them.
4. Stopping the fixture is shown as unavailable rather than a verified capability result.
5. Restoration is followed by both an updated observation and a real supported capability check.

### Negative / recovery cases

- Stop the test server; refresh reports unavailable or unverified rather than asserting its tools are ready.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Empty state points to a supported enrollment route; server identity and transport clear.
- Port reachability is not claimed protocol/tool readiness without actual proof.
- Failure and recovery status match known fixture.

### Fail criteria

- Registry dead end, port status mislabeled MCP ready, wrong host/transport, or stale proof displayed as fresh.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty view, registration preview, protocol/port distinction, stopped/recovered resource state.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-12: Hermes view/discovery

**User job:** Enroll Hermes profiles

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager, Hermes

**Role:** Owner of a disposable Hermes profile

**Severity:** P1

### Preconditions / fixtures

- Supported enrolled Hermes fixture profile and shared gateway; actual version and available plugin operations documented.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Hermes view empty, identify manual enrollment/discovery instructions before any action.
2. Enroll an explicitly selected fixture profile via supported path, compare reported identity and service dependencies.
3. Inspect plugins list and available lifecycle controls; distinguish installed, enabled configuration and actually loaded runtime state.
4. For fixture-only supported plugin control, preview exact plugin/impact; cancel; if permission granted, apply and verify separate runtime restart if documentation requires.
5. Refresh profile and shared gateway status; compare source state and no unintended changes to unrelated agents.


### Expected results

1. The empty Hermes view explains the supported enrollment or discovery path.
2. The selected fixture profile and service dependencies match their actual identity.
3. The view distinguishes installed plugins, enabled configuration and runtime-loaded state where reported.
4. The preview names the plugin and impact; cancel is a no-op and an approved change includes any required restart.
5. Refresh reflects the source state and unrelated agent records remain unchanged.

### Negative / recovery cases

- Cancel the fixture plugin preview; enabled configuration and unrelated profiles remain unchanged.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Profile and shared dependencies clear; discovery/enrollment explicitly approved.
- Plugin configuration vs active runtime truth distinct; unsupported removal/disable not implied.
- Cancel no-op and approved change scoped to fixture, user knows restart requirement.

### Fail criteria

- Jargon empty state, invisible shared impact, unverified plugin status or change without explicit target.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Hermes profile and resource screenshots, plugin status and actual supported control outcome.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-13: OpenClaw view

**User job:** Enroll OpenClaw safely

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager, OpenClaw

**Role:** Owner of a disposable OpenClaw profile

**Severity:** P1

### Preconditions / fixtures

- One supported non-production OpenClaw profile/service and one unregistered fixture; release/source capability recorded.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open empty OpenClaw view, identify docs/first enrollment action; no phantom discovery.
2. Enroll supported selected fixture profile and record id, host and service evidence.
3. Inspect profile details and service status, compare actual process/reporting, follow known warning repair link.
4. Stop/restart only disposable service using appropriate authorized path; verify status then actual agent readiness separately if supported.
5. Refresh, filter and reopen profile; verify status and record remain stable.


### Expected results

1. The empty view gives the supported enrollment or documentation path without phantom profiles.
2. The selected fixture has the recorded profile ID, host and service evidence.
3. Details match the actual service observation and any warning points to its documented repair.
4. The authorized fixture restart changes observed service state; readiness is checked separately where supported.
5. Refresh, filtering and reopening preserve the same profile and current status.

### Negative / recovery cases

- Stop the test service and refresh; its profile remains identifiable with an unavailable observation until restored.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Empty state and next action clear; profile/service ownership visible.
- Observed state matches fixture and readiness is not inferred solely from process.
- Repair, refresh and record identity preserved.

### Fail criteria

- No enrollment guidance, aliases mistaken for real profiles, false ready or hidden warning.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty/populated view, profile ID, actual service and repair result.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-14: Activity scope

**User job:** Audit Manager actions

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Fixture operator reviewing audit activity

**Severity:** P1

### Preconditions / fixtures

- Seed Manager fixture operations: one success, cancel, failure and unresolved external/native item.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Activity and identify Manager-only versus other linked product evidence scope.
2. Perform a benign documented fixture operation; record exact object/actor and success receipt.
3. Cancel a preview and observe no mutation; record whether cancel is auditable per build.
4. Filter outcome/time/machine, open exact failure detail and correlate to known fixture reason.
5. Refresh/export if supported, inspect redacted outcome and reopen link; verify no raw secret and scope label.


### Expected results

1. Activity labels Manager-owned evidence separately from linked product activity.
2. The benign operation has an identifiable actor, object and actual receipt.
3. Cancel produces no mutation; the build’s actual audit treatment of cancellation is recorded.
4. Filters locate the specific fixture failure and its matching reason.
5. Refresh or supported export preserves the scope and redacts secrets while the link remains usable.

### Negative / recovery cases

- Cancel a preview and inspect the documented audit treatment; no mutation receipt or secret appears.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Actor, target, outcome, time and scope understandable for each supported record.
- Filter and drilldown match actual fixture operations; cancellation not represented success.
- Export if provided preserves meaning and redaction.

### Fail criteria

- Jargon/ambiguous scope, success without operation receipt, hidden failure, secret in view/export.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Activity records and exact fixture receipts, filter/empty state, sanitized export if supported.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-15: Vault UI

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

## MGR-UI-16: Setup tasks

**User job:** Generate valid setup

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of a disposable setup target

**Severity:** P0

### Preconditions / fixtures

- Fresh local fixture and supported profile/application kinds; one invalid harmless port/path value.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Setup and choose a specific user job, machine and supported component. Inspect defaults and labels.
2. Enter invalid test path/port or unsupported kind only through ordinary form; verify clear field error and no applied config.
3. Correct details and inspect generated preview/diff; validate using documented operation. Cancel once and compare prior inventory.
4. Approve validated fixture-only change, then reload records and verify exact new enrollment matches preview.
5. Open target app/service and check actual first operation independently; distinguish policy accepted from running.


### Expected results

1. Setup identifies the chosen job, machine, component and actual defaults.
2. The invalid path, port or kind receives a field-level explanation with no applied configuration.
3. The corrected preview validates and its diff matches the intended change; cancel preserves inventory.
4. The approved fixture enrollment matches the preview after reload.
5. A native operation separately establishes whether the target actually runs.

### Negative / recovery cases

- Enter an invalid fixture path or port; the field error appears and no configuration is applied.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Form offers supported kinds, exact target, normalized URL and actionable field errors.
- Generated policy accepted; preview/cancel/apply and validation explicit.
- Resulting resource matches intended fixture, actual service/app result separate.

### Fail criteria

- Invalid policy generated, hidden apply, incorrect defaults/target, cancel changes state, or accepted policy called usable app.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Setup options, invalid form, diff/validation/cancel/apply receipts, resultant resource.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-17: Health consistency

**User job:** Trust status across pages

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager and enrolled fixture service

**Role:** Operator of a synthetic health failure

**Severity:** P0

### Preconditions / fixtures

- One enrolled fixture with actual working state, then known missing path or stopped service; multiple relevant Manager views.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Overview, Agents, Machines, Services and Applications for exact fixture identity; capture state and timestamps.
2. Introduce harmless fixture failure by stopping test service or using documented missing path state.
3. Refresh relevant views, compare expected observed/unavailable/stale reason and ensure path finding stays linked to exact record.
4. Repair via documented authorized fixture step, independently check native response.
5. Refresh all views after repair; verify each status describes its scope/freshness and no unresolved finding lost.


### Expected results

1. Each view identifies the same fixture and its observation scope and timestamp.
2. The harmless stop or missing-path condition is present in the fixture source.
3. Refreshed views show the appropriate observed, stale or unavailable reason against the correct record.
4. The documented repair succeeds and the native response independently confirms recovery.
5. All refreshed views describe their own current scope and retain any unresolved finding.

### Negative / recovery cases

- Stop the fixture service and compare all relevant views; none may continue to claim current healthy state without a stale label.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Consistent identity across pages, status scoped to observation/control/readiness and timestamp.
- Cause and next action describe actual failure; repair independently verified.
- No contradictory green without reason; historical finding remains traceable where supported.

### Fail criteria

- Overview red and Applications green with no explanation, generic error, unobserved labeled ready, or hidden unresolved finding.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Same resource before/broken/repaired across views, corroborating native response and times.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-18: Filters search saved scopes

**User job:** Find resources at scale

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Signed-in inventory observer

**Severity:** P2

### Preconditions / fixtures

- Seed 12 fixture resources on two named machines; one distinctive match, one no-match query.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open unfiltered view, record total and known resource ID.
2. Search distinctive term, verify expected count/resource, then apply specific machine/status filter.
3. Search no-match, confirm empty copy distinguishes filters from no inventory and offers clear/reset.
4. Clear filters, confirm initial resource and count restored; if supported save/restore scope.
5. Reload/back or open detail and return, check retained scope as documented; repeat mobile filters.


### Expected results

1. The unfiltered count includes the known fixture resource.
2. Search and machine/status filters return the expected record and count.
3. No-match copy attributes the result to filters and offers a clear or reset action.
4. Clearing restores the original records and count; supported saved scope restores the same selection.
5. Reload, back and detail return follow the documented scope behavior, including on mobile.

### Negative / recovery cases

- Use a no-match query and clear it; the empty state explains the filter and restores the prior known record.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Visible active criteria, result counts and clear/reset; known record never disappears from underlying inventory.
- Scope persistence explained and correct, back/detail navigation not misleading.
- Mobile filter controls reachable.

### Fail criteria

- No-match looks data loss, filters invisible, wrong machine filter, unexpected reset or blocked clear action.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Unfiltered/match/no-match/cleared views, resource ID, mobile filters.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-19: Dialogs confirmations

**User job:** Avoid destructive mistakes

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Authorized fixture operator using keyboard

**Severity:** P0

### Preconditions / fixtures

- One disposable controlled service and documented supported configuration operation; other resources read-only.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open a supported fixture action, inspect dialog name, exact target, impact and cancel control.
2. Cancel using visible control, confirm no receipt of mutation and focused control returns.
3. Use keyboard Escape if supported, repeat confirmation and verify dialog can be reviewed at compact viewport.
4. With explicit fixture consent apply only the benign selected action; compare actual state and Manager receipt.
5. On a read-only resource check visible disabled/unavailable explanation; refresh and ensure no misleading pending state.


### Expected results

1. The dialog names the selected target, impact and cancellation control.
2. Cancel creates no mutation receipt and returns focus to the invoking control.
3. Supported Escape and compact-layout review preserve the ability to inspect or cancel the action.
4. The approved benign action yields matching real state and Manager receipt.
5. Read-only resources explain unavailable controls and refresh shows no false pending action.

### Negative / recovery cases

- Cancel the named action by its visible control or supported Escape; source state stays unchanged and focus returns appropriately.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Exact effect/target/approval visible and accessible; cancel no-op.
- Approved test operation outcome independently confirmed and audit understandable.
- Focus restored and unsupported actions clear.

### Fail criteria

- Vague native dialog, accidental mutation on cancel, duplicate action, wrong target, or unavailable control with no explanation.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Dialog and focus before/cancel/approved, actual fixture state and Activity receipt.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-20: Loading stale disconnected

**User job:** Know freshness

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Operator of a deliberately slow or disconnected fixture

**Severity:** P0

### Preconditions / fixtures

- Actual running Manager and one disposable reporting resource; controlled test network/service outage only.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open known working state, note last successful observation and fixture baseline.
2. Refresh during deliberately slow fixture response and observe loading state without claiming empty/healthy.
3. Stop or disconnect only fixture remote resource, wait normal observation interval, record unavailable/stale message and timestamp.
4. Restore connection and refresh; confirm fresh observation of same record; no duplicate status or blank view.
5. Repeat a failed Manager-side read using approved local fixture or ordinary network disconnect; recover and inspect prior draft/session policy.


### Expected results

1. The baseline identifies the last successful observation and the known fixture state.
2. A slow refresh shows loading without presenting an empty or healthy result as current.
3. Disconnection shows a stale or unavailable message with relevant freshness information.
4. Reconnection refreshes the same record without duplicates or a blank view.
5. A failed Manager-side read exposes recovery and retains the documented draft/session behavior.

### Negative / recovery cases

- Disconnect the fixture after a known observation; show stale/unavailable state and timestamp rather than a new healthy result.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Loading, filtered-empty, stale and unavailable clearly distinct.
- Old data carrying age never treated as fresh; retry/repair path visible.
- Recovery preserves records and communicates session/draft behavior.

### Fail criteria

- Unexplained white screen, stale looks current, loading presented as zero, recovery duplicates records or silently loses draft.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Timed baseline/loading/stale/offline/recovered capture, observed fixture condition.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-21: Mobile Manager

**User job:** Decide/repair from phone

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Authorized fixture owner on compact viewport and phone

**Severity:** P1

### Preconditions / fixtures

- Actual running console, desktop and emulated 390x844, 411x814, 749x654; physical phone separately over authorized remote route.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Sign in on desktop and compact viewport, confirm visible Overview and menu without clipped primary controls.
2. Open Agents, Applications, Setup and Vault; inspect filters/tabs/dialogs and reach primary action for each.
3. Complete harmless supported fixture setup/review task, then cancel another dialog; check keyboard open and touch target usability.
4. Rotate/resize or unfold, verify current page and draft remain according to documented contract.
5. On actual phone over authorized private path repeat primary navigation and one action; label physical vs emulated result.


### Expected results

1. Desktop and compact sign-in reach an unclipped Overview and usable menu.
2. Each named view exposes its supported filters, tabs, dialogs and primary action.
3. The harmless fixture task completes and a separate cancel is a no-op with usable touch controls.
4. Resize or rotation preserves the current page and draft as documented.
5. The authorized phone reaches the same supported navigation and action; device evidence is labeled separately.

### Negative / recovery cases

- Cancel a compact-screen dialog; no fixture mutation occurs and the current page remains navigable with the keyboard open.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- No document-level overflow hides controls, touch menu/actions reachable.
- Focus and draft behavior clear after resize/keyboard, supported primary operation succeeds.
- Physical device proof separate from simulated viewport.

### Fail criteria

- Menu shifts action off-screen, keyboard hides submit, unintended action, lost input, or emulated screenshot claimed physical.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Desktop/three emulated viewports, actual phone screenshot if available, device/keyboard state and action result.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-22: Keyboard and screen reader

**User job:** Operate without mouse/vision

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Keyboard-only fixture user and screen-reader tester where available

**Severity:** P1

### Preconditions / fixtures

- Actual console and fixture form/dialog/status with keyboard and assistive technology where available.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Start sign-in via keyboard only; verify focus visibility and meaningful field names.
2. Tab through Overview navigation to selected resource detail; record order and contextual button labels.
3. Open fixture confirmation dialog, Tab across controls, Escape/cancel; verify focus returns to invoking control.
4. Trigger benign validation error/status update, inspect visible and screen-reader announcement once; correct and submit test form.
5. Refresh/re-render while control is focused, verify predictable focus and continued keyboard task completion.


### Expected results

1. Keyboard sign-in exposes visible focus and meaningful field names.
2. Tab order reaches navigation and the intended detail with contextual button names.
3. The dialog is operable by keyboard and cancel or Escape returns focus to its opener.
4. Validation and status are visible and announced where supported; the corrected fixture form submits.
5. Refresh or rerender leaves focus predictable enough to continue the keyboard task.

### Negative / recovery cases

- Trigger a required-field error and cancel a dialog; the message is discoverable and focus returns without applying a change.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Primary task keyboard-completable; names convey exact role/resource and no focus trap.
- Error/status changes readable and announced where tested, focus remains visible.
- Cancel restores meaningful focus; rerender stable.

### Fail criteria

- Unlabeled duplicate controls, unreachable action, focus loss/trap, status only color or repeated announcements.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Keyboard path, focus screenshots, accessibility observations, labeled dialog and status.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-23: Theme contrast motion

**User job:** Use in dark/light/forced colors

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Keyboard user testing supported themes and accessibility settings

**Severity:** P2

### Preconditions / fixtures

- Actual running console, supported theme(s), OS reduced-motion/forced-colors modes and known state chips.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Capture default theme Overview and detail with health chips; inspect text contrast and focus.
2. Switch supported theme or OS preference, compare same fixture state; record unsupported theme honestly.
3. Check enabled/disabled buttons, input errors, chart/status legend and color-independent text.
4. Enable reduced motion and forced-colors/high-contrast if supported, repeat keyboard and dialog action.
5. Zoom browser to 200%, verify content/main action reflows and status remains readable.


### Expected results

1. The default Overview and detail show readable text, health labels and focus indicators.
2. Supported theme or OS changes preserve the same fixture state; unsupported options are recorded.
3. Enabled, disabled, error and status states have readable text or legends in addition to color.
4. Supported reduced-motion and high-contrast modes retain keyboard and dialog operation.
5. At 200% zoom the content reflows and the main action and status remain readable.

### Negative / recovery cases

- With supported high-contrast or reduced-motion settings, a disabled action remains distinguishable and cannot be activated.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Text, focus and status readable in supported modes; no color-only meaning.
- Reduced-motion/forced-color and zoom do not hide required operations.
- Actual screenshots compared against same fixture/build, not mockups.

### Fail criteria

- Focus disappears, disabled state indistinguishable, contradictory colors, unreadable labels, action lost on zoom.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Same-screen captures by theme/mode, contrast and focus observations, zoom action.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-24: Long content and many rows

**User job:** Scan real fleet data

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Inventory observer using seeded long-content fixtures

**Severity:** P2

### Preconditions / fixtures

- At least 100 disposable enrolled resource records using documented fixture setup, long Unicode names, paths and URLs.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open main list at baseline and seeded scale; record count and visible first action.
2. Find long name/path record by exact search and machine filter, confirm stable identity and copyable ID.
3. Inspect table/detail at desktop width; ensure truncated text has readable detail without swallowing action.
4. Repeat compact/mobile menu/filter and scroll; verify intended scroll region and accessible action.
5. Open record, return, clear filters, refresh data; confirm known records remain and timestamps clear.


### Expected results

1. Baseline and seeded counts are recorded with the main action visible.
2. Exact search and machine filtering identify the intended long-name record and copyable ID.
3. Desktop detail exposes full truncated content without covering the action.
4. Compact navigation and the intended scroll region keep the same action reachable.
5. Returning, clearing and refreshing retains the known records and understandable freshness information.

### Negative / recovery cases

- Search for an absent long identifier and clear the filter; the known record and action return without clipping or data loss.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Records discoverable under realistic density; long content readable through accessible details and stable IDs.
- No document-level overflow hides key controls; filters and scroll behave predictably.
- Returning/refreshing preserves or explicitly resets scope without record loss.

### Fail criteria

- Long labels obscure controls, wrong result, impossible copy/inspect, misleading pagination/no-match or overflow.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Seed counts, long-name record ID, desktop/mobile list and detail, filter and clear capture.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
