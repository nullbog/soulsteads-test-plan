---
type: "Soulsteads Test Case"
title: "MSG-QUEST-01: Answer or decline a Workspace question independently of file review"
description: "Executable Soulsteads test case MSG-QUEST-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-QUEST-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 299
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness", "ACP"]
x-soulsteads-role: "Enrolled Workspace owner and independent browser and journal reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["enrolled-owner-browser", "approved-local-model-route", "generated-question-and-fallback-profiles", "independent-question-and-file-approval", "stale-and-unauthorized-browser"], "required_roles": ["owner", "operator", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime", "browser"], "variant_model": {"qwen38": "qwen38"}}
x-soulsteads-variants: ["qwen38"]
---

# MSG-QUEST-01: Answer or decline a Workspace question independently of file review

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Use a real owner browser to answer a clarification or decline one while retaining control of each file operation.

**Products:** Agent Messaging, Harness, ACP

**Role:** Enrolled Workspace owner and independent browser and journal reviewer.

**Human gate:** true (review the native profile, exact local route and separate file decisions).

**Automation class:** browser

**Severity:** P0

**Variants:** qwen38

### Preconditions / fixtures

- Use exact native Messaging and Harness builds, an authorized local model route and isolated Workspace with an enrolled owner. Prepare generated **File review and follow-up questions**, default/read-only, and reviewed-without-questions profiles with dedicated conversations and a second stale or unauthorized browser context.
- Use independent request, question and approval counters, a held form and browser reload. Keep unrelated conversation and file fixtures for replay and isolation checks. Separate the deterministic browser/CAP fixtures from actual local model inference.

### Steps

1. Select **File review and follow-up questions** in normal native Harness setup, review/save it and start the intended new conversation. Compare the generated profile and retained earlier profile. In the Messaging checkout run `node tests/fixtures/browser-native-harness-approvals.mjs --live MESSAGING_BINARY HARNESS_BINARY APPROVED_BASE_URL qwen38 --generated --questions`.
2. Send a bounded fixture prompt that requests a numbered question. Before selecting, reload the owner browser and inspect the question panel. Attempt access from an unauthorized context and send an invalid decision to the question route.
3. Choose the second option and verify the owner result and backend response. Replay or cross-target the same choice against a different turn or conversation and check the independent counters.
4. Start a separate turn with a different question and choose **Decline to answer**. Verify the form clears and the model receives no selection. Exercise Stop or a retired form with a second context.
5. Ask for a separate exact file operation and verify the file review panel appears independently. Deny it and compare bytes. On a fresh action review and allow one harmless fixture change and independently check exact bytes.
6. Repeat under the two profiles that do not opt into questions and inspect a past conversation’s transcript after reconnect or restart.

### Expected results

1. Only the reviewed question-enabled profile adds `ask_operator` and ACP opt-in. Existing native sessions keep their original profile and the file tool approval policy is unchanged. Browser settings alone establish no model behavior.
2. The authenticated owner sees a bounded, numbered question in the question panel. Reload preserves the exact live prompt. Unauthenticated or malformed submissions do not consume it, expose it to another session or render a file permission action.
3. The exact active question accepts one choice. The next model request receives the numbered result and the resulting reply matches it. Replay and cross-scope submissions cause no additional backend answer.
4. Declining resolves only the question with no chosen value. Retirement or Stop removes the choice from the active surface and a stale client cannot revive it. No file decision is made by the decline.
5. The file approval is an independent confirmable operation with a distinct attempt and review. Denial leaves the file absent or unchanged. A fresh allowed operation changes only its reviewed fixture path.
6. Unsupported profiles do not negotiate or display questions. Old browser history remains available under the original session, while old question controls are inactive.

### Negative / recovery cases

- Use keyboard navigation or a short mobile viewport for the question panel and check focus while a separate approval is visible. Record disconnect, unconfirmed host state and displayed assistant output independently.

### Pass criteria

- A real owner browser and authorized local model complete select and decline, with independent file approval and refusal of stale or unauthorized actions.

### Fail criteria

- The question discloses another session’s content, a replay reaches the model, a selected or declined answer decides a file approval, or the UI claims an unobserved model outcome.

### Blocked criteria

- No exact question-capable Messaging/Harness pair, authorized local model, owner browser, generated profile or independent approval fixture is available. Rendering or protocol mocks alone leave the live case incomplete.

### Evidence

- Browser and builds, sanitized native mode and session digests, question and approval IDs and action types, HTTP/ACP outcomes, input/replay counts, actual model reply and exact file digests. Keep question wording and choices out of shared logs.

### Cleanup

- Retire fixture turns, close owner and stale contexts and remove disposable profiles, journals and fixture files after preserving sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
