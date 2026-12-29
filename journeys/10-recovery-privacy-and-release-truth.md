---
type: "Test Journey"
title: "Recovery, privacy, and release truth"
description: "Soulsteads test plan concept: Recovery, privacy, and release truth."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/10-recovery-privacy-and-release-truth.md"
---

# Recovery, privacy, and release truth

Cross-product journeys, accessibility, mobile, security UX, and release truth.



## JOURNEY-01: First team job end to end

**User job:** Team completes release checklist with agents.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Messaging, Harness, Home

**Role:** Team owner, assigned worker and independent reviewer

**Severity:** P0

### Preconditions / fixtures

- Disposable exact-build Home/Router/Harness/Messaging/Workboard/Manager lanes, local deterministic backend and harmless synthetic release checklist issue, distinct worker/reviewer roles; no publishing.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create worker/reviewer Homes.
2. Start Router/Harness/Messaging.
3. Create Workboard TEAM project/sprint/issue.
4. Worker claims issue and asks agent for help.
5. Worker submits evidence.
6. Reviewer requests changes, worker resubmits, reviewer approves.
7. Mark Done.
8. Manager links to tools/final state.

### Expected results

1. The worker and reviewer have distinct Home paths and identities. Each opens its own instructions and workspace.
2. Router reports the chosen model, Harness completes a harmless turn, and Messaging shows its reply in the intended conversation.
3. The TEAM board shows one sprint and one issue with the recorded key, acceptance criteria and initial state.
4. The issue displays the worker as claimant. The agent reply addresses the same issue key and reaches only the worker's conversation.
5. The review view shows each submitted artifact on that issue with the worker's identity and submission time.
6. The first decision and reason stay in history. The new submission has a separate revision, and the reviewer approves that revision.
7. The board persists Done after reload, with no outstanding claim or unresolved review requirement.
8. Manager identifies the enrolled services and the links return the reviewer to the same final issue and evidence. Record missing deep links separately from service availability.

### Negative / recovery cases

- Return the fixture issue once. The review reason remains visible to the worker, and the first submission cannot be mistaken for acceptance.
- Have reviewer request a concrete local revision, preserve first submission/evidence and then verify resubmission and approval. Restart relevant fixture service and reopen same issue; record any manual reconciliation as friction or failure against claimed integration.

### Pass criteria

- One story across products; identity/state/next actor agree.
- Sign-ins/keys/CLI escapes counted and justified.

### Fail criteria

- User must relay context between chat, board, and consoles manually.
- Final state differs across Workboard, Messaging, Manager.

### Blocked criteria

- Block any missing required runtime/model fixture, role separation, actual team board or native handoff; report each standalone success without claiming complete end-to-end.

### Evidence

- Each product/build, worker/reviewer/issue/session IDs, checklist artifact digest and revision history, final state cross-view, native link and count of manual sign-ins/CLI escapes.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close fixture issue, stop local services and archive redacted evidence, remove only isolated accounts/data.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOURNEY-02: Reviewed skill used in work

**User job:** Use a reviewed skill in real team work.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Skillstore, Home, Workboard, Harness

**Role:** Skill author, reviewer and worker

**Severity:** P0

### Preconditions / fixtures

- Actual local Skillstore, disposable Home and Workboard fixture with separate author/worker/reviewer, benign checklist skill versions with recorded digests and deterministic local runtime.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Submit/approve skill.
2. Install into worker Home.
3. Worker completes issue using skill.
4. Evidence cites skill version/digest.
5. Reviewer verifies provenance and approves.

### Expected results

1. The registry records the submitted digest, version, submitter and independent approving reviewer. The approved version is available to install.
2. Only the selected worker Home gains the approved files. Its recorded digest matches the registry.
3. The worker's run names the skill and produces the fixture's required output on the selected issue.
4. The evidence contains a resolvable version and digest that match the installed files and the registry record.
5. The reviewer can trace the artifact back to that exact approval and the issue history records their decision.

### Negative / recovery cases

- Leave the candidate revision pending. The worker keeps using the earlier approved digest until a new approval is recorded.
- Submit a second fixture version with one missing required field and observe ordinary validation; retain approved version for successful task, reconcile evidence version/digest against reviewer’s view. If rollback supported, verify previous version separately.

### Pass criteria

- Skill version/reviewer/digest visible in evidence chain.

### Fail criteria

- Skill affects work with no provenance or rollback.

### Blocked criteria

- Block missing supported skill review/install flow, actual workboard/run or independent reviewer. No provenance claim from manifest alone.

### Evidence

- Skill version/digest and reviewer receipt, exact Home file/version readback, issue and execution IDs, produced artifact and independent review evidence.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove fixture Home/skill/issue after recording evidence; stop local runtime.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOURNEY-04: Broken suite recovery

**User job:** Recover when suite pieces break.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager and the selected application

**Role:** Host operator and application owner

**Severity:** P0

### Preconditions / fixtures

- Dedicated isolated full suite fixtures with seeded issue, chat transcript and harmless local run/pending mock decision. All failures scoped to owned disposable services and documented operations.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record known-good real UI states and IDs, service health versus actual first operation
2. Stop only disposable Workboard or known fixture service; inspect Manager/native error, stale state and retained last observation. Restore and reopen same issue
3. Exercise a documented benign invalid Manager resource path and restore prior valid fixture; compare changed finding and real native response
4. Use ordinary fixture key/approval lifecycle through supported owner UI, observe clear expired/revoked status, follow documented recovery without broadening access
5. Restart Forge/Router/Messaging test services individually with existing state; reload UI and compare retained records and next action
6. Retry only safely recoverable fixture operation and count effects/receipts; independently reconcile final job/evidence

### Expected results

1. Each ID opens the intended record. The baseline pairs the service observation time with a successful operation in the owning product.
2. The stopped service becomes unavailable or stale within its refresh interval. The restored issue retains its ID, state and evidence.
3. The invalid path produces a resource-specific finding. Restoring the original path clears that finding on refresh and the native check succeeds.
4. The owner sees why the operation cannot proceed. Recovery restores only the previous scope and preserves the original decision history.
5. Each product reopens the prior workflow, route or conversation. Pending work remains distinguishable from completed work.
6. Exactly one intended effect exists. Its receipt resolves to the target job and the final evidence agrees with that job.

### Negative / recovery cases

- Stop the selected disposable service, refresh Manager and try the native action. An unavailable status must replace success until the same fixture responds again.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every failure names affected product/object and recovery, stale vs current clear
- Existing issue/transcript/run remains or supported retention caveat explicit
- Recovered actual operation succeeds without duplicate effects or widened authority

### Fail criteria

- Generic error and false green with no next action; missing work silently
- Duplicate evidence/run/action or recovery requires unauthorized policy/permission change
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-failure exact build, before/outage/repair screenshots and same object IDs, scoped receipts and independently observed final result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOURNEY-05: Release truth

**User job:** Trust release/website/catalog/main claims.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website and release catalog

**Role:** Release reviewer and first-time adopter

**Severity:** P0

### Preconditions / fixtures

- Exact published release packages, separate exact current source builds and public catalog/website at recorded timestamp; same benign JOURNEY-01 task and fixtures per lane.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record public README, website claims and released package names/checksum; verify actual installed binaries match assets
2. Run supported JOURNEY-01 from fresh released setup, record actual first task result and any unmet desired handoff
3. Repeat same task separately in source build at commit SHA; do not mix identities/state or use source screenshots as release proof
4. Compare release/source actual UI labels, CLI help and maturity/version claims for each product, including standalone CLI/library outcomes
5. Check docs links/card text and demo scope against observed differences; classify supported, source-only, missing or blocked with concrete gap
6. Verify no candidate or preview behavior is attributed to released package in final evidence table

### Expected results

1. Each download has an asset name, platform, version and verified digest that identify the installed executable.
2. The released lane has its own issue, review decision and outcome. Each unavailable handoff names the step where it stopped.
3. The source lane reproduces the same fixture with separate state, new IDs and its own recorded commit.
4. The comparison shows the actual command or screen and matching build for every claimed capability, including products with no web surface.
5. Every claim has a working reference or a recorded discrepancy, maturity classification and missing prerequisite where applicable.
6. All release claims resolve to release evidence. Preview results appear only beside the corresponding source or candidate build.

### Negative / recovery cases

- Check a source-only feature against the published asset. A missing control is recorded as a version difference and cannot count as released functionality.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Published install and observed job tied to exact digest, source separate SHA
- All claims accurately labeled including actual mismatch/blocked lane
- Release/source differences and actionable handoffs readable to a first-time user

### Fail criteria

- Source-only feature promised by released install or old capability falsely omitted
- Version string alone taken as evidence or fixture claimed live official provider
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Release manifest, exact binaries, task timeline/screenshots for each lane and claim-to-proof table.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MOB-01: Mobile primary flows

**User job:** Complete primary decisions from a phone.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All browser products

**Role:** Signed-in owner on a narrow phone viewport

**Severity:** P1

### Preconditions / fixtures

- Actual signed-in test dashboards and harmless fixture task, emulated 390x844 plus 411x814 folded/749x654 unfolded and physical phone if approved.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open actual login and primary dashboard at each viewport; record controls/overflow and identity
2. Complete Messaging send/picker/stop; Workboard review; Manager first setup/status using supported test operations
3. Complete supported compact Router alias/status, Skillstore review/search, Forge run detail, Gateway benign decision and Computer viewer if available
4. Open/cancel dialogs; activate keyboard, observe composer/primary buttons remain usable; rotate/resize and confirm documented state retention
5. Repeat representative action on physical phone and distinguish device evidence; use private authorized route if remote
6. Review each actual outcome and any unsupported deep-configuration path as explicit limitation

### Expected results

1. The user can identify the active account, reach sign-in and see the primary action at each width without horizontal scrolling.
2. The selected chat receives one turn and shows its stop state. The review decision persists and Manager displays the intended local resource.
3. Each supported view displays the selected object's identity and outcome. Unavailable viewer or role fixtures have independent blocked entries.
4. Cancel returns to the original state. The on-screen keyboard leaves the focused field and submit action reachable, and rotation preserves the documented draft or selection.
5. The physical-device entry identifies the route and device and contains a completed action verified after refresh. Emulation has a separate record.
6. Each product has a result for the primary task and a separate list of unsupported or desktop-only operations.

### Negative / recovery cases

- Open the keyboard while editing the longest field, then dismiss it. The draft remains intact and the primary action becomes reachable without a reload.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Primary supported actions and dialogs usable without horizontal page overflow
- Keyboard/fold/resize does not hide action or silently lose work; state verified
- Physical and emulated results separate, unsupported feature lanes explicit

### Fail criteria

- Menu/keyboard hides composer or controls; scrolling prevents decision
- Actual UI unavailable yet passed using screenshot or desktop emulation claimed physical
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per app viewport/device/browser/DPR, before/during/after screenshots and real action/object result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SEC-01: Secret handling

**User job:** Handle secrets without leaking them.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All credential-bearing products

**Role:** Owner and redacted evidence reviewer

**Severity:** P0

### Preconditions / fixtures

- Isolated, owner-approved test instances; temporary nonproduction credential labels, test-only Vault, harmless Gateway decision, and private Computer viewer where supported. Capture blank fields only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record each exact build and documented credential types (owner, worker, app login and viewer) before setup.
2. Use ordinary setup screens to establish the temporary owner and worker roles; verify each warning describes its actual authority and whether the value is shown once.
3. Open the documented Vault and benign Gateway decision UI, inspect role labels and masked fields without recording credentials.
4. Open the approved private fixture viewer and verify that visible URL and ordinary status information contain no secret material.
5. After sign-out, inspect sanitized support evidence and record whether credential fields remain masked or appropriately absent.

### Expected results

1. The test inventory maps each credential category to its product, issuing role, lifetime and permitted surface, without storing values.
2. The two accounts have distinct roles. Setup describes each grant and makes one-time display and recovery behavior clear.
3. The operator can identify the intended actor and pending operation without revealing stored keys, passwords or provider values.
4. The approved viewer opens on the expected workspace. Its visible address, title and status omit the credential.
5. After sign-out the private fields are unavailable. The reviewed support artifact has only non-sensitive identifiers and masked or absent values.

### Negative / recovery cases

- Cancel entry of a synthetic secret. Reopening the editor and the exported diagnostics must show no trace of its value or claim a successful connection.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Owner/setup and worker credential purpose and authority distinguishable
- Ordinary URLs, screenshots and support artifacts contain no secret values
- Expected owner-only screens maintain role boundaries and explain credential recovery limitations

### Fail criteria

- Secret present in shared evidence, visible URL or ordinary diagnostic output
- Credential purpose misleading or unauthorized viewer/login treated as available
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Role and credential-type table, blank/masked UI captures, redacted diagnostics and viewer status; never include credential values.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
