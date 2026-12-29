---
type: "Soulsteads Test Case"
title: "MSG-PRIVATE-01: Review and activate a keyless private model server"
description: "Executable Soulsteads test case MSG-PRIVATE-01."
tags: ["soulsteads", "test-case", "36-connector-package-private-model", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-PRIVATE-01"
x-soulsteads-source: "journeys/36-connector-package-private-model.md"
x-soulsteads-phase: "36-connector-package-private-model"
x-soulsteads-order: 290
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness"]
x-soulsteads-role: "Enrolled owner, independent network fixture operator and reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["owner-session", "approved-private-model-endpoint", "independent-keyless-peer", "existing-native-conversation"], "required_roles": ["owner", "operator", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime"]}
x-soulsteads-variants: ["rfc1918", "cgnat", "ula"]
---

# MSG-PRIVATE-01: Review and activate a keyless private model server

Source: [journeys/36-connector-package-private-model.md](../journeys/36-connector-package-private-model.md)

**User job:** Connect a host-approved private model endpoint without sending an API key or rebinding an existing chat.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner, independent network fixture operator and reviewer.

**Human gate:** true (approve the exact isolated host and private network endpoint before any connection).

**Automation class:** browser

**Severity:** P0

**Variants:** rfc1918, cgnat, ula

### Preconditions / fixtures

- Select one variant: a canonical literal IPv4 RFC1918 address, a canonical 100.64.0.0/10 address or a bracketed IPv6 ULA. Set only the exact host-approved `HARNESS_BASE_URL` in the disposable service environment. Prepare a separate isolated synthetic Chat Completions peer with request and authorization-header counters; obtain explicit approval for the exact private route. Never probe an unapproved network address.
- Use a fresh owner Workspace and trusted Harness launcher, plus an existing generated profile and conversation for replacement. Prepare independently identifiable old and new model profiles and a second stale browser. A fixture that only renders the page without contacting the private endpoint establishes UI and refusal behavior, not successful activation.

### Steps

1. Run `node tests/fixtures/browser-harness-web-provider.mjs MESSAGING_BINARY HARNESS_BINARY` with the documented Playwright module and browser, including its private-address negative controls. Record its viewport and whether it contacted a model server.
2. On the explicitly approved isolated endpoint, select Soulsteads during owner setup and inspect the read-only destination, HTTP notice, protocol and authentication options. Review and save a keyless Chat Completions profile.
3. Restart and start a new chat. Send one synthetic turn and independently inspect the peer's method, target, authorization header, request count and completed reply.
4. Open the existing chat and stage a replacement with another approved model while retaining the exact host-approved endpoint. Cancel one pending replacement, then save another, restart and start a new chat.
5. Attempt host or supplied credentials and the Responses protocol on private HTTP; separately test public HTTP, private DNS names, link-local and out-of-range addresses, URL userinfo, query, fragment, ambiguous numeric address and stale or withdrawn host approval.
6. Inspect the original and replacement sessions and saved private state after restart. Verify pending and stale controls, failed saves, no-key profile binding and the response of the correctly configured new chat.

### Expected results

1. Offline fixture evidence shows the warning, disabled credential and Responses choices and refusals without contacting the private address; it is labeled simulated rather than an activation result.
2. Only the owner can select the exact host-approved literal destination. Private HTTP offers Chat Completions without a key, does not expose a host key and does not contact the peer during review or save.
3. One ordinary request reaches only the approved fixture peer without an authorization credential, and a completed reply belongs to the new session. Merely saving or restarting cannot claim a successful reply.
4. Cancel restores the exact old profile before activation. A pending saved replacement blocks new sends; after restart the new chat uses the replacement while the old conversation and native state remain available as read-only history without silent rebinding.
5. Every disallowed protocol, credential, address and stale approval is rejected without a provider request, credential disclosure or saved mutation. Restore the approved fixture and verify a valid choice remains usable.
6. Each profile remains bound to its reviewed endpoint and model. The observed new reply is attributed to the activated profile; original history remains intact and an old session is not sent through the replacement.

### Negative / recovery cases

- Test independent private address boundaries, a noncanonical numeric IPv4 spelling and a malformed or missing approved URL without connecting to those addresses. Retain the stricter HTTPS-or-loopback policy for existing credential-bearing host-managed presets.
- If a provider response or restart outcome is uncertain, inspect session and peer counters before any fresh authorized request; never assume an unconfirmed turn failed.

### Pass criteria

- The selected address family passes offline rejection, owner review, keyless peer observation and replacement isolation with independently recorded counters.

### Fail criteria

- A credential reaches private HTTP, an unsupported protocol or address is accepted, setup probes a peer, a stale approval changes state or the existing chat silently changes its binding.

### Blocked criteria

- Host/network authorization, the selected literal-address fixture, launcher, owner session or independently observable peer is unavailable. Offline-only checks remain partial evidence.

### Evidence

- Builds, selected address class, approval reference, masked UI and response codes, profile and session digests, request/header counts, replacement and restart outcomes. Exclude endpoints, credentials and prompt bodies from shared records.

### Cleanup

- Stop only the approved fixture and disposable service; remove their private profiles, test state and browser contexts after preserving sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## Pass criteria

- Each selected case and variant has independently observed provenance, fixture and outcome evidence.

## Fail criteria

- An unrun artifact, simulation or unauthorized network is reported as a qualified release or real connection.
