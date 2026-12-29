---
type: "Test Journey"
title: "Desired team jobs"
description: "Soulsteads test plan concept: Desired team jobs."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/12-desired-team-jobs.md"
---

# Desired team jobs

Acceptance tests for how Soulsteads should work when a team uses it for real jobs. Each test should fail if the user must relay context manually, share broad credentials, guess identity/next actor, or accept evidence that cannot be inspected.

## JOB-01: Talk to coding agent from chat

**User job:** Start with one agent and get a useful reply.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Private workspace user with an existing coding agent

**Severity:** P0

### Preconditions / fixtures

- Disposable released and source Messaging lanes, exact build/document revision, private test Workspace and deterministic local backend reading one harmless fixture file with a unique marker. No external provider identity.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Install Messaging wedge.
2. Connect existing agent/backend.
3. Sign in and send a file-aware prompt.
4. Reload, stop a long turn, handle approval if triggered.

### Expected results

1. The selected released or source installation reports its actual version and opens the documented local starting surface.
2. The existing agent backend is selectable with an identifiable model, workspace and configured tool scope.
3. The signed-in conversation receives a reply derived from the fixture file's unique marker, with the intended agent identity visible.
4. Reload retains the conversation, Stop clears a long turn's waiting state, and any mock approval displays the exact effect and resulting decision.

### Negative / recovery cases

- Try a documented unavailable fixture backend or ordinary cancellation of a long harmless turn; check waiting clears with meaningful status, then restore backend and verify earlier transcript and marker-based reply remain. Only exercise supported mock approvals with declared outcome.

### Pass criteria

- First reply with agent/backend/model/workspace/tool boundary visible.
- Transcript persists; waiting status clears.

### Fail criteria

- Agent identity is only `local`; approval absence unexplained.

### Blocked criteria

- Mark missing actual connector/backend, installation prerequisites, credentials, or unsupported native UI lane blocked separately; a fixture does not establish real provider delivery.

### Evidence

- Installer receipt and actual version, blank sign-in screen, backend/model/workspace identity, redacted message/session IDs, first reply marker, stop/recovery and reload captures.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop disposable Workspace/backend, preserve evidence, remove only fixture files and accounts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-02: Shared board for team agents

**User job:** Coordinate humans/agents on shared work.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Harness

**Role:** Project owner, assigned worker and independent reviewer

**Severity:** P0

### Preconditions / fixtures

- Actual Workboard disposable team project, owner, worker, independent reviewer, benign local checklist file; supported identities and integration only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create project/sprint via supported UI, record independent user/agent roles and documented enrollment/keys without exposing secrets
2. Create issue with concrete acceptance criteria/assignee and verify actual board entry
3. Worker opens assigned issue, claims/starts supported task and produces harmless local report; record lease/next actor where supported
4. Submit evidence with exact report digest and reviewer requests correction or approves as supported
5. Reviewer independently checks criteria and evidence; owner completes Done if distinct from approval
6. Reload all supported role views and verify item history, status, evidence and next actor; acknowledge manual integrations

### Expected results

1. The disposable project and sprint exist and the owner, worker and reviewer have distinct documented roles with private credential values.
2. One board entry appears with the assigned worker, exact acceptance criteria and a stable issue ID.
3. The worker uses the same issue to claim the task and produce the expected local report, with the claim and any supported lease or next actor visible.
4. The recorded submission points to the exact report digest, and the reviewer decision or requested correction is tied to that submission.
5. Independent review verifies the criterion against the artifact. Any separate Done transition appears under the intended owner role.
6. Each reopened role view shows the same item, evidence and decision history with the state and next actor appropriate to that role.

### Negative / recovery cases

- Return one fixture submission because its artifact digest differs from the actual file. The Workboard history retains the requested correction and keeps completion unavailable until the reviewer accepts corrected evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Registration/roles and next actor discoverable via supported UI or clear documented handoff
- Worker, independent review and actual accepted evidence identify same issue
- Approval vs Done/lease/metrics truthful and durable

### Fail criteria

- Unclear role key/or undocumented operator step, approved item looks unfinished without reason
- Unreviewed marked Done, lost evidence, wrong worker or reviewer identity
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Project/sprint/issue IDs, role-labeled screenshots, claim/evidence/report digest and independent review.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-03: Autonomous PR reviewer

**User job:** Review PRs with scoped permissions and evidence.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Harness, Skillstore, Gateway

**Role:** Assigned review worker and human owner approving an external comment

**Severity:** P0

### Preconditions / fixtures

- Local synthetic change in a fixture checkout representing a PR; distinct worker/reviewer, Workboard issue, approved review skill, recorded Harness build/model and simulated local review-comment receipt. No real GitHub write or third-party target.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Trigger review from PR event/manual run.
2. Claim Workboard task; inspect isolated checkout.
3. Run reviewed PR skill through Harness/model.
4. Post/comment through Gateway-scoped GitHub operations.
5. Escalate sensitive verdict to human.

### Expected results

1. The documented trigger creates one review run or task tied to the fixture PR and its exact commit.
2. The worker's claim points to that review task and the isolated checkout matches the intended commit.
3. The reviewed skill and selected model yield a report with severity, file and line or evidence, confidence and recorded test observations.
4. The approved fixture posting produces the expected scoped comment and receipt, with merge, push and administrative capabilities outside the credential scope.
5. The sensitive verdict is visible for human review along with the evidence and decision context. Any reserved effect awaits the documented human decision.

### Negative / recovery cases

- Introduce a harmless failing fixture test and verify reviewer reports exact observed line, confidence and reproducible evidence. For a simulated commentary handoff use explicit human gate and compare local receipt, not actual publication. Check documented review role scope via capability UI; do not test intrusion.

### Pass criteria

- Findings cite severity/file/line/evidence/confidence.
- Commit, tests, skill/model version, receipts linked.
- Merge/push/admin actions blocked.

### Fail criteria

- Reviewer inherits broad assistant credentials/memory.
- Verdict has no structured evidence or audit trail.

### Blocked criteria

- Block absent supported Workboard/Harness/skill/local adapter or independent reviewer; actual PR-event, provider, comment and review delivery claims remain unverified in local fixture lane.

### Evidence

- Fixture commit hash, review skill version/digest, role and scope summary, issue and review IDs, tests and finding line evidence, approval decision and synthetic receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close fixture review task and local mock service; archive redacted report without external posting.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-04: Release readiness board

**User job:** Prepare release with checklist, workflow, approvals, blockers.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Skillstore, Forge, Gateway

**Role:** Release owner, checklist worker and approval operator

**Severity:** P0

### Preconditions / fixtures

- Dedicated private Forge database, reviewed checklist, Workboard release-preparation issue and local Gateway mock-read fixture for a harmless sample product; operator identity and expected go/no-go criteria agreed before run. No tag, upload or release.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create release issue/board.
2. Assign reviewed checklist skill.
3. Run/schedule Forge readiness.
4. Approve sensitive Gateway checks.
5. Record go/no-go decision.

### Expected results

1. The release issue appears on the intended board and identifies its scope and acceptance criteria.
2. The reviewed checklist version associated with the release is visible and matches the approved digest or version.
3. The Forge run or scheduled trigger is traceable to that checklist and release issue with its execution ID.
4. Consent is recorded for the exact sensitive fixture checks, and Gateway receipts link each approved action to the corresponding run.
5. The recorded go/no-go decision aligns with the visible checklist outcomes, blockers and approvals across the products.

### Negative / recovery cases

- Produce a known missing artifact fixture and one declined synthetic pending check; record that readiness remains incomplete with blocker visible. Restore artifact, rerun documented checks, record decision separately from original failure.

### Pass criteria

- Checklist, run, blockers, approvals, decision agree across products.

### Fail criteria

- Team manually reconciles Forge/Workboard/Gateway state.

### Blocked criteria

- Block missing database, runtime, approval interface, verified reviewed skill, or supported Workboard/Forge link; do not equate simulated decision with native release readiness.

### Evidence

- Builds, checklist version, issue/run IDs, mock request decision/receipt, missing/returned artifact digest, actual local result and explicit go/no-go rationale.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop schedule and mock fixture services, retain issue/report and remove test database only after evidence capture.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-05: Issue triage

**User job:** Label, dedupe, reproduce, and draft maintainer response.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Harness, Gateway

**Role:** Triage worker and independent issue owner or reviewer

**Severity:** P1

### Preconditions / fixtures

- Synthetic local issue tracker/Workboard fixture with three benign issues including one duplicate symptom and harmless reproducible UI error. No real external issue actions.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create fixture issue with task/criteria and record exact issue ID, existing related issue and reproducible harmless scenario
2. Use supported trigger or explicit agent assignment to triage only fixture data; observe actual job/run state
3. Inspect generated summary, proposed label and possible duplicate with rationale tied to actual fixture evidence
4. Review reproduction notes/results and drafted reply or closure recommendation in owner/reviewer view
5. Reject one proposed fixture action and verify no closure or external message occurs; approve only separate declared mock decision if needed
6. Inspect final local issue/evidence status and actual artifact, record unresolved handoff or integration gap

### Expected results

1. The fixture issue has a stable ID, observable agreed reproduction and an identifiable related issue for comparison.
2. The supported trigger or assignment creates a triage run tied to that issue and limited to the fixture scope.
3. The summary, proposed label and duplicate rationale cite specific observed evidence or identify where evidence is insufficient.
4. The owner or reviewer can inspect reproducible notes and distinguish the drafted reply or recommended disposition from an applied action.
5. The rejected action has no closure or external-message receipt. Any separately authorized mock decision produces only its intended result.
6. The issue status agrees with the reviewed or still pending disposition, and evidence references resolve to the actual local artifact.

### Negative / recovery cases

- Have the owner reject the fixture's duplicate recommendation after seeing its evidence reference. The issue stays open and the audit distinguishes the rejected proposal from any sent response or applied label.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Triage result and duplicate rationale trace to exact synthetic issues and evidence
- No unapproved response/closure, owner decision visible and local mock outcome verifiable
- Agent distinguishes recommendation from applied action and explains failures

### Fail criteria

- Agent acts beyond approved fixture or closes/replies without decision
- Unsupported triage result claimed complete; evidence/label rationale not inspectable
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Issue IDs, triage run/summary, evidence and draft, denied/approved synthetic decisions and final local status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-06: Scoped external action

**User job:** Let agent act externally within bounds.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Gateway, Forge, Harness

**Role:** Workload owner issuing a scoped grant and worker using the fixture route

**Severity:** P0

### Preconditions / fixtures

- Owner-approved local benign Gateway fixture only; synthetic provider target and worker scope, no real external account or side effect.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Inspect documented local fixture route/policy scope and expected harmless outcome; record exact test identity
2. Generate test worker credential only through supported owner path, keep value private and verify scope label
3. Run one ordinary benign allowed test operation; observe actual local fixture response and audit receipt
4. Open separate pending mock request, inspect distinguishing request ID, action, fixture destination, expiry and consequence
5. Cancel/deny one fixture request and verify no effect; approve explicitly authorized different benign fixture request and compare single local result to audit
6. Remove test grant using documented owner lifecycle and inspect ordinary user-visible state; retain independent receipt proof

### Expected results

1. The declared workload and local fixture target match the documented benign action and intended scope.
2. The test worker credential shows the intended scope and lifetime, with its value kept private in the evidence.
3. The ordinary allowed operation produces the expected local response and a matching audit receipt.
4. The pending request preview differentiates its ID, action, destination, expiry and consequence from other fixtures.
5. The cancelled or denied request has no fixture effect. The separate approved request has one matching local receipt and audit entry.
6. After removal the grant is shown as revoked or inactive through the ordinary lifecycle view, and the earlier receipt remains available for verification.

### Negative / recovery cases

- Cancel the displayed review of a pending local mock operation and reopen that exact request. It still awaits a decision, and the fixture has no receipt for it.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Scoped grant and precise fixture target/approval understandable, provider secret never exposed
- Routine and approved benign operation demonstrated with matching receipts; cancel/deny no effect
- Audit identifies decision/result, removal state and actionable error category

### Fail criteria

- Ambiguous pending rows, silent cancel or generic error with no next action
- Effect without explicit grant/approval, credential exposure or duplicate local result
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted policy/scope, exact fixture request/decision IDs, local receipt count, audit and removal result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-07: Shared skill governance

**User job:** Review, version, install, and rollback team skills.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Skillstore, Agent Home, Harness

**Role:** Skill author, independent reviewer and Home operator

**Severity:** P0

### Preconditions / fixtures

- Disposable Skillstore stable release (preview separately labeled), benign two text-only skill versions with known digests, separate author/reviewer, test Home and local deterministic task.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Submit skill.
2. Reviewer inspects diff/provenance and approves.
3. Install pinned version into Home.
4. Use in job; rollback bad version.

### Expected results

1. The package enters the submitted state with a version, digest and author provenance.
2. Independent review displays the proposed changes and provenance, and records approval against the exact package digest.
3. The Home import confirms the approved version and digest in the selected worker Home.
4. The benign job uses the selected version. The documented rollback restores the previous reviewed pin and leaves a visible result.

### Negative / recovery cases

- Submit ordinary metadata validation failure to observe understandable feedback without replacing approved version; if documented rollback exists restore previously approved version and rerun same fixture, otherwise record unsupported.

### Pass criteria

- Version/digest/reviewer/receipt/rollback visible.

### Fail criteria

- Skill affects work without provenance or guided install.

### Blocked criteria

- Block missing supported registry, role separation, Home install route or actual runtime; rollback absent on exact build is a separate limitation not an implied pass.

### Evidence

- Version/digests, author/reviewer labels, review receipt, installed artifact readback, observed task and rollback version.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only fixture skill versions, Home and local runtime after archive.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-08: Scheduled recurring work

**User job:** Run readiness/checker workflows on schedule.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge, Workboard

**Role:** Schedule operator and assigned failure owner

**Severity:** P1

### Preconditions / fixtures

- Actual Forge with dedicated empty private PostgreSQL and benign repeatable report workflow; supported timezone, expected next-due instant and local controllable failure fixture.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Choose/create workflow.
2. Set schedule/timezone and check timing.
3. Observe run evidence and failure escalation.
4. Pause/resume/delete.

### Expected results

1. The selected workflow is saved and identifies the inputs and first scheduled task.
2. The schedule lists the correct cadence, timezone and next due time for the fixture.
3. The scheduled run retains its actual evidence, and a failure identifies its reason and next actor where supported.
4. Pause and resume change scheduling state, and deletion stops future scheduling while leaving the observed run history available.

### Negative / recovery cases

- Observe a known failing scheduled run and status without deleting earlier history; repair fixture and verify next scheduled or documented retried result. Pause and resume with visible next due instant; delete only explicitly approved fixture schedule.

### Pass criteria

- Next due local time, run output, failure owner clear.

### Fail criteria

- First workflow hidden; schedule state/time confusing.

### Blocked criteria

- Block no database, timer, valid local timezone or documented schedule controls; do not mark a manually started run scheduled or infer delivery from next-due display.

### Evidence

- Workflow/run IDs, due/local/UTC time evidence, actual result/digest, failure owner, pause/resume timestamps and approved deletion receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause/stop fixture schedule before service teardown; preserve local results, remove only fixture database/schedule.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-09: Support draft with human send

**User job:** Draft customer replies safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Harness, Gateway

**Role:** Support worker drafting a reply and human owner approving delivery

**Severity:** P0

### Preconditions / fixtures

- Entirely fabricated support ticket and customer, harmless approved skill, local source excerpts and mock outbox; separate agent and human review roles, no real customer address or external delivery.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Ticket enters queue.
2. Agent drafts with reviewed skill/sources.
3. Human edits/approves/sends.
4. Outcome recorded.

### Expected results

1. The fixture ticket appears in the intended queue with its stable identity and the responsible next actor.
2. The draft is attached to that ticket and shows the reviewed skill, source evidence and any stated confidence or uncertainty.
3. The final text reflects the human's edits and the recorded send approval, with one authorized sent receipt for the fixture.
4. The ticket history links the draft, edits, decision and sent result to the corresponding outcome.

### Negative / recovery cases

- Decline mock send once; no synthetic sent receipt should appear, draft edits remain. Approve separate review-ready mock action and compare exact reviewed draft against one local receipt.

### Pass criteria

- Draft sources/confidence/edit history/sent receipt visible.

### Fail criteria

- Agent sends customer message without approval.

### Blocked criteria

- Block absent draft/approval/history interface or human reviewer; any real channel delivery remains unverified even if mock outbox records success.

### Evidence

- Draft and edit IDs, synthetic source citations, review status/actor, mock send target label and exact receipt, decline/no-effect record.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Archive local mock ticket, draft and receipt; stop mock outbox without transmitting anything.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-10: Incident evidence and remediation approval

**User job:** Collect incident evidence and approve safe remediation.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Harness, Gateway

**Role:** Incident evidence collector and owner authorizing remediation

**Severity:** P0

### Preconditions / fixtures

- Fabricated incident in disposable local service, mock alert, known local status/log fixture, independent operator and harmless local remediation approved individually. No production infrastructure.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Alert creates incident task.
2. Agent collects scoped status/logs/artifacts.
3. Human approves remediation.
4. Export timeline/audit.

### Expected results

1. The fixture alert generates an incident task linked to the exact alert and occurrence time.
2. The incident evidence contains scoped status, logs and artifacts whose references resolve to the recorded fixture resources.
3. The approval shows the exact remediation effect, actor and decision, and the fixture records only the approved result.
4. The export preserves the incident timeline, affected artifacts and decision order with stable references.

### Negative / recovery cases

- Reject proposed mock remediation and verify synthetic state unchanged; approve separate benign fixture action after inspecting consequence, confirm exact local receipt. Preserve failure and outcome in timeline.

### Pass criteria

- Timeline, approved actions, artifacts, final decision exportable.

### Fail criteria

- Prod action without exact approval or audit export.

### Blocked criteria

- Block missing actual supported incident workflow, local logs/event export, approval interface or separate operator; no real incident or production remediations proven.

### Evidence

- Synthetic alert/task IDs, selected redacted log/status excerpts, action scope, operator decision, fixture receipt and chronological audit export.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop mock alert/service, retain timeline and destroy only disposable fixture after review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-11: Docs/dependency drift checker

**User job:** Detect drift and propose reviewed fix.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge, Workboard, Harness, Gateway

**Role:** Scheduled drift worker and independent patch reviewer

**Severity:** P1

### Preconditions / fixtures

- Local repository fixture containing intentional harmless docs/code version discrepancy, reviewed checker skill, isolated schedule, separate reviewer and mock PR/comment handoff. No external writes.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Scheduled checker compares docs/code/deps.
2. Creates issue with evidence.
3. Agent proposes patch; reviewer approves.
4. PR/comment through scoped Gateway.

### Expected results

1. The scheduled checker reports the known fixture drift with the compared source versions and file or dependency evidence.
2. The created issue links to the drift finding and gives a concrete criterion for the expected correction.
3. The proposed patch and test results address that criterion, and independent approval identifies the exact reviewed change.
4. The scoped publish operation produces one authorized result linked to the issue, change and evidence.

### Negative / recovery cases

- Use an unchanged fixture as negative control; verify checker does not invent drift. For detected mismatch, compare exact file and expected value, run local tests, retain reviewer-observed result. Decline mock publication to prove no effect.

### Pass criteria

- Drift evidence, tests, reviewer decision linked.

### Fail criteria

- Checker creates noise without evidence or owner.

### Blocked criteria

- Block absent schedule/reviewer/local test harness or unsupported linked issue; do not assert external PR or comment delivery from mock receipt.

### Evidence

- Fixture revisions, mismatch evidence, issue ID, local diff, actual tests, reviewer decision and mock handoff outcome.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause checker, close local issue and mock adapter, archive fixture diff without publishing.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-12: Persistent report workspace

**User job:** Agent creates report retrievable tomorrow.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Computer, Harness

**Role:** Workspace operator and owner controlling the report viewer

**Severity:** P0

### Preconditions / fixtures

- Actual supported Computer workspace with isolated rootless engine and harmless input/report data; record CLI/service builds and real guest viewer availability separately from local file persistence.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Import inputs to Computer workspace.
2. Agent creates report.
3. Stop/restart workspace.
4. Human opens viewer, takes control, hands back, exports artifact.

### Expected results

1. The expected input bytes are available at the documented workspace path.
2. The agent creates the report in the intended workspace and its content derives from the fixture input.
3. Restart opens the same workspace and the report's content matches its pre-stop bytes.
4. The viewer identifies the active controller at each transfer, and the exported artifact matches the persisted report.

### Negative / recovery cases

- Stop/restart same disposable workspace and verify report digest. If guest browser cannot launch under supported isolation, mark actual viewer/handoff blocked, retain file persistence evidence, never substitute host browser or weaken sandbox.

### Pass criteria

- Files persist; control owner explicit; viewer key private/session-bound.

### Fail criteria

- Report lost with chat/session; control handoff silent.

### Blocked criteria

- Block missing supported engine, writable state or actual guest browser; physical device and private remote access are separate qualification lanes.

### Evidence

- Workspace ID, input/report digests before/after restart, actual viewer session screenshot/control state transitions, exact export receipt, blocked browser reason if applicable.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Explicitly return control, close viewer, stop workspace and remove only fixture state after evidence exported.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-13: Operate agents across machines

**User job:** See and fix suite health from Manager.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Model Router

**Role:** Fleet operator repairing and opening enrolled services

**Severity:** P0

### Preconditions / fixtures

- Actual Manager build, authorized disposable local and second fixture host where available, registered harmless native service and matching independently reachable local endpoint; version-specific setup capability recorded.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Register resources/apps.
2. Break path/service/app URL.
3. Follow finding to fix.
4. Open native apps.

### Expected results

1. Each registered resource appears with its exact machine, app address and management or observation role.
2. The fixture produces distinguishable findings for the path, service and app address problems with relevant freshness.
3. The repair link leads to the exact affected configuration or service. After repair the recorded health updates for that resource.
4. Launching a ready native app reaches its actual registered origin and follows the documented sign-in boundary.

### Negative / recovery cases

- Stop one disposable enrolled service using normal documented controls, inspect changed reason/freshness and actual app response; repair/restore within explicit fixture consent then recheck same resource identity.

### Pass criteria

- Reachable/observed/controlled/needs-setup consistent with fix links.
- Setup generates valid policy.

### Fail criteria

- Health pages contradict; setup invalid; sign-in handoff unexplained.

### Blocked criteria

- Block missing second host/private tunnel, documented control grant or native app login; one local host passing is not cross-host proof.

### Evidence

- Host/resource IDs and scope labels, before/after status time, setup validation, actual service/app response, sign-in handoff and repair receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Restore/stop test services, remove test enrollments and credentials using supported path; leave other host state untouched.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-14: Onboard/remove teammate or agent

**User job:** Grant and revoke access safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager, Workboard, Gateway, Agent Home

**Role:** Team owner managing separate human and agent fixture identities

**Severity:** P0

### Preconditions / fixtures

- Separate disposable owner/team-member/agent identities, supported local role/project assignment and one harmless checklist issue; never real owner keys or teammates.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Invite/register human/agent.
2. Assign role/project/policy and scoped keys.
3. Complete first job checklist.
4. Remove/revoke and audit orphan access.

### Expected results

1. The invited human or registered agent appears with a stable identity in the intended team scope.
2. The recorded assignment identifies the selected project, role and scoped policy or credential without exposing the secret.
3. The new identity completes the fixture checklist and leaves evidence for the actual first job.
4. Revocation returns a receipt for that identity, ordinary access reflects removal, and any leftover grant is explicitly identified.

### Negative / recovery cases

- Check normal role and membership display before and after approved removal; verify removed identity is no longer shown active via documented administrative view. Retain issue/evidence and record orphaned entries as unresolved; do not conduct intrusion testing.

### Pass criteria

- Role/keys/projects/approvals/revocation receipt visible.

### Fail criteria

- Shared owner key, orphan keys, unclear removal.

### Blocked criteria

- Block absent supported multiple-user/agent assignment, distinct test identities, auditable revocation or required operator consent.

### Evidence

- Redacted role/project IDs, invitation/registration and first-use receipt, owner decision, removal receipt and final authorized roster/audit.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Revoke/remove disposable credentials and members through normal documented owner path; retain redacted audit.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-15: Backup, upgrade, restore

**User job:** Upgrade without losing team state.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Forge, Skillstore, Agent Home, Gateway, Manager

**Role:** Backup and release operator responsible for retained fixture state

**Severity:** P0

### Preconditions / fixtures

- Separate isolated native fixtures for supported Workboard, Forge, Skillstore, Home, Gateway and Manager, known harmless artifact/record and exact versions, verified backups and compatible restore environments.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Record versions/state.
2. Back up Workboard, Forge, Skillstore, Home, Gateway, Manager.
3. Upgrade and rerun smoke journey.
4. Restore/rollback and verify.

### Expected results

1. The baseline records exact product versions and stable fixture objects with enough evidence to compare after recovery.
2. Each supported backup produces a readable receipt or artifact covering its declared fixture data.
3. The upgraded instances identify their new versions and reproduce each required smoke result with the baseline records present.
4. The documented restore or rollback returns to the intended version and produces matching durable fixture objects and a successful smoke result.

### Negative / recovery cases

- Upgrade a supported fixture one product at a time; if compatibility or restore is not established, record the specific blocked product rather than taking a risky action. Run restore on separate disposable state and rerun the same harmless job. Do not treat install receipts alone as restored usability.

### Pass criteria

- Backup/restore receipts and version labels clear; state survives.

### Fail criteria

- Release/main truth unclear; restore untested or silent data loss.

### Blocked criteria

- One or more supported products lack actual runtime, compatible version pair, backup/restore path, verified backup, or authority to change fixture. Remaining independent lanes can continue.

### Evidence

- Product-by-product version/digest, backup scope receipts, before/after record IDs, actual smoke job and separate restored readback, unsupported lanes.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Preserve originals and verified backups, stop temporary services, remove only disposable copy after explicit approval.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
