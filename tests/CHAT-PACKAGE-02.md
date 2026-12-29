---
type: "Soulsteads Test Case"
title: "CHAT-PACKAGE-02: Verify the GitHub SDK release and anonymous registry qualification"
description: "Executable Soulsteads test case CHAT-PACKAGE-02."
tags: ["soulsteads", "test-case", "39-connector-release", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-PACKAGE-02"
x-soulsteads-source: "journeys/39-connector-release.md"
x-soulsteads-phase: "39-connector-release"
x-soulsteads-order: 309
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Chat Connector"]
x-soulsteads-role: "Release operator with read access and an independent artifact reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["reviewed-crate-digest", "native-run-and-attempt", "github-release-record", "qualification-only-run"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["chat-connector", "native-aggregate", "qualification-workflow"]}
x-soulsteads-variants: ["first-release"]
---

# CHAT-PACKAGE-02: Verify the GitHub SDK release and anonymous registry qualification

Source: [journeys/39-connector-release.md](../journeys/39-connector-release.md)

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
