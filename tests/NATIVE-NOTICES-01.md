---
type: "Soulsteads Test Case"
title: "NATIVE-NOTICES-01: Confirm the right license text reaches each native package"
description: "Executable Soulsteads test case NATIVE-NOTICES-01."
tags: ["soulsteads", "test-case", "40-native-notices", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "NATIVE-NOTICES-01"
x-soulsteads-source: "journeys/40-native-notices.md"
x-soulsteads-phase: "40-native-notices"
x-soulsteads-order: 311
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Forge", "Gateway", "Manager", "Agent Messaging", "Model Router", "Workboard"]
x-soulsteads-role: "Local packaging operator and independent artifact reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "variant_build": true, "required_receipts": ["locked-target-graphs", "registry-archives-and-license", "linux-notice-baselines", "native-mac-artifacts"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["toolchain"]}
x-soulsteads-variants: ["forge", "gateway", "manager", "messaging", "router", "workboard"]
---

# NATIVE-NOTICES-01: Confirm the right license text reaches each native package

Source: [journeys/40-native-notices.md](../journeys/40-native-notices.md)

**User job:** Distribute a working package with verifiable dependency notices even when a registry archive omits the upstream license file.

**Products:** Forge, Gateway, Manager, Agent Messaging, Model Router, Workboard

**Role:** Local packaging operator and independent artifact reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** forge, gateway, manager, messaging, router, workboard

### Preconditions / fixtures

- Obtain the candidate and its pre-fix baseline with identical Cargo inputs for the selected product. Preserve their commits, toolchain, feature flags and lock digests. Use disposable output directories and a copy of the verified upstream source notice.
- Prepare the official registry archives of `objc2-core-foundation` and `objc2-system-configuration` at 0.3.2. Record the exact upstream revision and repository paths from their published Cargo metadata. Use read-only access to the relevant hosted jobs or controlled native hosts. Never modify a shared registry cache.

### Steps

1. Run the selected product’s focused packaging tests with `python3 -B -m unittest discover -s tests -p FILE`. For Workboard also run `python3 -B scripts/test_native_bundle.py`. Generate locked target metadata and any required normal and build dependency trees using its production release recipe.
2. Compare the two registry archives with Cargo.lock and their embedded source records. Run the original and updated notice collectors on the same graphs for `x86_64-apple-darwin` and `aarch64-apple-darwin`. Inspect each output index, original notice bytes and provenance.
3. In separate disposable fixtures alter one archive checksum, the VCS path, and one byte of the supplemental license in turn. Omit the license while retaining its origin record. Try an unrecognized dependency with no notice and then restore the intact inputs.
4. Run both collectors for `x86_64-unknown-linux-gnu` and `aarch64-unknown-linux-gnu`. Compare sorted relative paths and file digests against the baseline for each target. For Messaging include `CONNECTOR-SOURCE.json` in the comparison.
5. Inspect both native macOS build results at the candidate commit or an independently verified identical tree. Extract each archive separately, check its architecture, run its documented native smoke command and compare the bundled notices with the reviewed bytes.

### Expected results

1. The tests pass. Each graph matches the intended product, release features and architecture. All dependency versions remain locked. No test-only package or dependency from another target is silently added.
2. Both old Apple collectors reproduce the missing notice. The new bundles carry the two complete upstream license texts, including the Apple SDK caveat. Origin records identify the correct archives, checksums, upstream revision and framework paths. Each index accurately describes its packaged files.
3. Each inconsistent or missing input blocks qualification. A declaration or origin alone cannot replace the license. The clean inputs succeed after restoration, and shared cache contents remain unchanged.
4. Each Linux notice tree and index matches its own baseline byte for byte. Messaging retains its exact reviewed Connector revision, source tree and notice checksums.
5. Both native jobs succeed. Each executable matches the selected CPU and passes its native smoke check. The extracted license and origin files agree with the verified target-specific records.

### Negative / recovery cases

- Compare an archive from another run or revision. Reject an unrelated artifact even if its filename matches. If a supplemental notice changes, review the exact upstream version before recomputing any expected digest.

### Pass criteria

- Both native Apple packages and both Linux notice comparisons pass, each negative control is rejected and the reviewed source is unchanged.

### Fail criteria

- An archive is missing a required notice, its origin is inaccurate, changed material is accepted, a target unexpectedly changes another target’s output, or a native build or smoke check fails.

### Blocked criteria

- Record pending runners, absent matching artifacts, missing locked inputs or an unavailable target as blocked. Keep successful local comparisons as partial evidence.

### Evidence

- Product and source identities, toolchain, target-specific dependency counts, digest comparisons, negative control outcomes, native workflow URLs, attempts and binary checks. Notice provenance establishes which text was included. Record any separate legal review independently.

### Cleanup

- Remove only disposable source copies, extracted packages and test outputs. Leave the registry, release assets, original archives and shared caches untouched.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
