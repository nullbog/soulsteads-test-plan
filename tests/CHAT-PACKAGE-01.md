---
type: "Soulsteads Test Case"
title: "CHAT-PACKAGE-01: Qualify the source crate with the real Messaging consumer"
description: "Executable Soulsteads test case CHAT-PACKAGE-01."
tags: ["soulsteads", "test-case", "36-connector-package-private-model", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-PACKAGE-01"
x-soulsteads-source: "journeys/36-connector-package-private-model.md"
x-soulsteads-phase: "36-connector-package-private-model"
x-soulsteads-order: 289
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Chat Connector", "Agent Messaging"]
x-soulsteads-role: "Isolated build operator and independent artifact reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["locked-connector-source", "reviewed-crate-digest", "committed-messaging-consumer", "synthetic-provider-fixtures"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["chat-connector", "messaging"]}
x-soulsteads-variants: ["local"]
---

# CHAT-PACKAGE-01: Qualify the source crate with the real Messaging consumer

Source: [journeys/36-connector-package-private-model.md](../journeys/36-connector-package-private-model.md)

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
