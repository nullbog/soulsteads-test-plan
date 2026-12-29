---
type: "Soulsteads Test Case"
title: "CHAT-PACKAGE-02: Verify the GitHub SDK release and anonymous registry qualification"
description: "Executable Soulsteads test case CHAT-PACKAGE-02."
tags: ["soulsteads", "test-case", "39-connector-release", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-PACKAGE-02"
x-soulsteads-source: "journeys/39-connector-release.md"
x-soulsteads-phase: "39-connector-release"
x-soulsteads-order: 308
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Chat Connector"]
x-soulsteads-role: "Release operator with read access and an independent artifact reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["reviewed-crate-digest", "native-run-and-attempt", "github-release-record", "qualification-only-run"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["chat-connector", "native-aggregate"]}
x-soulsteads-variants: ["first-release"]
---

# CHAT-PACKAGE-02: Verify the GitHub SDK release and anonymous registry qualification

Source: [journeys/39-connector-release.md](../journeys/39-connector-release.md)

**User job:** Confirm which SDK bytes users can download and whether the same source passed crates.io qualification without an upload.

**Products:** Chat Connector

**Role:** Release operator with read access and an independent artifact reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** first-release

### Preconditions / fixtures

- Obtain the exact release commit, version, tag and independently reviewed source crate digest. Use the release commit’s own `docs/RELEASES.md` and `docs/REGISTRY-PUBLISH.md`.
- Record the official GitHub repository, manual native run ID and attempt, GitHub release ID and qualification-only run ID. Use a local digest tool, the GitHub CLI and the versioned verification scripts. Do not start a workflow or approve a deployment in this test.

### Steps

1. Compare the peeled tag with the reviewed merge, the native run’s head and the main branch recorded at dispatch. Check the ordinary CI results and the event, job conclusions and attempt of the native run.
2. Download that attempt’s verified aggregate ZIP. Compare its length and SHA-256 with GitHub artifact metadata before extraction. Inspect the file list and run `sha256sum --strict -c SHA256SUMS` in its isolated output directory.
3. Compare the source archive with the reviewed package digest and inspect its embedded Git revision. Check platform names, the native smoke results and the installed Debian fixture comparisons.
4. In the matching checkout run `python3 -B scripts/release-manifest.py verify-published TAG REPOSITORY RELEASE_ID COMMIT`. Download all release attachments separately and compare each byte with its aggregate counterpart. Inspect the published-event workflow.
5. Inspect the **First crates.io publication** dispatch, its source version, native run and attempt, upload option, job results and summary. Compare the SHA-256 value shown for the qualified source with the reviewed crate.
6. Run `python3 -B tests/registry_publish_policy.py` on the reviewed source. In a separate local copy change one payload byte, then repeat the checksum check. Compare the original archive with its initial digest.

### Expected results

1. The official manual run on main identifies the exact reviewed commit and version. Ordinary CI, both Linux and both macOS packages and the aggregate job have succeeded on their respective matching runs. No PR artifact or earlier attempt supplies missing files.
2. The ZIP length and digest agree. The only files are the checksum manifest and its seven unique, verified payloads. The manifest covers four native archives, two Debian packages and one source crate.
3. The source digest and revision match the independent local record. Linux x86-64, Linux ARM64, macOS Intel and Apple silicon have separate successful native smoke results. Both Debian installs match the corresponding binaries.
4. The verifier accepts the exact public tag, release and channel. All eight attachments match the aggregate, including the manifest. The publication event verifies existing assets without rebuilding them.
5. The workflow uses the same source, native run and attempt with `publish` false. The `qualify` job verifies the aggregate and name availability, exercises the packaged consumers, passes the Cargo dry run and reports the exact source digest. The `credential_scope`, `publish` and `verify` jobs are skipped.
6. Policy tests pass, including refusal of a mismatched run or digest and checks of the default upload option. The changed copy fails checksum verification and the original remains byte-identical.

### Negative / recovery cases

- Record a queued runner, draft-only release or missing qualification as blocked. If a job fails, retain its observed failure. Inspect an ambiguous upload separately without retrying it or supplying credentials.

### Pass criteria

- Every inspected asset traces to the same reviewed source and native attempt. The independent anonymous qualification succeeds with no publication steps executed.

### Fail criteria

- A wrong commit, mixed attempt, missing or changed public asset, failed check, accepted damaged payload or attempted registry upload occurs in the qualification-only run.

### Blocked criteria

- Required jobs are pending, the aggregate has expired without a verifiable copy, or the exact source, release record or independent digest is unavailable.

### Evidence

- Repository, version, tag, commit, workflow URLs and attempts, release ID, aggregate ZIP digest, source crate digest, per-file verification results and job conclusions. Exclude private URLs and credentials.

### Cleanup

- Remove only disposable downloads and the intentionally changed copy. Preserve the reviewed bytes and the original GitHub and registry state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
