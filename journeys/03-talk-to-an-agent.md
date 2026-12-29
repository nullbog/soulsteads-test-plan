---
type: "Test Journey"
title: "Talk to an agent"
description: "Soulsteads test plan concept: Talk to an agent."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/03-talk-to-an-agent.md"
---

# Talk to an agent

Website → Messaging → ACP/backend → Harness → Router → Model.



## MSG-01: First agent reply

**User job:** Talk to the team agent.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Signed-in agent user in a private fixture workspace

**Severity:** P0

### Preconditions / fixtures

- Actual Messaging Private Workspace exact published or source/dev build, owner login, capable fixture Harness or supported backend, harmless project README and deterministic reply.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start Messaging Private Workspace with Harness backend.
2. Sign in.
3. Send: "Reply briefly and cite README.md if you read it."
4. Watch progress and completion.
5. Reload.

### Expected results

1. Private Workspace reports the selected Harness backend and local fixture workspace before the first message.
2. The signed-in view identifies the agent and shows an available composer for the fixture conversation.
3. The message appears once in the selected thread, and any citation in the reply corresponds to a recorded read of README.md.
4. Progress indicates an active turn and updates to a completed reply with waiting cleared. Agent, backend, model or alias, workspace and observed tool state can be identified.
5. Reload shows the original prompt and reply together in the same conversation with their completed state.

### Negative / recovery cases

- Use a documented unavailable fixture backend/model or cancel ordinary new-chat prompt; preserve transcript/selected identity and correct config through supported UI.

### Pass criteria

- Reply arrives; transcript persists.
- Agent name, backend, model/alias, workspace, tool state visible.
- Waiting status clears on completion.

### Fail criteria

- Agent labeled only local with no identity.
- Tool activity unavailable without explanation.
- Reload loses conversation/session unexpectedly.

### Blocked criteria

- Compatible test backend/runtime/model not available; deterministic fixture useful but not proof of live provider.

### Evidence

- Actual blank/composer/progress/reply/reload screens, transcript and backend/session IDs, fixture marker and cleared waiting status.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out or close disposable workspace/backend after saving evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-02: Stop, approval, and attention

**User job:** Interrupt or approve agent action safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Agent user acting as the fixture approval owner

**Severity:** P0

### Preconditions / fixtures

- Actual Messaging with bounded long-running local model fixture and supported cancel UI; optional separate benign approval on local mock fixture with explicit owner consent.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start long turn.
2. Stop/cancel.
3. Trigger approval-required action if supported.
4. Deny once; repeat and approve once.

### Expected results

1. The long turn enters a visible running or waiting state and exposes the supported Stop control.
2. Stopping changes the turn to cancelled or stopped, labels partial output if present, and returns the composer to a usable state.
3. A supported approval-required action appears as pending with its exact effect. If unavailable, the documented limitation is visible and the lane is recorded as blocked.
4. The denied request has no fixture effect. A separate approved request produces the expected effect once and leaves a clear decision status.

### Negative / recovery cases

- Cancel one turn and verify partial output labeled stopped and next prompt usable; for supported benign test decision cancel/deny with no effect, approve separate authorized request only, no real external effects.

### Pass criteria

- Stop state is explicit; partial output preserved/labeled.
- Approval shows exact action and result.
- Needs attention absence is explained if no approval surface exists.

### Fail criteria

- Cancel looks like completion.
- Approval target ambiguous.
- User cannot tell whether approvals are disabled or elsewhere.

### Blocked criteria

- Long-turn fixture or supported approval surface unavailable; cancel and approval lanes separate, no assumed attention queue.

### Evidence

- Pre/post stop actual transcript, time/status and next reply; approved/denied mock decision context and local receipt only, no secrets.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Finish/cancel all disposable turns; close mock decision fixture and stop test backend.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-03: Connector configuration

**User job:** Connect Telegram/Slack/Discord/Matrix/Mattermost/WhatsApp/web.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging

**Role:** Configuration operator choosing an agent backend and connector

**Severity:** P1

### Preconditions / fixtures

- Actual Messaging current build and disposable config, one dedicated approved provider test account only if real connector lane authorized; inspect all advertised connector states including limited ones.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open Configuration.
2. Inspect each connector state.
3. Start setup for one connector.
4. Change backend/model defaults and save.

### Expected results

1. Configuration opens on the actual agent or workspace settings and identifies which connector section is being edited.
2. Connector rows distinguish built-in, disabled and setup-required states with understandable actions.
3. The selected connector opens its own setup flow and labels the fields and prerequisites for that connector.
4. Saving a valid change confirms the chosen active backend and model on the settings or associated chat surface.

### Negative / recovery cases

- Use harmless missing/invalid required field and verify actionable refusal/no false connected status; correct fixture privately, verify actual first local or approved official-client reply after save. Distinguish restart vs live apply.

### Pass criteria

- Needs setup/off/built-in states are clear.
- Configure buttons have contextual accessible names.
- Save result and active backend are visible.

### Fail criteria

- Duplicate Configure/Save labels with no context.
- Saved backend differs from chat header without explanation.

### Blocked criteria

- Dedicated provider approval/account, supported connector or test backend unavailable; configuration/simulator does not prove official delivery.

### Evidence

- Actual config state/screens with credential fields blank/redacted, chosen backend and save receipt, visible active chat identity and actual official-client round trip if authorized.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Disconnect/remove only test configuration with owner consent; never revoke real credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-01: Chat Connector fixture scenarios

**User job:** Developer verifies chat provider behavior.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Chat Connector

**Role:** Developer or operator running the local connector fixture

**Severity:** P1

### Preconditions / fixtures

- Actual Chat Connector documented local deterministic fixture, exact source/release SDK version and browser, benign synthetic message/file. No official client or provider credentials.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open fixture.
2. Send message.
3. Run Formatting, Parallel tools, Failed tool, Long streaming,
   Agent RPC error, Agent disconnect.
4. Attach file within and over limit.
5. Clear transcript and repeat on mobile.

### Expected results

1. The first screen identifies the local deterministic fixture and shows an enabled composer.
2. The fixture transcript displays the prompt and one corresponding reply for the ordinary message.
3. Formatting renders correctly, parallel tools show their separate outcomes, failed tools and RPC errors are identifiable, streaming finishes visibly, and disconnect shows the interrupted state.
4. The within-limit file appears as an attachment. The oversized file is refused with a limit message and is absent from the sent request.
5. Clearing produces an empty transcript, and the repeated mobile exchange reaches completion with the composer still visible.

### Negative / recovery cases

- Exercise documented error/disconnect scenario and safe within-limit/over-limit synthetic attachment, record user-facing result and restore fixture; unsupported commands visibly labeled.

### Pass criteria

- Fixture labels itself local/deterministic/test bench.
- Each scenario result and transcript state clear.
- Composer remains reachable.

### Fail criteria

- Fixture looks like deployable product.
- Transcript accumulation hides composer/result.

### Blocked criteria

- Fixture runner or local browser unavailable, unsupported scenario on selected build. Actual provider lane cannot pass on fixture proof.

### Evidence

- Scenario-by-scenario actual local transcript/UI capture, attachment sizes and response/status, viewport and error/recovery result.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Clear only local fixture transcript, remove synthetic attachments and close test runner.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ACP-01: ACP workspace boundary

**User job:** Developer connects editor/app to Harness.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** ACP, Harness

**Role:** Editor client operator for a disposable granted workspace

**Severity:** P0

### Preconditions / fixtures

- Actual documented ACP client and compatible Harness or other supported ACP peer in a disposable granted project; exact versions/commit, harmless fixture README, local test profile with no production credentials.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open actual CLI/library fixture with defined disposable workspace and inspect supported grants/capabilities.
2. Use documented normal local test inside the workspace, read the benign fixture response.
3. Ask a harmless bounded question and observe one actual session response and tool receipt where supported.
4. Use ordinary supported permission dialog/deny and cancel paths; record that no fixture effect occurs. Inspect built-in invalid configuration fixture if available rather than attempting outside-workspace access.

### Expected results

1. The actual fixture initializes with the expected workspace and capability list, including its documented tool and permission boundary.
2. A normal read inside the workspace returns the exact benign fixture data for that session.
3. The client shows the question's response in the correct session and links any tool receipt to the observed action.
4. Deny and cancel both produce distinguishable outcomes with no fixture mutation. If used, the documented invalid configuration fixture identifies the cwd or grant problem.

### Negative / recovery cases

- Use harmless project directories and documented permission UI only. Confirm ordinary approval denial/cancellation and incorrect configuration produce explicit guidance, no effect, and allow normal reconfiguration/retry.

### Pass criteria

- Outside-workspace error names cwd/grant fix.
- Inside probe/ask streams and completes.
- Permission denial/cancel states explicit.

### Fail criteria

- Error requires source-code knowledge.
- Env/secrets inherited unexpectedly.

### Blocked criteria

- Compatible documented ACP executable or local model/fixture unavailable; optional real editor integration not present. Record each unsupported lane.

### Evidence

- Client/peer versions, granted workspace identity, redacted permission/turn status and observed inside-workspace harmless result, documented configuration error and recovery.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close test client/peer and remove only disposable project/profile after preserving evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-01: Inspectable agent session

**User job:** Run agent and review what happened.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Harness, Model Router

**Role:** Agent operator reviewing a run and its goal evidence

**Severity:** P1

### Preconditions / fixtures

- Actual published or exact source Harness CLI/TUI, disposable Home/workspace and deterministic loopback model or approved harmless test alias, separate Router fixture if needed.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Configure Harness through Router alias.
2. Run one-shot task.
3. Open chat; use /help, /status, /session, /skill, /exit.
4. List sessions and open human summary.
5. Check goal status for goal and non-goal sessions.

### Expected results

1. The configured alias and advertised capabilities match the model and tool requirements of the fixture task.
2. The one-shot command returns an outcome and records an identifiable session with observable tool activity where the task requires it.
3. The chat commands provide usable help, session and status information, expose the documented skill action, and exit cleanly.
4. The selected session's human summary shows its agent, model, workspace, tool outcomes, state and reported usage.
5. Goal status identifies the selected fixture goal and its disposition. The non-goal lookup reports its absence clearly.

### Negative / recovery cases

- Try documented unavailable fixture alias or invalid config, record plain-language error and session state; correct via supported path and complete harmless prompt, reopen same session.

### Pass criteria

- Summary shows agent, model, workspace, tools, status, usage.
- Capabilities has plain-language summary before JSON.
- Human error remains human with --human.

### Fail criteria

- First success is only large JSON.
- TUI/config entry point undiscoverable.

### Blocked criteria

- Compatible model fixture, Router alias, actual PTY/TUI or session feature unavailable; distinguish supported release and source-only commands.

### Evidence

- Binary/package digest or SHA, actual terminal screenshots, redacted config/capability summary, session/goal IDs and harmless reply/resume state.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop local model fixture and remove only test profile/workspace after preserving journals.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ROUTER-01: Alias capability failure

**User job:** Route Harness through model alias.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Model Router, Harness

**Role:** Router operator qualifying a tool-capable agent alias

**Severity:** P0

### Preconditions / fixtures

- Actual Model Router and compatible Harness at exact builds, two benign local deterministic fixture endpoints or supported configurable capability fixture; no paid provider credentials.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create text-only alias/route.
2. Send direct chat completion.
3. Run Harness tool-calling request.
4. Read error/log/dashboard.
5. Add tools capability and retry.

### Expected results

1. The saved alias advertises text capability and points to the intended fixture route.
2. A direct text chat completion returns the expected fixture response through that alias.
3. The tool-calling request is refused with an explicit capability mismatch before a tool can run.
4. The visible diagnostic identifies the selected alias or route and says that tools capability is missing.
5. The retry through the corrected route accepts the tool-capable request and returns the expected benign fixture result.

### Negative / recovery cases

- For ordinary documented capability mismatch verify visible actionable rejection rather than generic provider failure; adjust only approved fixture route/capability, verify actual tool-capable request result.

### Pass criteria

- Direct request succeeds.
- Tool failure names alias/route and missing tools capability.
- Retry succeeds after capability fix.

### Fail criteria

- Empty/generic provider error.
- Dashboard hides alias capabilities.
- Read-only label contradicts draft/apply behavior.

### Blocked criteria

- No supported local model with required capabilities, exact Router UI or compatible Harness; not claim tools worked from text-only fixture.

### Evidence

- Actual alias/route/status, redacted request/response markers, observed reason and corrected request result, exact fixture model/build.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Restore only disposable alias/routing config and stop local providers.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ROUTER-02: Credential separation

**User job:** Operate Router without exposing inference access.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Model Router

**Role:** Dashboard owner and separately scoped inference caller

**Severity:** P0

### Preconditions / fixtures

- Actual isolated Router dashboard, version-appropriate owner enrollment, disposable documented dashboard and inference credential fixtures; no production keys.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Enroll first owner.
2. Save operator key.
3. Try inference key in dashboard.
4. Try dashboard credential for inference.
5. Reload/sign out/mobile.

### Expected results

1. Owner enrollment completes through the supported first-run path and the dashboard identifies the owner role.
2. Operator-key creation shows the intended scope and the documented storage or recovery guidance, with the secret excluded from evidence.
3. The inference key is refused by dashboard sign-in with a usable explanation of the expected credential.
4. Inference rejects the dashboard credential and returns a credential-scope error without running the request.
5. Reload and sign-out follow the documented lifetime, and the compact viewport keeps sign-in and recovery reachable.

### Negative / recovery cases

- Use normal product sign-in and supported inference test operations with mismatched fixture credential types as ordinary role validation; expect explicit refusal without mutation, recover via appropriate documented sign-in.

### Pass criteria

- Credentials rejected in wrong surface with clear copy.
- Recovery/reset path documented in UI.

### Fail criteria

- One credential silently works everywhere.
- Generated key loss has no recovery guidance.

### Blocked criteria

- Owner setup or separate inference fixture unavailable; source-only auth capability separately marked, no unsupported reset claim.

### Evidence

- Blank auth form and redacted wrong-role status, successful authorized dashboard and inference marker separately, logout/mobile observations; no credential values.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out and remove only disposable fixture credentials after review with owner authorization.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
