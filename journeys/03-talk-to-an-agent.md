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

### Steps

1. Start Messaging Private Workspace with Harness backend.
2. Sign in.
3. Send: "Reply briefly and cite README.md if you read it."
4. Watch progress and completion.
5. Reload.

### Pass criteria

- Reply arrives; transcript persists.
- Agent name, backend, model/alias, workspace, tool state visible.
- Waiting status clears on completion.

### Fail criteria

- Agent labeled only local with no identity.
- Tool activity unavailable without explanation.
- Reload loses conversation/session unexpectedly.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-02: Stop, approval, and attention

**User job:** Interrupt or approve agent action safely.

### Steps

1. Start long turn.
2. Stop/cancel.
3. Trigger approval-required action if supported.
4. Deny once; repeat and approve once.

### Pass criteria

- Stop state is explicit; partial output preserved/labeled.
- Approval shows exact action and result.
- Needs attention absence is explained if no approval surface exists.

### Fail criteria

- Cancel looks like completion.
- Approval target ambiguous.
- User cannot tell whether approvals are disabled or elsewhere.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-03: Connector configuration

**User job:** Connect Telegram/Slack/Discord/Matrix/Mattermost/WhatsApp/web.

### Steps

1. Open Configuration.
2. Inspect each connector state.
3. Start setup for one connector.
4. Change backend/model defaults and save.

### Pass criteria

- Needs setup/off/built-in states are clear.
- Configure buttons have contextual accessible names.
- Save result and active backend are visible.

### Fail criteria

- Duplicate Configure/Save labels with no context.
- Saved backend differs from chat header without explanation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-01: Chat Connector fixture scenarios

**User job:** Developer verifies chat provider behavior.

### Steps

1. Open fixture.
2. Send message.
3. Run Formatting, Parallel tools, Failed tool, Long streaming,
   Agent RPC error, Agent disconnect.
4. Attach file within and over limit.
5. Clear transcript and repeat on mobile.

### Pass criteria

- Fixture labels itself local/deterministic/test bench.
- Each scenario result and transcript state clear.
- Composer remains reachable.

### Fail criteria

- Fixture looks like deployable product.
- Transcript accumulation hides composer/result.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ACP-01: ACP workspace boundary

**User job:** Developer connects editor/app to Harness.

### Steps

1. Run probe outside granted workspace.
2. Run probe inside workspace.
3. Ask question.
4. Deny permission; cancel a turn; try wrong executable.

### Pass criteria

- Outside-workspace error names cwd/grant fix.
- Inside probe/ask streams and completes.
- Permission denial/cancel states explicit.

### Fail criteria

- Error requires source-code knowledge.
- Env/secrets inherited unexpectedly.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-01: Inspectable agent session

**User job:** Run agent and review what happened.

### Steps

1. Configure Harness through Router alias.
2. Run one-shot task.
3. Open chat; use /help, /status, /session, /skill, /exit.
4. List sessions and open human summary.
5. Check goal status for goal and non-goal sessions.

### Pass criteria

- Summary shows agent, model, workspace, tools, status, usage.
- Capabilities has plain-language summary before JSON.
- Human error remains human with --human.

### Fail criteria

- First success is only large JSON.
- TUI/config entry point undiscoverable.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ROUTER-01: Alias capability failure

**User job:** Route Harness through model alias.

### Steps

1. Create text-only alias/route.
2. Send direct chat completion.
3. Run Harness tool-calling request.
4. Read error/log/dashboard.
5. Add tools capability and retry.

### Pass criteria

- Direct request succeeds.
- Tool failure names alias/route and missing tools capability.
- Retry succeeds after capability fix.

### Fail criteria

- Empty/generic provider error.
- Dashboard hides alias capabilities.
- Read-only label contradicts draft/apply behavior.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ROUTER-02: Credential separation

**User job:** Operate Router without exposing inference access.

### Steps

1. Enroll first owner.
2. Save operator key.
3. Try inference key in dashboard.
4. Try dashboard credential for inference.
5. Reload/sign out/mobile.

### Pass criteria

- Credentials rejected in wrong surface with clear copy.
- Recovery/reset path documented in UI.

### Fail criteria

- One credential silently works everywhere.
- Generated key loss has no recovery guidance.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
