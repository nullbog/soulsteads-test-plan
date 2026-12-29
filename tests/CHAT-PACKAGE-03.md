---
type: "Soulsteads Test Case"
title: "CHAT-PACKAGE-03: Verify the compact registry SDK and a locked Messaging consumer"
description: "Executable Soulsteads test case CHAT-PACKAGE-03."
tags: ["soulsteads", "test-case", "39-connector-release", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-PACKAGE-03"
x-soulsteads-source: "journeys/39-connector-release.md"
x-soulsteads-phase: "39-connector-release"
x-soulsteads-order: 310
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Chat Connector", "Agent Messaging"]
x-soulsteads-role: "Release operator and independent artifact reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["reviewed-github-and-registry-archives", "public-registry-index-and-docs", "committed-messaging-registry-lock", "isolated-cargo-cache", "mocked-publication-controls"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["chat-connector", "messaging"]}
x-soulsteads-variants: ["local"]
---

# CHAT-PACKAGE-03: Verify the compact registry SDK and a locked Messaging consumer

Source: [journeys/39-connector-release.md](../journeys/39-connector-release.md)

**User job:** Check what crates.io actually serves, how it relates to the GitHub release, and whether Messaging consumes the exact reviewed crate; rehearse future publication safeguards without a token or upload.

**Products:** Chat Connector, Agent Messaging

**Role:** Release operator and independent artifact reviewer.

**Human gate:** false (this case never authorizes or performs publication).

**Automation class:** cli

**Severity:** P0

**Variants:** local

### Preconditions / fixtures

- Retain the original v0.3.0 GitHub release aggregate and qualification evidence separately from the public crates.io v0.3.0 index, API metadata and archive. Record each source revision, archive digest, file count and publication time. The original GitHub crate is 235 files at `c2e849d`; the compact registry crate is 152 files at `84d59fc`. These are distinct bytes, not interchangeable checksums.
- Use a clean, committed Messaging snapshot with the exact registry dependency, its lockfile and pre-fetched dependencies, plus isolated build/cache directories, a disposable synthetic publication-script test fixture, a browser for public documentation, and independent request/effect counters. No provider account, registry credential, upload or GitHub write is needed. Network reads for public metadata, packages and documentation are separate from offline simulated-failure tests.

### Steps

1. Verify the reviewed GitHub and registry archives independently, including SHA-256, embedded Git revision, Cargo metadata, locked dependency graph, licenses and regular-file inventories. Compare the common Rust sources, examples and tests, recording any intended crate-documentation and packaging differences.
2. Read the public crates.io version record and sparse index, download the exact 0.3.0 crate without credentials, and compare version, non-yanked state, checksum, size and archive provenance with the compact reviewed copy.
3. Inspect the installed crate README and public crates.io page at desktop and narrow widths; follow its versioned guide links and inspect the corresponding docs.rs version and build status. Check the first offline example against the archive.
4. In a fresh isolated Cargo home run the documented read-only `scripts/publish-crate.py --verify 0.3.0` against the public release. Inspect the fresh consumer manifest and lock and the output of the README example.
5. Inspect the committed Messaging `Cargo.toml` and `Cargo.lock`, then generate `cargo metadata --locked --offline --format-version 1` and verify the metadata and extracted registry cache with `scripts/check-connector-package.py --registry-metadata`. Run its offline locked package/consumer and named provider fixture checks against the exact reviewed registry archive, recording the tested Messaging commit and selected features.
6. Run `python3 -B tests/publish_crate.py` with synthetic fixtures only. Inspect the archive allowlist, first-release revision/digest guard, unavailable/denied/already-published registry responses, wrong or changed digest, yanked/duplicate index entries, and missing version, checksum or terminal controls.
7. In mocked future-version tests, inspect the default qualification path and a failing simulated upload. Record token prompts, subprocess arguments, output redaction and invocation counts; separately inspect the documented explicit upload and verification commands without running an actual upload.
8. Recheck the public release metadata and archive digests after the read-only checks. Reconcile the historical failed anonymous qualification and its successful retest separately from the later authorized publication and from any current Messaging test results.

### Expected results

1. The GitHub archive remains `d390704115a086631bb6633fea6563fdd6f13c6eda09fc45adf8f0ca5513fd84` at `c2e849d48042e76bca682f05923e3995002ee60e`; the registry archive is `ed80a308cec66c42b4af82fd7f8c5d9e9b4515771bde5577b4eaf147b1fe70e0` at `84d59fc1229aa31fcc116367164013c77d38f496`. The recorded source, features, dependency and notice comparison explains the smaller file set and crate-level documentation changes.
2. Public API and sparse index identify the same non-yanked 0.3.0 archive, 502298 bytes and the reviewed registry checksum. The downloaded archive identifies the registry source revision and has not replaced the GitHub asset.
3. The crate guide renders legibly with working absolute links, names the exact provider features and limitations, and its first example is self-contained and makes no provider request. The docs.rs result is recorded independently; a pending or failed public build is not represented by a local rustdoc pass.
4. Verification succeeds without a token or upload. The new lock names the exact registry source, version and checksum, and the README example prints its documented result without contacting a provider.
5. The committed manifest pins `=0.3.0`; exactly one lock entry uses the crates.io registry source and reviewed compact checksum, with no Git or path override. The cache archive and extracted files match, and the named offline Messaging checks pass or identify the exact unavailable/failing check. The isolated GitHub compatibility patch in CHAT-PACKAGE-01 is not mistaken for the installed registry dependency.
6. Offline synthetic policy tests pass. Invalid archive members, wrong first-release identity, denied or ambiguous registry responses, already-published versions, changed digests, invalid index entries and missing explicit upload prerequisites are refused before a real token prompt or upload.
7. Default qualification never prompts for a token or performs a real upload. A mocked failed upload is attempted once, its synthetic token is redacted, and it is not retried. Actual publication remains outside this case and requires separate authorization; after an uncertain real attempt, inspect the registry before any further action.
8. The public record and both original artifacts remain unchanged. A failed historical qualification, its successful anonymous retest, the later registry publication, and the tested Messaging revision are distinct observations; configuration or fetch alone is not a passing consumer test.

### Negative / recovery cases

- Use only disposable archive copies and mocked registry/token responses for failure injection. Treat a digest, source, cache or documentation mismatch as a failure; treat a genuinely unavailable public page, toolchain or locked dependency as blocked, with the exact observation retained. Never retry an uncertain real upload in this case.

### Pass criteria

- Both distributions have independently verified provenance; public metadata, readable documentation, fresh registry consumer and the committed Messaging lock and tests all agree. Synthetic release controls refuse unsafe cases without real publication.

### Fail criteria

- Distinct release bytes are conflated, an unsafe package is accepted, a token or actual upload is used during this test, public or locked checksums disagree, or an untested Messaging change is presented as passing.

### Blocked criteria

- Either reviewed archive, public metadata or documentation, exact committed Messaging snapshot, independent reviewer, toolchain or required isolated fixtures are unavailable.

### Evidence

- Record both revisions and full archive digests, registry version record and non-yanked state, Cargo source/checksum and Messaging commit, public documentation observations, named check results and simulated refusal counts. Keep credentials, private paths and raw provider content out of shared evidence.

### Cleanup

- Remove only the isolated Cargo homes, extracted fixtures, disposable corrupted copies and browser state after preserving sanitized evidence. Leave published packages, GitHub releases and registry ownership unchanged.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
