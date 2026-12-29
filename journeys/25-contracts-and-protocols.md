---
type: "Test Journey"
title: "Contracts and protocols"
description: "Soulsteads test plan concept: Contracts and protocols."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "journeys/25-contracts-and-protocols.md"
---

# Contracts and protocols

## CONTRACT-01: Workboard API/MCP contract

**User job:** Integrate safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard

**Role:** Authorized owner, assigned worker and independent reviewer using supported API/MCP clients

**Severity:** P0

### Preconditions / fixtures

- Disposable Workboard database, installed supported build, two test identities (worker and reviewer), documented API or MCP client and harmless issue/evidence fixture.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read the build-matched API/MCP documentation and identify supported operations and identity requirements; capture advertised schema/version.
2. Create a harmless issue through the ordinary authorized client and read it back; correlate issue ID and expected fields with the actual UI.
3. Perform supported claim, evidence and review operations as the appropriate test identities; verify resulting state and audit records.
4. Submit ordinary invalid required-field input in a separate test case using documented validation behavior; confirm clear feedback and preservation of existing issue.
5. Repeat a supported read and, where documented, idempotent submission; confirm response schema and no unexpected extra issue or evidence receipt.

### Expected results

1. The captured contract matches the tested build and identifies the operation schemas, versions and roles used by the fixture.
2. The created issue has one stable ID and the read response and live detail agree on the submitted fields.
3. The claim, evidence and review states are reflected under the correct fixture roles with durable audit or reviewed evidence entries for the same issue.
4. The invalid input yields a clear required-field error, and the separate existing issue still matches its baseline fields.
5. Repeat reads agree with the expected schema. A documented idempotent submission returns its prior outcome without another issue or evidence receipt.

### Negative / recovery cases

- Use the documented missing-required-field input on a separate fixture issue. The response names the invalid field and a fresh read of the existing issue returns the same ID, state and evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Documented operation schemas and resulting issue state agree with UI.
- Role-specific transitions produce correct durable audit/evidence and no silent mutation.
- Input error and documented duplicate/retry behavior are explicit and preserve state.

### Fail criteria

- Undocumented schema drift, missing audit or status inconsistent with actual issue.
- Invalid input silently changes an issue or repeat behavior contradicts documented contract.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Build and schema version, redacted response summaries, issue/receipt IDs, UI and audit transition captures.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-02: Forge workflow contract

**User job:** Schedule reliably

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Forge

**Role:** Workflow operator using the documented local trigger and recovery routes

**Severity:** P0

### Preconditions / fixtures

- Actual Forge build, dedicated private disposable PostgreSQL, supported CLI/API and synthetic two-step report workflow with a local benign fail/succeed fixture.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Import the documented workflow and read expected input, steps, and stored definition through the supported interface.
2. Start one scheduled or manually triggered run as documented, observe its execution ID, step progression and report output.
3. Use the local known-failure fixture for a separate run; compare visible failed step, reason and durable run record.
4. Use the documented pause/resume or retry route if supported; record resulting checkpoint/receipt while preserving original failure history.
5. Restart the disposable service and read the previous report by supported command or UI; verify run/receipt IDs and retained report bytes.

### Expected results

1. The stored workflow matches the documented fixture inputs and ordered steps with a recognizable definition identity.
2. The trigger yields one execution ID, visible step progression and report bytes that match the fixture expectation.
3. The failure fixture shows the expected failed step and reason in both the visible status and durable run record.
4. The supported recovery produces identifiable checkpoint or retry evidence while the original failure remains visible.
5. After service restart the prior report opens with matching run and receipt IDs and exact retained bytes.

### Negative / recovery cases

- Run the separate known-failure fixture and use only its documented retry or resume action. The new progress or retry receipt is traceable and the original failed run remains readable with its specific failed step.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Expected run generates deterministic fixture output and traceable receipt.
- Failure and supported recovery states are distinct and persisted.
- Restart preserves report and checkpoint history for the actual run.

### Fail criteria

- Run status/output lost, duplicated unexpectedly or inconsistent between CLI and UI.
- Retry or resume silently rewrites prior failure history or unsupported capability claimed.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Definition/build IDs, run and step statuses, report content/digest, restart readback, exact failure/recovery receipts.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-03: Gateway policy contract

**User job:** Approve exact actions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Gateway

**Role:** Fixture owner reviewing a mock approval and scoped worker issuing it

**Severity:** P0

### Preconditions / fixtures

- Actual Gateway with dedicated local mock action fixture, documented test role and explicit owner decision boundary; no real external action or security testing.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open supported workload configuration and confirm displayed local fixture target, purpose and owner-approved scope.
2. Create a benign fixture request through ordinary documented means; review its exact request identity, local target and pending approval state.
3. Decline one mock request and verify no fixture effect, with denial recorded in the supported audit view.
4. For separate preapproved harmless mock request, approve its exact visible action and observe one local receipt and corresponding audit record.
5. Inspect normal documented completed/expired request UI or status after the fixture run and confirm it is not still pending; no security probing.

### Expected results

1. The workload view identifies the approved local target, purpose and exact scope for the fixture.
2. The created request has a visible stable ID, the declared local target and a pending approval state.
3. The denied request shows an audit decision with no local effect receipt for that ID.
4. The explicitly approved request produces one matching local receipt, and the audit records its exact action and decision.
5. The supported status view reflects each fixture's terminal state and clears it from pending approvals.

### Negative / recovery cases

- Decline a benign fixture request in the queue, then refresh its normal status view. It remains denied with an audit decision and has no mock receipt, while a separate approved fixture keeps its own receipt.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Review identifies the exact authorized mock request, its target and decision.
- Decline yields no effect; approved fixture yields one matching receipt.
- Completed, denied or expired status and audit correspond to observed outcomes.

### Fail criteria

- Approval target or decision is ambiguous, or receipt does not match declared action.
- Unapproved mock effect, unexpected duplicate or completed request shown as pending.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Fixture configuration label, redacted request/decision IDs, local receipt count, actual audit/expiry status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-04: Skillstore package contract

**User job:** Adopt reviewed skills

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Skillstore, Agent Home

**Role:** Package author, independent reviewer and operator adopting the pinned fixture

**Severity:** P0

### Preconditions / fixtures

- Skillstore stable release and any separately claimed preview build, isolated registry, harmless reviewed text-only skill versions and disposable Home/runtime.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open actual registry and identify documented package fields, author/reviewer roles and supported install route.
2. Submit harmless valid and ordinary validation-invalid fixture metadata through supported interface; verify visible acceptance/rejection and no change to accepted content.
3. Review accepted fixture version using separate role and capture its decision, version and digest.
4. Install or adopt only the reviewed fixture through documented route; inspect resulting local version/digest and verify benign sample behavior.
5. If supported, restore previous reviewed fixture version using the documented rollback path; otherwise record limitation. Compare registry receipt and installed state.

### Expected results

1. The live registry labels the documented package fields and separates author, review and install workflows.
2. The valid fixture is accepted, and the invalid fixture receives field-level validation without changing the accepted version or digest.
3. The separate reviewer records a decision for precisely the accepted version and its digest.
4. Installation identifies the reviewed version and digest in local state, and the benign sample produces the expected result.
5. Supported rollback restores the named earlier reviewed version with matching local digest and receipt. An unavailable rollback lane is recorded as a limitation.

### Negative / recovery cases

- Submit the ordinary invalid metadata fixture beside the accepted package. The registry names the invalid field, and the accepted version and installed digest continue to match the reviewed artifact.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Package validation is explicit and accepted artifact matches reviewed version.
- Installed version and receipt agree with approved content, role and behavior.
- Supported rollback restores identified reviewed version or unsupported lane is labeled.

### Fail criteria

- Rejected/unreviewed fixture is presented as approved or installed.
- Installed digest mismatches reviewed item, rollback status ambiguous or review history lost.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Package versions/digests, validation and review receipts, Home/runtime readback, rollback result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-05: Router provider contract

**User job:** Route models predictably

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Model Router

**Role:** Operator registering named local endpoint fixtures and caller checking routing

**Severity:** P0

### Preconditions / fixtures

- Actual Router build and local deterministic model fixtures with separately documented text/tool/vision capability declarations; no paid provider accounts.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Register supported fixture endpoints through documented UI/configuration; record alias names and expected benign response markers.
2. Send one valid text request to each applicable alias and compare actual response marker with visible route selection.
3. Exercise a normal user-facing request requiring a capability unavailable on the chosen fixture; record documented compatibility error, without probing security boundaries.
4. Observe health/readiness from Router and compare with known fixture availability. Stop one fixture through ordinary local controls.
5. Restore fixture and use the documented route selection or fallback only when explicitly configured; verify next response and visible health state.

### Expected results

1. Registered alias entries identify the intended configured fixtures and the expected response markers are captured separately.
2. Each valid alias request yields its expected real fixture marker and Router attributes it to the matching route.
3. The incompatible operation returns the documented capability error for the selected fixture while keeping routing within configured policy.
4. Observed health agrees with each fixture's availability, including the designated stopped endpoint after a relevant observation.
5. After restore the next request follows documented route or configured fallback behavior and the observed health reflects the recovered fixture.

### Negative / recovery cases

- Select the text-only fixture for a documented operation requiring tools. Router identifies the capability mismatch and the other fixture records no fallback request unless the profile explicitly configures it.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Alias selection maps real fixture response to expected route and capability.
- Capability mismatch yields actionable documented error; no silent route widening.
- Health/fallback status matches actual fixture availability and configured policy.

### Fail criteria

- Opaque failure prevents understanding required capability or route.
- Unexpected provider/route selected or green health status contradicts observed fixture result.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact Router/fixture builds, alias matrix, response markers and route/status screenshots, failure and recovery records.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-06: Harness MCP/A2A/ACP contract

**User job:** Compose agents

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Harness, ACP

**Role:** Harness operator and assigned local A2A peer using a disposable workspace

**Severity:** P0

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Connect only documented local fixture MCP tools and inspect exposed capabilities.
2. Delegate a harmless local fixture task to an assigned A2A test peer through supported route and verify actual result.
3. Use supported ACP fixture session for a bounded ordinary exchange; record exact session and result.
4. Use normal supported owner tool revocation after explicit fixture approval; check displayed capabilities and retained prior evidence.

### Expected results

1. Harness lists only the documented fixture MCP tool capabilities admitted by the selected profile.
2. The assigned A2A fixture peer returns the expected benign result through a traceable task or result identity.
3. The ACP exchange yields the expected bounded response associated with its actual session ID.
4. The documented revocation is reflected in the exposed capability list, and prior recorded evidence remains readable.

### Negative / recovery cases

- Use the documented owner revocation for one previously allowed fixture MCP tool. A fresh capability check omits that grant, and the earlier authorized result remains readable in the correct session.
- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Scoped tools/revocation

### Fail criteria

- Privilege leak

### Blocked criteria

- Block missing documented supported interface, local peer/fixture dependency, session or approval for any fixture grant; a tool-list/capability display is not completion evidence.

### Evidence

- Transport/version, fixture peer/session IDs, scoped capability summary, benign returned artifact/receipt, ordinary revocation status and per-interface result.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close local ACP/MCP/A2A sessions, revoke disposable fixture grants through supported workflow, stop local peers and retain redacted receipts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-07: Messaging connector contract

**User job:** Bridge chat safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Chat Connector, Harness

**Role:** Fixture conversation user and operator controlling the disposable backend

**Severity:** P1

### Preconditions / fixtures

- Actual supported Messaging local connector fixture, two isolated synthetic identities/conversations, deterministic benign model response; no official provider assumed.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Inspect documented channel/identity mapping and choose fixture conversation and backend; record supported delivery lane.
2. Send unique harmless message via ordinary supported test interface and observe one corresponding reply, with correlation IDs and retained transcript.
3. Exercise documented local mock approval if supported, recording exact prompt, actor and resulting fixture status; otherwise label unavailable.
4. Stop or disconnect only disposable fixture backend using normal controls; send a distinct harmless message and observe delivery/error state.
5. Restore service and follow documented retry/cancel behavior; send a fresh message, compare transcript and receipt counts and separate fixture from real provider evidence.

### Expected results

1. The fixture mapping identifies the intended conversation, channel identity, backend and documented delivery lane.
2. The unique message produces one corresponding reply in that conversation, with matching correlation evidence and retained transcript.
3. The mock approval, when supported, shows its exact prompt, fixture actor and actual result. An unavailable approval lane is identified explicitly.
4. The distinct message during the outage appears with the documented delivery, pending or error state for that fixture.
5. After normal recovery the fresh message produces its expected reply without duplicate receipts, and the evidence keeps fixture activity separate from real provider qualification.

### Negative / recovery cases

- Disconnect only the selected disposable backend and send one distinguishable message. The transcript gives its actual pending or failure state. After restore, a fresh message receives one correlated reply.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Message and response correlate to intended conversation and identity.
- Delivery and mock approval state identify actual outcome, not merely saved configuration.
- Recovery retains transcript and correct correlation without unexpected duplicate.

### Fail criteria

- Lost/duplicated message, wrong conversation identity or ambiguous delivery.
- Local connector simulation falsely described as proof of real provider delivery.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Build, test interface, harmless correlation IDs and redacted transcript, outage/recovery status, receipt counts.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-08: Manager inventory contract

**User job:** Operate suite truthfully

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager

**Role:** Local fleet owner comparing registration status with one fixture native service

**Severity:** P0

### Preconditions / fixtures

- Actual Manager build with one local supported registered native app/service and one deliberately unavailable benign fixture; record release versus source workflow.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Setup/inventory and use normal documented registration to identify exact host/app and status kind; preview configuration before approving fixture-only change.
2. Register working fixture and compare inventory object, visible health and actual native first-use response.
3. Stop only disposable registered service through supported control, or use documented unavailable test fixture; refresh inventory and compare reason/freshness.
4. Restore approved fixture setup/service and verify the same resource identity is retained, its native UI actually responds and status updates.
5. Open application through Manager and normal native sign-in, confirming destination and account boundary; compare status API with displayed state using documented read interface.

### Expected results

1. The preview identifies the exact fixture host, app, status kind and proposed registration before applying the change.
2. The resulting inventory entry matches the registered identity, and the native app independently produces the expected first-use result.
3. After refresh, the unavailable fixture is labeled with its applicable reason and observation freshness.
4. The restored resource keeps its stable identity, returns a real native response and gains an updated observed state.
5. The launch reaches the registered destination and documented native account boundary, and the supported status response agrees with the visible inventory.

### Negative / recovery cases

- Stop the exact disposable service selected in inventory and refresh. The entry shows its unavailable observation and retains the resource ID; restoring the service updates the same entry and the native UI responds.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Inventory and native state correlate to exact registered host/resource.
- Unavailable versus observed/ready states are clearly distinguished, with truthful timestamps.
- Repair preserves resource identity and real app responds; credentials remain private.

### Fail criteria

- Green inventory masks broken app, duplicate resource or misleading ready status.
- Wrong destination, unsupported auto-login claim, or status response inconsistent with UI.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Resource ID, preview and receipt, health/readback and native response before/after recovery, redacted UI capture.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
