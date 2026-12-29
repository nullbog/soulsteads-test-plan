---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-07: Release artifact integrity"
description: "Executable Soulsteads test case OPS-DETAIL-07."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-07"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 170
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["OPS-DETAIL-06"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Messaging", "Forge", "Gateway", "Skillstore", "Agent Home", "Agent Computer", "Harness", "Model Router"]
x-soulsteads-role: "Release verifier installing an official artifact in a clean disposable account"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-07: Release artifact integrity

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-06](OPS-DETAIL-06.md)

**User job:** Trust installs

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Agent Home, Agent Computer, Harness, Model Router

**Role:** Release verifier installing an official artifact in a clean disposable account

**Severity:** P0

### Preconditions / fixtures

- Public release asset and official installer path by actual supported product/platform; clean isolated install fixture; published checksum/manifest and notices where offered.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record exact product version, tag/commit, release URL, advertised asset/platform and official installer source before download.
2. Retrieve official published artifact and compare real digest against published checksum/manifest, noting signature/SBOM only when explicitly provided.
3. Compare release asset name/version and documented install route with website/catalog, distinguishing source-only previews.
4. Run approved supported clean-install path on disposable user, verify exact actual binary path/digest and reported app version; confirm printed success receipt not just pipeline exit.
5. Complete harmless first operation and record any existing artifact/refusal, missing platform or provenance gap; do not qualify absent artifacts.

### Expected results

1. The release record identifies one exact published version, asset, platform, official source and manifest before retrieval.
2. The downloaded artifact digest matches the official value. Any observed signature or SBOM is tied to the exact asset that offered it.
3. The asset name and install path agree with the website or catalog for that release, with source-only and published paths distinguishable.
4. Clean installation produces the expected receipt and executable at the resolved path, with digest and reported version verified against the release evidence.
5. The actual first operation succeeds or gives a precise supported refusal. Missing artifacts or provenance gaps remain explicit blockers.

### Negative / recovery cases

- Compare a separate truncated fixture archive with the published checksum before invoking the installer. Record the mismatch and absence of any install receipt, then test the complete official artifact in the clean lane.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Actual downloaded digest/readiness and installed executable identity agree with official published manifest
- Official installer and catalog distinguish published and source builds/limits
- Observable first operation validates package use; provenance gap is blocked/fail

### Fail criteria

- Mismatch or unknown digest treated as verified, unsupported signature claim, or stale binary mistaken for new install
- First-use failure ignored or unpublished release described as shipped
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact release URL/tag/SHA, asset hash and manifest, install receipt/path/version, notices status and harmless operation evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
