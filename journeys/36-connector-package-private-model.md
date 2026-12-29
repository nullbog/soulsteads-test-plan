---
type: "Test Journey"
title: "Connector package and reviewed private model setup"
description: "Qualify the published-source crate against a real Messaging consumer and exercise reviewed keyless private model setup."
tags: ["soulsteads", "test-plan", "journeys", "connector-package-private-model"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-path: "journeys/36-connector-package-private-model.md"
---

# Connector package and reviewed private model setup

Use disposable local fixtures and record the exact source revisions. Never publish a crate or expose credentials as part of this journey. A simulated provider, a package build, and a real model reply are separate observations; none alone proves the others.

## CHAT-PACKAGE-01: Qualify the source crate with the real Messaging consumer

**User job:** Verify a distributable Connector crate and its real downstream Messaging integration before a release decision.

**Products:** Chat Connector, Agent Messaging

**Role:** Isolated build operator and independent artifact reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** local

### Preconditions / fixtures

- Check out clean, exact candidate Connector and Messaging commits. The Messaging manifest and lock must pin the same 40-character Connector Git revision and exact version; use a reviewed toolchain, pre-fetched locked dependencies and synthetic provider fixtures. Record both commits, target, toolchain and feature selection.
- Use a disposable build target, a digest tool and sufficient space for a source crate and the separate Messaging snapshot. No registry token, provider account or actual publication is needed. Use the applicable CI workflow as evidence of its observed run, never merely its configuration.

### Steps

1. Inspect the candidate package metadata and locked source, packaged-file list, generated platform components and license notices. Run the Connector CI policy and feature checks applicable to the reviewed build.
2. Build the reviewed archive with `cargo package --locked --all-features` and run `python3 -B scripts/registry-publish-policy.py check-package ARCHIVE`. Record the archive SHA-256 and embedded source revision.
3. Without registry credentials, run `cargo publish --dry-run --locked --all-features --registry crates-io` and confirm it is only a dry run. Recheck the produced archive and its digest.
4. In the Messaging checkout run `python3 -B scripts/check-connector-package.py ARCHIVE --sha256 DIGEST` against that exact reviewed file. Capture the offline locked consumer check and each named provider integration suite.
5. Repeat the consumer check independently with an incorrect digest and a mismatched source revision or version in a disposable copy. Observe process exits, test execution and any persistent changes.
6. Inspect the Connector CI result for the same candidate, including feature-isolated, consumer and package jobs, and compare its revision and artifact identity with the local record.

### Expected results

1. Metadata, generated source, notices, declared features and the intended locked revision agree; the selected checks pass or their missing CI evidence is recorded.
2. The archive is a source package of the expected name and version, with the exact candidate revision and a recorded digest. Package policy accepts its contents.
3. The dry run exits successfully with no upload or registry credential. Reinspection yields the reviewed package identity and recorded digest.
4. The committed Messaging snapshot uses this exact archive. Its offline locked no-default-features binary check and the named dependency-boundary, Telegram, Discord, Slack, Mattermost and native SDK tests pass; failures identify the specific command.
5. Each mismatch is refused before any consumer compilation or provider request and cannot change the real checkout, package or registry. A corrected artifact still passes a fresh check.
6. Passing CI is attributed only to the exact observed revision and jobs; an unrun or different CI job is not represented as passed.

### Negative / recovery cases

- Missing offline dependencies, toolchain, package or CI result block the affected observation; record the failed command rather than falling back to unlocked dependencies or a local source override.
- An actual registry upload is outside this case. Treat an uncertain attempted upload as unresolved and inspect the registry independently rather than retrying it.

### Pass criteria

- The exact package, locked independent consumers, real Messaging snapshot, dry run and matching CI evidence all pass with zero uploads.

### Fail criteria

- A mismatched archive is accepted, a lock changes unexpectedly, a consumer uses an unreviewed source, required tests fail or a dry run performs a publication.

### Blocked criteria

- Required locked dependencies, toolchain, exact commits, archive, local build capacity or matching CI results are unavailable.

### Evidence

- Connector and Messaging commits, archive version and digest, package policy and command exit logs, named fixture suite results, CI run URL and job identities; no credentials or message content.

### Cleanup

- Remove only the disposable target, extracted archive and fixture state after preserving sanitized evidence.

### Result


- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-PRIVATE-01: Review and activate a keyless private model server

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
