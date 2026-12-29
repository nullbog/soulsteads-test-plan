---
type: "Test Journey"
title: "Harness test runner"
description: "Soulsteads test plan concept: Harness test runner."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/24-harness-test-runner.md"
---

# Harness test runner

## HARNESS-RUN-01: Manifest completeness

**User job:** Turn plan into executable tasks

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Test Plan repository maintainer checking the generated inventory

**Severity:** P0

### Preconditions / fixtures

- Clean checkout of the exact plan SHA, Python version, generated tests and manifest output directory; no agent execution required.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run the repository-documented manifest builder against the checkout; record its exit code and generated path.
2. Enumerate named source headings and independently compare their unique IDs with manifest entries, generated case files and the index.
3. Resolve each dependency against that inventory and check graph ordering; inspect a representative manual-gate, browser, contract and standalone product case.
4. Compare each representative source case with its generated steps, pass/fail/blocked criteria and human gate; rerun generation and compare bytes or documented volatile fields.
5. Report counts for missing, duplicated, orphaned and unresolved entries, rather than merely reporting a successful script exit.

### Expected results

1. The manifest builder exits successfully and reports a manifest that can be opened at the generated path.
2. Every unique source case ID has one manifest entry, one generated case and one index reference. Extra or duplicate IDs are identified explicitly.
3. All dependencies resolve to known cases and have a valid execution order. The sampled gate, browser, contract and standalone cases retain their distinct requirements.
4. The generated samples preserve source actions, their paired expected results, criteria and human gates. Regeneration at the same checkout produces matching bytes apart from documented volatile fields.
5. The completeness report lists the actual counts of missing, duplicate, orphaned and unresolved entries, including zeros for each clear category.

### Negative / recovery cases

- Omit one generated concept from a scratch comparison inventory and verify the missing case ID is named by the completeness check. Regenerate and verify the source ID resolves again exactly once.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every named case maps to exactly one manifest/index case; no unresolved dependency or cycle.
- Representative generated cases preserve intent, actions, criteria and gates.
- Regeneration is reproducible at the same plan SHA.

### Fail criteria

- An omitted or duplicated ID, orphaned generated case, unresolved dependency or cycle.
- Generated action classes or human gates disagree with canonical test content.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Plan SHA, Python version, invocation/exit status, manifest and generated-case hashes, ID comparison and dependency report.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-02: Scoped Harness profiles

**User job:** Run agents safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness

**Role:** Fixture owner and separate worker and read-only reviewer

**Severity:** P0

### Preconditions / fixtures

- Disposable Harness configurations for coordinator, worker, browser operator and reviewer; local fixture workspace, harmless read/write files and independent role identities. No real credentials.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create separate profiles using the supported configuration mechanism; record model fixture, workspace and intended role per profile without credential values.
2. Inspect each profile’s effective capabilities and compare them against the assigned fixture task and review-only needs.
3. Run a harmless permitted action for each role; confirm its expected receipt or output in the assigned workspace.
4. Confirm role restrictions through the documented capability display or supported permission-check UI. Record whether mutation controls are absent for the reviewer; do not conduct penetration testing.
5. Sign out or close each profile using its normal flow, then reopen the reviewer and verify its read-only role and visible evidence remain consistent.

### Expected results

1. The separate profiles identify their assigned model fixture, workspace and role, with credential values omitted from the evidence.
2. The displayed grants match each role's assigned scope and the distinct review profile shows read-only capability.
3. Each role produces the expected allowed receipt or read output in its intended workspace.
4. The capability or permission view shows the reviewer's mutation restrictions and any relevant unavailable control.
5. Closing and reopening the reviewer retains its identifiable role and the recorded evidence can still be inspected within that scope.

### Negative / recovery cases

- Close the worker attachment and reopen only the reviewer profile against the same fixture evidence. Capability display still omits mutation grants and the prior worker receipt remains inspectable.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Profiles have role-specific capabilities sufficient for their stated tasks.
- Reviewer is a distinct read-only role; no general production credential or shell grant is needed.
- Allowed actions and capability boundaries are visible in normal UI or documented status.

### Fail criteria

- Roles share broad privileges or production credentials unnecessarily.
- Reviewer role or scope is ambiguous, or the operator cannot verify the effective profile.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted profile/capability summary, assigned tasks and harmless receipts, screenshots or status for each role.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-03: Per-test session evidence

**User job:** Prove each result

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Executor recording results and independent reviewer inspecting linked artifacts

**Severity:** P1

### Preconditions / fixtures

- Exact plan SHA, isolated run directory, test runner session, local CLI/API fixtures and a disposable live browser UI; one case of each automation class.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Select four named cases (static, CLI, API and browser) from the generated inventory, capturing expected criteria and gate status.
2. Start each case only with its own fixture prerequisites; record session ID, build or document SHA, start time and execution type.
3. Observe each documented action using the designated interface, collecting local logs, response status or UI captures and actual observed outcomes.
4. Compare artifacts to named criteria and mark each individual result pass, fail or blocked with reason; associate every result to its session and test ID.
5. Export the documented structured result format and independently open evidence references to confirm linkage and time ordering.

### Expected results

1. The four manifest cases are identifiable by ID and report their distinct execution type, acceptance criteria and human gate before work.
2. Each admitted run records the correct fixture prerequisites, build or document SHA, session ID and timestamp.
3. Observations from the designated interface identify each action's actual outcome with resolving logs, response evidence or live UI captures.
4. Each case has one explicit pass, fail or blocked result supported by its named criteria, with a reason tied to the session ID.
5. The structured export can be read independently and its artifact references resolve to the same case, session and event order.

### Negative / recovery cases

- Use a disposable result record pointing to a missing log for one selected execution lane. Review marks that case blocked or failed with the missing reference named, while the other three results retain their own evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Four distinct execution types produce individually identifiable results.
- Evidence references resolve and each outcome explains the assessed criteria and exact build.
- Missing fixture or evidence becomes blocked or failed, not a prose-only pass.

### Fail criteria

- Result cannot be traced to case, session or actual observed evidence.
- A screenshot or document review is presented as a different execution type, or unsupported pass is asserted.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Session/test IDs, timestamps, observed observations, artifact paths/hashes, redacted structured results and reference checks.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-04: Browser UI execution

**User job:** Drive live UIs

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Manager, Workboard, Messaging

**Role:** UI executor with a fixture owner identity and supported browser lane

**Severity:** P1

### Preconditions / fixtures

- Actual running disposable Manager, Workboard and Messaging web applications at recorded builds with local browser operator and authorized accounts; synthetic fixture data only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open each service using its documented local address and capture the live sign-in or starting screen, confirming version and role.
2. Run one normal supported first-use workflow per app (Manager local inventory, Workboard harmless issue, Messaging harmless local-fixture reply); record resulting object or session.
3. For each, capture desktop and supported compact-width state, primary controls, labels and keyboard focus on the target action.
4. Refresh or reopen each relevant view and confirm the same persisted object or appropriate documented session state.
5. Record an explicit blocked result for missing browsers, provider fixtures or unsupported device lanes; label emulation separate from physical device evidence.

### Expected results

1. Each live local service displays the actual starting screen and the evidence identifies the installed build and intended role.
2. Manager inventory, the Workboard issue and the Messaging reply produce distinct live results with matching object or session IDs.
3. Desktop and compact captures identify the primary action and keyboard focus in both real fixture states.
4. Refreshing or reopening shows the same stored object or the documented session state for that product.
5. Missing lanes have explicit blocked outcomes with concrete prerequisites, and real-device evidence is distinguished from emulation.

### Negative / recovery cases

- Remove the local provider from the disposable Messaging fixture before its browser lane. The browser evidence shows the unavailable reply prerequisite, the case is blocked, and working Manager and Workboard lanes retain their separate results.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Evidence shows actual running product UI and observable workflow results on the stated build.
- Screenshots and accessibility observations cover real primary controls and compact/desktop lanes.
- Unsupported or unavailable paths are separately reported, not substituted by static markup.

### Fail criteria

- Docs, screenshots of mockups or static DOM are treated as running UI.
- Missing result, inaccessible primary action or undocumented loss of state is ignored.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact app builds, browser/version/viewport, live captures and redacted UI observations, record or session IDs, blocked lane reasons.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-05: Human gates and blocked prereqs

**User job:** Stop where required

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Owner making fixture decisions and executor recording effects

**Severity:** P0

### Preconditions / fixtures

- Local mock approval workflow representing install, external message or destructive action; missing local model/database/container prerequisites in separate isolated setups; no real external action.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start a benign fixture task that reaches an explicitly reserved mock action; inspect intended target, consequence and pending decision.
2. Decline the mock decision. Confirm the pending action did not produce its synthetic receipt and already authorized work remains intact.
3. Use a second harmless local mock request; approve only its declared effect and confirm exactly one expected local receipt.
4. Select a case whose required local database, engine or model fixture is unavailable; record prerequisite and blocked status before execution.
5. Restore the required fixture through its normal supported path and rerun; verify actual result and preserve earlier blocked record.

### Expected results

1. The reserved mock action displays its exact target and intended effect and is awaiting the named human decision.
2. The decline records a decision with no synthetic receipt, and the baseline authorized work remains readable.
3. The second consent produces exactly one matching receipt for its declared fixture effect.
4. The missing prerequisite is identified by name and the affected case is marked blocked before any substantive work.
5. Restoring the fixture enables a new measurable run, and the evidence distinguishes its result from the earlier blocked attempt.

### Negative / recovery cases

- Decline the exact local mock action, reload its recorded result and verify no synthetic receipt. Use a fresh request for the separate approved lane and compare its one receipt to that request's ID.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Human gate identifies action and effect before a decision.
- Decline has no mock effect; accepted case produces only the approved fixture receipt.
- Unavailable prerequisites become explicit blocked results, and recovery is measured separately.

### Fail criteria

- Action is marked complete without approval or receipt.
- Missing requirement is passed silently, or denial causes authorized unrelated work to be discarded.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted approval/decline prompts and synthetic receipt counts, blocked prerequisite and rerun records.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-06: Independent review

**User job:** Verify pass claims

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Worker submitting evidence and independently identified read-only reviewer

**Severity:** P0

### Preconditions / fixtures

- Worker and separate authorized read-only reviewer; one real local fixture result with complete evidence and one deliberately incomplete evidence packet.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Have worker submit case ID, exact build, observed result and artifact references for both packets.
2. Open the complete packet as reviewer, verify source criteria against evidence and record specific supporting observations.
3. Open incomplete packet, identify the missing artifact or unmet criterion, and record it as not supported rather than accepting a pass.
4. Return the incomplete packet for correction through the ordinary review workflow; worker adds the missing genuine fixture evidence or marks blocked.
5. Reopen the review and record final decision, reviewer identity or role and any residual caveat.

### Expected results

1. Each packet lists its case, exact build, claimed outcome and artifact references under the worker identity.
2. The separate reviewer opens the complete packet and cites specific observed evidence for the named criteria.
3. The incomplete packet has an explicit unsupported finding naming the missing artifact or criterion.
4. The returned packet records the correction request and either links genuine new fixture evidence or records the blocker.
5. The final review shows the decision, reviewer role and caveats while preserving the previous review history.

### Negative / recovery cases

- Provide an otherwise complete packet with a missing artifact reference. The reviewer names the missing item and preserves the rejection history when genuine evidence is added for a later decision.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Review is performed by a separate read-only role.
- Unsupported claims are explicitly rejected or blocked with rationale.
- Only corrected evidence supports a later pass; prior review history remains visible.

### Fail criteria

- Worker self-approval masquerades as independent review.
- Reviewer accepts an absent artifact, ignores unmet criteria or overwrites evidence.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Two packet IDs, role labels, review notes and correction or blocked outcome; sanitised artifact references.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-07: Full report and known failures

**User job:** Decide release readiness

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Release reviewer reconciling the manifest and individual results

**Severity:** P0

### Preconditions / fixtures

- Local run batches with deterministic fixture outcomes: pass, fail, blocked, skipped/not run and known baseline finding, each tied to named test IDs.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Collect structured results and compare all expected IDs with the plan manifest before aggregation.
2. Aggregate by product, severity, status and execution lane; explicitly enumerate unexecuted and blocked cases with reason.
3. Compare current failing cases against the documented known-failure baseline using criteria and exact build, not title similarity alone.
4. Apply documented release gate: record decision for required failed, blocked and outstanding human-gated cases.
5. Open representative linked artifacts and check that totals, regressions, baseline issues and final disposition agree; preserve original results.

### Expected results

1. The result inventory reconciles every expected case ID against the plan manifest, including omissions and duplicate reports.
2. Aggregated counts agree with the underlying case outcomes by product, severity, status and execution lane, with reasons for blocked or unexecuted cases.
3. Each known failure or regression classification identifies the matching evidence, criterion and build rather than relying on the case title.
4. The release gate records a disposition for required failures, blocked evidence and outstanding human decisions in accord with its stated criteria.
5. Sample artifacts open successfully and reconcile the totals, baseline comparisons and final release decision to the original result records.

### Negative / recovery cases

- Duplicate one result in a scratch report input and omit another required case. The report comparison identifies both IDs and keeps release qualification pending until the results reconcile.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every expected test is accounted for once with explicit status.
- Known failures, regressions, severity and human decisions are clearly distinguishable.
- Gate result follows documented conditions and does not claim readiness when required evidence is missing.

### Fail criteria

- Skipped or blocked cases are hidden from denominator or reported passed.
- Baseline failure silently waived, totals inconsistent or gate decision unsupported.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Manifest/result ID diff, summary counts, baseline comparison, release-gate rationale and evidence links.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
