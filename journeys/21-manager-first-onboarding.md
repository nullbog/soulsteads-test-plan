---
type: "Test Journey"
title: "Manager-first onboarding"
description: "Soulsteads test plan concept: Manager-first onboarding."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/21-manager-first-onboarding.md"
---

# Manager-first onboarding

## MGR-ONBOARD-01: Manager page decision

**User job:** Decide if Manager is right first install

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Agent Manager

**Role:** First-time fixture owner and unprompted tester

**Severity:** P1

### Preconditions / fixtures

- New tester, public umbrella site/repository and Manager README at recorded public URLs; no coaching.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Show first screen for five seconds; ask tester to describe purpose and audience in their words
2. Ask them to identify whether Manager or Messaging is the right start for a single-chat vs fleet job
3. Follow Manager link and locate service install, version/platform and OS prerequisites
4. Ask them to distinguish local console from enrolled machines/agents; record uncertainty and exact page location
5. Ask them what first success looks like before installing, then compare answer with guide


### Expected results

1. The tester describes the page purpose and audience in their own recorded words.
2. The tester identifies an appropriate start for the chat and fleet jobs, or the confusion is recorded.
3. The linked Manager material exposes the service path, version, platform and prerequisites.
4. The tester distinguishes the local console from enrolled machines and agents, with uncertainty recorded.
5. The stated first-success expectation can be compared to the guide’s actual outcome.

### Negative / recovery cases

- If the tester chooses the wrong product, record the misleading page location and whether the documented link lets them recover without coaching.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Tester identifies fleet operator purpose and an appropriate starting product
- Service and CLI-only outcomes, release status, platform fit and limitations are discoverable
- First action and expected console state are explainable without developer help

### Fail criteria

- Hero implies automatic discovery or universal installation
- Tester selects wrong route or cannot tell prerequisite/outcome
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Actual site/README URL, screenshots, anonymized tester answers, click/time and unresolved questions.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-02: Install path outcomes

**User job:** Choose service, CLI-only, Homebrew, package, or source

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Host owner using separate disposable install fixtures

**Severity:** P0

### Preconditions / fixtures

- Fresh supported Linux account and supported macOS desktop fixture; current public install guide, exact release manifest and CLI path.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read service, CLI-only, Homebrew, archive and source paths without executing
2. For each, make a table predicting installed executable, started service, state and sign-in outcome
3. Copy the published curl service command and confirm source URL and arguments; record exact displayed variant
4. On separate disposable account run approved service path and inspect receipt and actual local console
5. Run CLI-only path in another fixture and observe no promised service; compare with predicted outcomes


### Expected results

1. Each documented path describes its executable, service and state implications before execution.
2. The prediction table distinguishes service startup, binary-only installation and sign-in for each path.
3. The recorded command matches the displayed official source and arguments.
4. The service receipt and opened console match the selected fixture install.
5. The separate CLI-only fixture has the expected executable and does not claim a running service.

### Negative / recovery cases

- Run CLI-only installation separately and verify that its receipt does not claim a running service or ready console.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Path labels describe binary versus service, source versus release before command
- Service receipt and actual running console correspond to chosen path
- CLI-only produces correct executable without falsely claiming console ready

### Fail criteria

- Website/README paths inconsistent, hidden compile/sudo need, wrong binary or service side effect
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Comparison table, exact command, sanitized receipts and actual service/CLI state for each test lane.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-03: Preflight fit

**User job:** Fail early with fix

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Host owner on supported and intentionally unsupported fixtures

**Severity:** P1

### Preconditions / fixtures

- Clean supported normal user session, unsupported arch/glibc or absent user service manager fixture, occupied test port; simulate safely in isolated hosts.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Check documented requirements and known-good host before download
2. Run supported preflight and note platform, home and required tools are accepted
3. Use separate fixture with unavailable user service manager or unsupported platform; observe precise failure and no state written
4. Use fixture with occupied test port; observe reason and proposed non-destructive correction
5. Resolve only that fixture prerequisite or choose documented CLI-only path, retry and verify receipt


### Expected results

1. The host’s OS, architecture, runtime and user-session prerequisites can be compared with the documented requirements.
2. Preflight reports the accepted platform, home and required tools.
3. The unsupported fixture reports the specific blocker and leaves no unexpected state.
4. The occupied port is identified with a non-destructive correction.
5. The corrected or CLI-only path produces its documented receipt without global changes.

### Negative / recovery cases

- Use an unavailable user service manager; preflight names the blocker and leaves no unexpected service, then the documented alternative can be tried.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Preflight communicates exact supported OS/arch/glibc and user session
- Failure occurs before unexpected state or reports exact work already done and safe repair path
- Corrected fixture succeeds without sudo or global host changes

### Fail criteria

- Generic error, unsupported host unexpectedly mutated, busy port silently replaced, or remediation says weaken isolation
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Platform/prerequisite matrix, sanitized console errors and before/after file/service inventory.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-04: Service install success

**User job:** Install and start private console

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Host owner and first console operator

**Severity:** P0

### Preconditions / fixtures

- Fresh ordinary test user on supported release platform, no installed Manager, approved public script and release digests.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Copy exact official curl service command after reviewing script and expected outcome
2. Run on clean fixture and capture elapsed time plus visible success receipt; absent receipt is not success even if pipeline returns zero
3. Verify installed executable and running service path/digest against release, state and printed local URL
4. Open printed URL on actual browser and complete the version-appropriate access-key or owner sign-in
5. Open Machines and verify local/console. Restart test service through documented owner path and check original state


### Expected results

1. The copied command identifies the intended official service installation.
2. The fixture reports a visible success receipt and elapsed time; an absent receipt remains unverified.
3. Executable path and digest, service, state and URL match the selected release.
4. The printed local URL opens the actual console and accepts the supported first sign-in.
5. Machines shows the local console; restarting preserves the original state.

### Negative / recovery cases

- Interrupt the disposable installation before the success receipt; do not count a zero pipeline status as installation, and inspect any reported partial state.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Exact public release installed without checkout, compiled source or sudo
- Actual console ready and correct first sign-in; local/console visible, no invented enrolled agents
- Restart preserves state and exposes clear next steps

### Fail criteria

- Wrong release, empty/failed stream counted successful, service not running or credential unavailable, duplicate state
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted command output, installed/running path/digest, blank auth and local-console screenshots, elapsed time.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-05: Owner enrollment

**User job:** Create owner login safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** First-owner fixture operator

**Severity:** P0

### Preconditions / fixtures

- Fresh exact source build supporting owner enrollment; separate published legacy-key lane; disposable host-only code and existing account fixture.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open blank first-owner screen, check wording and instructions for obtaining local one-time proof
2. Use documented host command to issue code privately; create chosen or generated fixture credentials
3. Observe normal login after enrollment; sign in and verify local console identity
4. In isolated pending fixture exercise ordinary wrong, expired or reissued code input; show clear recovery, then use valid code once
5. Sign out, relogin and restart same state; existing account remains and setup cannot reset it


### Expected results

1. The first-owner screen explains the required host-local proof on a supporting build.
2. The private command issues a fixture code and the selected account can be created.
3. Normal owner sign-in reaches the local console after enrollment.
4. Wrong, expired or replayed proof is refused with recovery guidance; valid proof works once.
5. Sign-out, relogin and restart retain the existing account without reopening owner setup.

### Negative / recovery cases

- Submit an expired or replayed fixture enrollment proof; it is rejected without replacing the owner, and a fresh supported proof can complete pending setup.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Code-first form and host-owned instructions only on supporting build
- Incorrect/stale proof refused with useful next step; valid enrollment is single-use
- Normal owner login persists and existing key/API paths remain documented

### Fail criteria

- Source-only enrollment presented as released, proof reused, unclear credential type, existing owner changed or signed-out state leaks
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Blank screens, sanitized attempt outcomes, local-console account state, logout/relogin/restart. No credentials recorded.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-06: Legacy access-key sign-in

**User job:** Sign in to older install

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Manager

**Role:** Owner of a legacy access-key fixture

**Severity:** P1

### Preconditions / fixtures

- Actual current published legacy-key Manager (record exact asset digest; currently v0.2.0 path) in fresh test state; separate owner-enrolled source fixture only when supported.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open access-key install
2. Find key help
3. Wrong key then correct key
4. Opt into owner account if offered


### Expected results

1. The installed build shows its access-key sign-in screen.
2. Help identifies the documented private key location and recovery route.
3. An incorrect key is rejected and the correct fixture key reaches the console.
4. If the build offers owner enrollment, its opt-in flow and resulting session are identified.

### Negative / recovery cases

- Enter incorrect disposable key via normal supported UI, verify reason and where to obtain host proof; retry once with correct key privately. If optional owner migration offered, inspect preview/cancel, no real credential replacement.

### Pass criteria

- Key location/recovery clear
- Session behavior clear

### Fail criteria

- Wrong-key dead end

### Blocked criteria

- Required local owner-issued key or exact legacy build unavailable; owner-code lane is separately qualified and not assumed published.

### Evidence

- Blank login/help, wrong-key feedback without value, signed-in local resource, session behavior, optional migration availability/cancel.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out, stop disposable service and retain screenshot with no secrets.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-07: Empty console first action

**User job:** Add first team tool from empty state

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** First-time signed-in owner

**Severity:** P1

### Preconditions / fixtures

- Just-installed version appropriate signed-in console with only local resource, no remote enrollments.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Overview; record visible copy and primary first action before scrolling
2. Open Machines and Agents; verify local console and no invented profile count
3. Follow first-team-tool CTA or documented Setup/Software link and identify next fields
4. Cancel from the setup preview, verify original inventory remains
5. Use keyboard and compact screen to reach same next action; note if any unsupported UI route requires CLI


### Expected results

1. Overview distinguishes a running Manager from an empty team inventory and offers a next action.
2. Machines identifies the local console and Agents does not invent a profile.
3. The CTA or documented link reaches a supported first-tool path and its required fields.
4. Cancel returns to unchanged inventory.
5. The same next action is reachable by keyboard and compact layout; CLI-only gaps are recorded.

### Negative / recovery cases

- Cancel the first-tool preview and return to Overview; the original local console and empty inventory remain unchanged.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Fresh state explains running Manager vs no enrolled agents
- Next action names useful first product and supported path
- Cancel/return and mobile navigation keep correct empty inventory

### Fail criteria

- Fresh console looks broken/ready for all apps, hidden or misleading CTA, wrong first profile required
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Empty Overview, Machines, Agents, next action and cancel/return desktop and mobile.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-08: Register Workboard

**User job:** Connect first shared board

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Workboard

**Role:** Manager owner and Workboard owner

**Severity:** P0

### Preconditions / fixtures

- Actual Workboard on local fixture with dedicated test data and version-correct Manager build; known app URL and service state.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. In Setup select existing local machine and Workboard component type; inspect prefilled labels and address fields
2. Enter supported fixture service details and preview generated policy; validate, cancel once and confirm no change
3. Approve fixture-only registration and refresh or restart as documented
4. Compare registered Workboard resource, Apps and Services with actual running Workboard identity
5. Launch native app, complete normal sign-in and create a harmless issue; read it back after refresh


### Expected results

1. The selected machine, Workboard type and address fields identify the intended fixture.
2. The preview contains valid intended policy; cancel leaves the original inventory unchanged.
3. Only the approved fixture registration is present after the documented refresh or restart.
4. Manager’s resource and app records match the actual Workboard identity and service.
5. The native app requires its normal sign-in and the harmless issue remains after refresh.

### Negative / recovery cases

- Cancel the Workboard registration preview; no new Manager resource appears, and an approved retry names the same intended service.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Generated policy validates with exact supported kind, host and normalized URL
- Manager registration points to actual native app and explicit sign-in method
- Real issue proves first use rather than mere service port reachability

### Fail criteria

- Generated config rejected, wrong defaults or target, ambiguous sign-in, green without actual Workboard operation
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Setup preview/validation/cancel, exact app resource, Workboard sign-in and first issue ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-09: Enroll profile or machine

**User job:** Expand beyond local console

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Owner of local and second synthetic machine fixtures

**Severity:** P1

### Preconditions / fixtures

- Two authorized disposable hosts with known addresses and one locally enrolled Hermes/OpenClaw profile; supported SSH host identity and scoped fixture role.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Inspect empty Agents/Machines and available enrollment routes
2. Choose approved existing local profile; review machine/resource association before applying
3. Register second host via documented hostname/IP or tailnet host route, confirm exact trusted host identity and authorized scope
4. Inspect both distinct machine/profile records and actual services, explicitly compare observed vs controlled state
5. Disconnect test host and refresh; restore and verify same machine ID, no duplicate


### Expected results

1. Empty views show supported profile and machine enrollment routes.
2. The preview names the selected local profile and its machine/resource association.
3. The remote enrollment records the approved host identity and scope.
4. Distinct records match actual services and distinguish observation from control.
5. Disconnect shows stale or unavailable state; reconnect restores the same machine ID without duplication.

### Negative / recovery cases

- Disconnect the authorized test host; its record becomes stale or unavailable and returns under the same identity after reconnection.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- User knows address, identity, profile kind and scope before enrollment
- Observed and controllable resources separate, no automatic grants
- Offline/stale and recovery visible with stable records

### Fail criteria

- Wrong host/profile, secret shown, unintended access/control, or unobserved treated as ready
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/after enroll preview, profile and machine IDs, trust confirmation redacted, offline/restore state.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-10: Software and Vault setup

**User job:** Install/browse software and store credentials safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Vault

**Role:** Local package operator and fixture Vault owner

**Severity:** P0

### Preconditions / fixtures

- Actual source Manager with supported Software staged archive fixture; public release legacy lane separately, dedicated test Vault account and dummy credential.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Software or version-appropriate Setup with one local machine; identify supported products and installer limits
2. Select a staged approved archive, inspect target, checksum, product/version and preview; cancel once
3. Approve fixture-only install, compare receipt path/digest with actual installed binary; do not yet call it running
4. Create disposable Vault only when app binding is needed; lock/unlock and bind explicit supported test resource without displaying secret
5. Launch supported app or follow clearly labeled manual native sign-in and verify a harmless operation


### Expected results

1. Software or Setup identifies supported products and applicable installer limits.
2. The staged archive preview names its target, version, checksum and path; cancel changes nothing.
3. The approved receipt matches the actual fixture binary path and digest without claiming it is running.
4. The disposable Vault locks and unlocks and binds only the selected supported resource without revealing its secret.
5. The native app launches through the supported binding or clearly requires manual sign-in, and the harmless operation succeeds.

### Negative / recovery cases

- Cancel a staged package preview and verify no installation receipt or binary change; locked Vault must not expose the dummy secret.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Catalog/install/state distinctions and supported platform clear
- Staged receipt matches actual package; no secret sharing and no automatic configuration claim
- Vault lock/binding and native first use distinct and verifiable

### Fail criteria

- Unqualified staged package marked ready, unsupported app assumed SSO, credential exposure or duplicate install
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Catalog and preview, exact receipt, blank Vault state, redacted binding, real native first-use result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-11: Remote access

**User job:** Reach console from another computer safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Authorized remote fixture owner and separate nonmember tester

**Severity:** P0

### Preconditions / fixtures

- Two authorized test devices in disposable tailnet, actual Manager loopback console, valid product-supported private tunnel or exact HTTPS origin lane; no real tailnet changes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Verify local Manager login and loopback listener, note exact upstream URL/version
2. On second authorized device follow product-documented private SSH tunnel via tailnet where supported; record working local-browser mapped URL
3. If explicitly authorized and supported, qualify private Tailscale Serve HTTPS separately: actual certificate, correct origin, upstream loopback, product auth required
4. Open actual console from authorized phone or second laptop and sign in, check local server inventory not client localhost
5. With ordinary browser from non-tailnet fixture confirm private endpoint unavailable; disconnect/reconnect authorized device and check state


### Expected results

1. The local console requires login and its listener and version are recorded.
2. The approved tunnel reaches the intended upstream through the documented local browser URL.
3. If qualified, private HTTPS has the expected certificate, origin and loopback upstream and still requires authentication.
4. The second device sees the intended server inventory after normal sign-in.
5. The non-tailnet fixture cannot reach the private endpoint; reconnect retains authorized state.

### Negative / recovery cases

- Disconnect the approved private route and verify the console is unavailable on that route; restore it without publishing the listener.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Remote authorized device reaches correct instance and normal product login remains required
- Private HTTPS/TLS and tunnel lanes recorded independently; no public Funnel or open listener
- Network loss/recovery understandable, prior state retained

### Fail criteria

- Only same-host browser tested, incorrect remote localhost link, private service published, certificate exception, or wrong product sign-in
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Private endpoint origin redacted, client versions, actual remote and phone screenshot, local listener, outside-device ordinary access result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-12: Upgrade backup uninstall

**User job:** Operate Manager lifecycle

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Owner of a disposable upgrade and backup fixture

**Severity:** P0

### Preconditions / fixtures

- Disposable prior-release Manager with a benign profile and local credential/state, documented supported upgrade/backup/remove paths; exact old/new release receipts.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create harmless profile and record ID, service unit and state manifest
2. Take documented backup, verify backup readable and original state stays intact
3. Upgrade fixture using supported approach; verify new binary path/digest and existing sign-in/profile, or record explicit refused upgrade
4. Restore backup into separate disposable state and verify old profile/credential boundary and service operation
5. Follow documented stop/disable/remove path after fixture consent; confirm service stopped and retained vs removed data clearly labeled


### Expected results

1. The fixture profile ID, unit and state manifest are recorded.
2. The backup is readable and the original state remains intact.
3. The upgrade either reports a supported refusal or yields the new binary digest with existing sign-in and profile.
4. The separate restored fixture recovers the expected profile and credential boundary.
5. The documented removal stops the service and identifies retained and removed fixture data.

### Negative / recovery cases

- Attempt an unsupported upgrade only on the fixture; refusal preserves the prior state and identifies the supported recovery route.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Backup and upgrade paths explicitly support selected version and state, actual new digest proven
- Restore on separate fixture recovers expected identity/records
- Removal obeys documented retention without silently deleting account or data

### Fail criteria

- Upgrade overwrites unapproved binary or loses profile/credential, invalid backup claimed restorable, removal ambiguous
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Old/new digest, backup verification, profile ID before/after/restore, service status and removal receipt.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
