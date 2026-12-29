---
type: "Soulsteads Test Case"
title: "PRODUCT-MESSAGING-MSG-01: First agent reply"
description: "Executable Soulsteads test case PRODUCT-MESSAGING-MSG-01."
tags: ["soulsteads", "test-case", "messaging", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MESSAGING-MSG-01"
x-soulsteads-source: "products/messaging.md"
x-soulsteads-phase: "messaging"
x-soulsteads-order: 200
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-products: ["Messaging", "Harness"]
x-soulsteads-role: "Signed-in agent user in a private fixture workspace"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MESSAGING-MSG-01: First agent reply

Source: [products/messaging.md](../products/messaging.md)

**Related journey:** [MSG-01](../tests/MSG-01.md) (same user capability, independently scoped product check).

**User job:** Talk to the team agent.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Signed-in agent user in a private fixture workspace

**Severity:** P0

### Preconditions / fixtures

- Actual Messaging Private Workspace exact published or source/dev build, owner login, capable fixture Harness or supported backend, harmless project README and deterministic reply. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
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
