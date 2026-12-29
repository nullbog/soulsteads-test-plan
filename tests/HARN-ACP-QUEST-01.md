---
type: "Soulsteads Test Case"
title: "HARN-ACP-QUEST-01: Negotiate a numbered ACP question without granting file permission"
description: "Executable Soulsteads test case HARN-ACP-QUEST-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-ACP-QUEST-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 298
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness", "ACP"]
x-soulsteads-role: "Local ACP client operator and independent turn reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model-route", "form-and-legacy-acp-clients", "protected-profile-and-workspace", "held-cancellation-and-independent-approval"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "acp-client", "model-runtime"], "variant_model": {"qwen38": "qwen38"}}
x-soulsteads-variants: ["qwen38"]
---

# HARN-ACP-QUEST-01: Negotiate a numbered ACP question without granting file permission

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Answer or dismiss one active question in a capable editor while retaining separate tool approvals.

**Products:** Harness, ACP

**Role:** Local ACP client operator and independent turn reviewer.

**Human gate:** true (approve the exact local model route and decide each separate tool permission).

**Automation class:** cli

**Severity:** P0

**Variants:** qwen38

### Preconditions / fixtures

- Use a trusted local stdio client that implements ACP v1 forms, a second non-supporting client, and an isolated profile with explicit `ask_operator`, `[acp] operator_questions = true`, protected private home and a separate write permission. Prepare a held-response fixture and an authorized qwen38 local model.
- Use independent one-field numbered response and approval observers. Seed two session scopes and enough model/tool budget to test the four-question bound. Keep a copy with operator opt-in disabled.

### Steps

1. Initialize with `clientCapabilities.elicitation.form = {}` and also with clients that omit forms or only advertise URL elicitation. Compare the negotiated Harness capability, offered model tool set and exact ordinary-session grants.
2. On Plan and after resume in Build, request a valid question. Inspect the standard `elicitation/create` frame, match its session and tool-call IDs to the active attempt, and select choice 2 using the same JSON-RPC request.
3. Have the real approved local model propose a file write based on the selected number. Confirm the content uses the selected label, then deny the separate `session/request_permission`. Compare file bytes, model requests and the journal outcome.
4. Decline a different question. Test extra fields, wrong types, noncanonical numbers, out-of-range choices, oversized labels, and more than four questions in one turn. Observe the provider-visible result and private counters.
5. Hold a form and cancel the session, then respond to the old request after starting a fresh turn or connect again without support. Independently use the form’s `cancel` action and inspect cancellation and subsequent requests.

### Expected results

1. Only the client negotiating forms with an enabled, explicitly granted eligible profile sees the capability and tool. Unsupported or opted-out clients can still attach with the same durable grants and receive no forms.
2. The standard form matches the active session/attempt and requires exactly one string `choice` in the offered numbered options. The answer delivered to the model contains the chosen number. Plan retains its write restrictions and Build retains the profile’s approval rules.
3. The model can use the choice in its next proposal, but the independent permission must decide the write. Denying it leaves the file unchanged and the question result is distinguishable from the tool approval.
4. Declining supplies no choice. Malformed inputs and over-budget questions deliver no answer or uncontrolled text. Up to four valid questions use the turn’s normal budget.
5. Cancellation retires the exact outbound request and stops the turn. Late answers do not reach a new turn or an unsupported session, and resumption does not change the recorded grants.

### Negative / recovery cases

- Test unsolicited responses, wrong JSON-RPC IDs, an unnegotiated or non-stdio transport, and an existing goal profile. When a form disconnects, verify no response or worker restart is fabricated.

### Pass criteria

- Numbered questions work on the intended local ACP connection, stale and malformed responses are rejected, mode/resume grants remain correct, and no answer authorizes a write.

### Fail criteria

- Questions leak to unsupported clients, answers cross turn scope, cancel permits later tool work, or a choice bypasses `session/request_permission`.

### Blocked criteria

- The exact Harness build, form-capable client, local model approval or held/deadline control is unavailable.

### Evidence

- Harness and local model identity, selected profile and scope digests, request kinds and attempt IDs, numbered choice and independent approval outcome, cancellation frames, provider counts and byte digests.

### Cleanup

- Close only the isolated ACP connections and release held fixture work before removing their private profiles and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
