---
type: "Test Journey"
title: "Manager guided setup"
description: "Soulsteads test plan concept: Manager guided setup."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/22-manager-guided-setup.md"
---

# Manager guided setup

## MGR-SETUP-01: Job-first wizard

**User job:** Choose outcome before products

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- New owner on actual released or source Manager, fresh console and documented available job templates.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open fresh Overview and find Setup/job chooser without searching source
2. Compare chat, shared board, scoped action, skills/workflows, release and fleet job choices that actually exist
3. Select one benign job, inspect exact prerequisite checklist, product choices and installed/configured/ready distinctions
4. Cancel once, verify no policy install or resource mutation
5. Resume selected path with a supported product and proceed to preview; identify missing advertised job as target gap

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Job and prerequisite choices understandable to nondeveloper
- Wizard explains which components and operator approval are needed, honors cancel
- Unsupported job is labeled rather than guessed

### Fail criteria

- Jargon-only setup, advertised recipe missing without explanation, hidden side effect on selecting job, no resumable path
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- First run, job list, prerequisite checklist, cancel inventory comparison and next screen.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-02: Read-only detection

**User job:** Detect existing tools safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Local disposable host with known test fixtures: one supported agent CLI, one enrolled service, one missing component and one explicit fixture profile.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open documented inventory/discovery view without submitting change
2. Compare visible findings against known fixture binaries/resources, recording observed vs unknown
3. Select one proposed supported enrollment, inspect exact resource and owner action needed
4. Skip or cancel another finding; verify no policy change, service action or credential discovery
5. Approve one test enrollment and refresh; confirm only selected resource added and genuine observed status

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Read-only discovery results qualify observed/unknown rather than claiming ready
- Preview and selection name exact fixture resource; skip/cancel no-op
- Enrollment adds only approved record with clear next step

### Fail criteria

- Hidden automatic installs, discovered secrets, wrong/missing profile asserted, broad permission implied
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Known fixture inventory, read-only findings, before/after exact resource list and skip receipt.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-03: Install from Software

**User job:** Install needed products easily

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Source build supporting pinned local stage installation; public v0.2.0 baseline recorded, per-product approved exact release assets and platform.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Software, select host and compare product availability, version, install form, and external dependency instructions
2. For each supported product verify actual artifact checksum and stage owner-approved fixture package; inspect preview before applying
3. Cancel one preview and verify no receipt or file changes; then approve exact supported fixture install
4. Record actual executable location/digest for each product and confirm package-only stage state
5. Follow ordinary product setup, service and first-use checks separately; unsupported preview/library lanes are not installed products

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Supported package installation yields correct version/digest/host receipt
- Catalog/staged/installed/configured/running/verified separately recorded
- Missing support is truthful, cancel no-op, no silent upgrade

### Fail criteria

- Manager claims install without receipt, wrong platform/artifact, unsupported component shown installable or package receipt presented as ready
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-product/host receipt matrix, previews and actual first-use evidence links.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-04: Configure policy automatically

**User job:** Avoid hand-edit TOML/JSON

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Disposable existing machine and component config; use supported job wizard and one benign intentionally invalid input.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Choose supported fixture recipe and record current inventory/policy identity
2. Inspect generated config preview for exact machine/component IDs, URLs and owner actions; validate before apply
3. Enter invalid form value, observe actionable validation and no partial durable change
4. Correct value; review diff and cancel once, confirm original config unchanged
5. Approve selected fixture-only change, revalidate and inspect actual app/service result separately

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every generated kind/path/URL accepted by documented schema
- Preview and apply are scoped; validation before change, cancel no-op
- Resulting resource exactly matches chosen fixture, process readiness not inferred from policy

### Fail criteria

- Rejected generated config, undocumented edit, silent apply, wrong target or misleading health
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Preview, validation feedback and diff, canceled/approved receipt, resultant config/resource redacted.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-05: Connect chat wedge

**User job:** Set up Messaging/backend/chat app

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Actual Manager selected build and Messaging Private Workspace with compatible test Harness/backend; official chat lane only dedicated preauthorized test bot/account, deterministic loopback path separately.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Install/configure Messaging
2. Connect backend
3. Optional Telegram/Slack/Discord
4. Send first message

### Negative / recovery cases

- Use local fixture missing backend or invalid published field, observe explicit setup status, correct supported config and obtain actual first reply; optional connector unsupported per lane.

### Pass criteria

- First reply verified
- Identity/boundary visible

### Fail criteria

- Connector archaeology blocks

### Blocked criteria

- Actual service, compatible test backend/model or dedicated approved official chat client unavailable; package receipt not first reply.

### Evidence

- Manager checklist/receipt and actual Messaging backend/model identity, local first transcript ID; if authorized, official-client exact reply and status; error/recovery.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Disconnect only test connector after approved cleanup, stop fixture processes and redact credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-06: Connect team board

**User job:** Set up Workboard identities/job

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Local actual Workboard fixture, supported Manager registration, owner/worker/independent reviewer and one benign checklist task.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. From selected team-board recipe identify Workboard dependency, installation and configuration status separately
2. Install or register only via supported path, inspect preview and approved exact resource
3. Open native Workboard with correct owner login; create project/issue with criteria and explicit role guides
4. Assign/claim using supported worker path, submit real harmless evidence, reviewer independently reviews and completes documented state
5. Reload Manager and Workboard, compare linked real issue and actual state; count manual operator handoffs

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- First board ready via visible steps and correct native login
- Separate worker/reviewer roles and durable issue/evidence complete
- Manager accurately references app without claiming universal task state

### Fail criteria

- Package receipt treated board ready, wrong role/key, issue unreviewed marked Done or source-only integration claimed
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Recipe checklist, register and native app receipt, issue/evidence/reviewer IDs, manual bridges.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-07: Set up scoped actions

**User job:** Configure Gateway safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Local benign mock service and approved fixture Gateway configuration, explicit owner and scoped test worker; no external writes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Select supported scoped-action recipe and inspect existing route/policy prerequisites
2. Open documented fixture configuration and scope preview; record target and benign effect before authorizing
3. Create test workload credential via supported owner flow, store privately and verify role label
4. Run one documented harmless permitted fixture operation and verify actual local response/receipt; inspect separate synthetic pending decision and deny/cancel once
5. After explicit consent approve a different fixture-only action, verify decision and expected outcome; remove test grant through supported workflow and inspect state

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Scope and exact local target clear, no automatic broad grant
- Actual benign receipt matches approved action; no effect from cancel/denial
- User understands decision, revoke outcome and source state

### Fail criteria

- Ambiguous target or permission, false success, effect without approval, secrets captured or integration claim unsupported
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Scoped preview, redacted role, fixture request/decision IDs, local receipts and removal status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-08: Set up skills/workflows/models

**User job:** Configure Skillstore/Forge/Router

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual supported Skillstore registry/Home, Forge dedicated PostgreSQL fixture and Router local model fixture; exact versions/maturity.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Select recipe and inspect required components, package support and per-product setup prerequisites
2. Use documented supported install/configure paths; compare receipt with running native registry/workflow/router views
3. Submit/review harmless skill and verify approved version; install only that fixture version with documented Home path
4. Import/run benign two-step Forge workflow, inspect actual report and status
5. Configure fixture alias through supported Router UI, verify a deterministic real request marker; compare Manager inventory and native readiness

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- All requested component prerequisites and operator handoffs clear
- Native skill review/version use, real workflow result and actual routed reply demonstrated
- Manager labels missing integration and unsupported UI honestly

### Fail criteria

- Package receipts substitute for real tasks, unapproved skill used, fake run result, wrong route or unsupported integration claimed
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-product first-use evidence: skill digest, run report/ID, alias/marker; Manager status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-09: Recipe verification

**User job:** Prove whole job works

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Synthetic local project and one harmless release-checklist/triage/docs checker recipe; no actual GitHub actions.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Pick documented recipe and inspect acceptance prerequisites, products and role assignments
2. Initialize actual fixture workflow/issue through supported component routes; confirm exact IDs
3. Run task to produce local harmless report, verify expected contents/digest and link to review evidence
4. Exercise a harmless known fixture validation failure and observe reason, current owner and recovery instructions
5. Fix fixture problem within delegated scope and rerun; compare actual output and status, independent review checks result

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Recipe completion requires actual inspectable evidence and independent review
- Failure reason, owner and corrective next step clear; recovery produces verified result
- Unsupported direct integration recorded and manual handoff counted

### Fail criteria

- Template import or plan reported as complete, no output/criteria, stalled failure, or unauthorized real publication
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Recipe/run/issue IDs, report digest, failure/recovery, reviewer decision and friction count.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-10: Pause resume repair

**User job:** Recover setup interruptions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Setup wizard fixture with one validated preview, one staged package receipt and one known failing local service.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Begin supported wizard and record selected recipe, host and completed prerequisite checks
2. Pause at preview before approval or close browser; reload and observe documented draft/recovery behavior
3. Complete an approved fixture-only staged action, simulate ordinary interruption before next setup step
4. Resume using displayed status; verify receipt already completed and no duplicate mutation
5. Fix known fixture path/port/config using documented route and validate; independently verify native app responds

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Interrupted setup exposes exact completed/pending/failed step and safe next action
- Resume preserves identity and never repeats completed mutation without reason
- Repair restores actual usability and no stale ready state

### Fail criteria

- Lost wizard/draft without warning, duplicate install, obscure failure or false ready after repair
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/paused/resumed status, exact receipt count, repair proof and native response.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-11: Attention and operate

**User job:** Operate after setup

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Benign fixture pending review, harmless failed workflow and known stale reporting host; supported Manager aggregation/documented native routes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Produce each synthetic fixture state and record owning product/object ID
2. Open Manager Overview/Attention where supported; identify which states are really aggregated versus native links
3. Follow selected item to exact target, reason and owner; perform only approved fixture resolution
4. Refresh Manager and owning native view, compare status/timestamps and leave one unresolved control item
5. Repeat from authorized compact/phone view and record navigation/decision friction

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Attention names exact item, owner and next action, scope truthful
- Resolved state updates after native confirmation, unresolved item remains visible where supported
- Mobile primary decision reachable without hidden handoff

### Fail criteria

- Stale/hidden item, wrong destination, unsupported aggregate claimed or dismiss treated resolved
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Source item IDs, Manager before/after and control item, mobile/desktop evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-12: Upgrade backup remove

**User job:** Maintain suite safely

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Exact supported Manager build, selected disposable local enrolled product with known role/config and harmless recipe, verified original artifact and separate backup. Preserve distinction between Manager install receipt and real app readiness.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Backup
2. Upgrade one product
3. Verify recipe
4. Rollback/remove preserving state

### Negative / recovery cases

- Preview existing installation and documented maintenance/rollback implications, then operate only on intended fixture after explicit consent. If Manager does not support maintenance for a particular product/build, record truthful limitation and documented owner steps instead of assuming authority. Compare record/credentials and actual recipe after restore.

### Pass criteria

- Version/state preserved
- Audit recorded

### Fail criteria

- Data/key loss risk

### Blocked criteria

- No supported Manager maintenance route, exact installed binary/receipt unknown, unavailable candidate, no verified backup or consent, or compatible runtime cannot start.

### Evidence

- Manager preview, original/new/restored digest and binary path, backup receipt, actual native app recipe and state readback, sanitized audit entries.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Return fixture to agreed version/state via supported route; keep backup; remove only explicitly authorized disposable installation; no real keys or services modified.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
