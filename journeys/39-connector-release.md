---
type: "Test Journey"
title: "Chat Connector release and crates.io qualification"
description: "Compare the four-platform aggregate with the tagged source, published GitHub assets and qualification-only run."
tags: ["soulsteads", "test-plan", "journeys", "connector-release"]
timestamp: "2026-12-29T09:54:00Z"
x-soulsteads-path: "journeys/39-connector-release.md"
---

# Chat Connector release and crates.io qualification

Inspect existing release evidence in a disposable local directory. These cases perform no GitHub writes or registry uploads and require no registry credentials. The historical GitHub v0.3.0 release and anonymous qualification remain unchanged; the later compact crates.io v0.3.0 archive is a distinct distribution with its own revision and digest. Record [GitHub package and consumer checks](../tests/CHAT-PACKAGE-01.md) separately.

### Retained observations

The 2026-12-29 registry record lists the compact 0.3.0 archive as non-yanked. `registry-file-comparison.log` records the separate GitHub and registry revisions, digests and file inventories; `registry-verify-public.log` records an independent public archive, index and README-example check. `registry-guide-browser.log` records the public crate guide at 1280 and 390 pixels. `registry-script-offline.log` records eight synthetic publication-control tests. These are scoped observations, not proof of an untested Messaging commit or a future upload. The historical GitHub release, its assets and its original qualification remain unchanged.

## CHAT-PACKAGE-02: Verify the GitHub SDK release and anonymous registry qualification

**User job:** Verify the original GitHub SDK release and its historical anonymous registry qualification, without mistaking that earlier run for the later compact registry publication.

**Products:** Chat Connector

**Role:** Release operator with read access and an independent artifact reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** first-release

### Preconditions / fixtures

- Treat this as a historical qualification-only record; the later published compact crate has a different source revision and digest and is checked by [CHAT-PACKAGE-03](../tests/CHAT-PACKAGE-03.md). Obtain the exact release commit, version, tag and independently reviewed source crate digest. Read `docs/RELEASES.md` at the tagged SDK commit and the original `docs/REGISTRY-PUBLISH.md`, `scripts/registry-publish-policy.py`, and `tests/registry_publish_policy.py` at qualification workflow commit `666928dc4b4d04974b14d6bfce93ae20f82056a6`. Record both revisions even when they match.
- Record the official GitHub repository, manual native run ID and attempt, GitHub release ID and qualification-only run ID. Use a local digest tool, the GitHub CLI and the versioned verification scripts. Do not start a workflow or approve a deployment in this test.

### Steps

1. Compare the peeled tag with the reviewed merge, the native run’s head and the main branch recorded at dispatch. Check the ordinary CI results and the event, job conclusions and attempt of the native run.
2. Download that attempt’s verified aggregate ZIP. Compare its length and SHA-256 with GitHub artifact metadata before extraction. Inspect the file list and run `sha256sum --strict -c SHA256SUMS` in its isolated output directory.
3. Compare the source archive with the reviewed package digest and inspect its embedded Git revision. Check platform names, the native smoke results and the installed Debian fixture comparisons.
4. In the matching checkout run `python3 -B scripts/release-manifest.py verify-published TAG REPOSITORY RELEASE_ID COMMIT`. Download all release attachments separately and compare each byte with its aggregate counterpart. Inspect the published-event workflow.
5. Inspect the **First crates.io publication** dispatch. Compare its workflow revision with upstream main at dispatch. Independently match the SDK revision, version, native run and attempt to the public release. Check the upload option and job results.
6. Check the qualification log for a fresh Cargo home, a full locked fetch, offline consumer results and the Cargo dry run. Compare the source checksum before and after the dry run with the published crate. Check the workflow summary.
7. Run `python3 -B tests/registry_publish_policy.py` at the original `666928dc4b4d04974b14d6bfce93ae20f82056a6` workflow commit. In a separate local copy change one payload byte, then repeat the checksum check. Compare the original archive with its initial digest.

### Expected results

1. The official manual run on main identifies the exact reviewed commit and version. Ordinary CI, both Linux and both macOS packages and the aggregate job have succeeded on their respective matching runs. No PR artifact or earlier attempt supplies missing files.
2. The ZIP length and digest agree. The only files are the checksum manifest and its seven unique, verified payloads. The manifest covers four native archives, two Debian packages and one source crate.
3. The source digest and revision match the independent local record. Linux x86-64, Linux ARM64, macOS Intel and Apple silicon have separate successful native smoke results. Both Debian installs match the corresponding binaries.
4. The verifier accepts the exact public tag, release and channel. All eight attachments match the aggregate, including the manifest. The publication event verifies existing assets without rebuilding them.
5. A fresh manual dispatch uses the reviewed main workflow and `publish` false. The SDK retains its tagged source revision even if the workflow has changed. The `qualify` job verifies the native aggregate and name availability as observed before the later publication. The `credential_scope`, `publish` and `verify` jobs are skipped.
6. The fetch includes locked test dependencies such as `axum`. The default SDK, both Matrix modes and the multi-provider examples and tests work offline. Cargo stops at the dry run. Both checksum checks and the summary identify the exact released crate.
7. Policy tests pass, including refusal of a moved tag, stale workflow, mismatched run or digest and checks of the default upload option. The changed copy fails checksum verification and the original remains byte-identical.

### Negative / recovery cases

- Record a queued runner, draft-only release or missing qualification as blocked. If a job fails, retain its observed failure. Inspect an ambiguous upload separately without retrying it or supplying credentials.
- A missing offline dependency is a failed qualification even when the provider libraries compiled. Keep the failed run and the successful retest separate. A local run or PR rehearsal cannot establish a successful main dispatch.

### Pass criteria

- Every inspected asset traces to the same reviewed source and native attempt. The independent anonymous qualification succeeds with no publication steps executed.

### Fail criteria

- A wrong commit, mixed attempt, missing or changed public asset, failed check, accepted damaged payload or attempted registry upload occurs in the qualification-only run.

### Blocked criteria

- Required jobs are pending, the aggregate has expired without a verifiable copy, or the exact source, release record or independent digest is unavailable.

### Evidence

- Repository, version, tag, SDK commit, qualification workflow commit, workflow URLs and attempts, release ID, aggregate ZIP digest, source crate digest, cold-cache results, per-file verification results and job conclusions. Exclude private URLs and credentials.

### Cleanup

- Remove only disposable downloads and the intentionally changed copy. Preserve the reviewed bytes and the original GitHub and registry state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-PACKAGE-03: Verify the compact registry SDK and a locked Messaging consumer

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
