---
type: "Soulsteads Test Case"
title: "SUITE-RUN-06: Publish a local skill with independent author and reviewer identities"
description: "Executable Soulsteads test case SUITE-RUN-06."
tags: ["soulsteads", "test-case", "31-container-installation", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-06"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 257
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads", "Agent Skillstore"]
x-soulsteads-role: "Registry operator, submitting agent and separate human reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "separate-browser-sessions", "valid-skill-archive", "reviewer-only-upgrade", "restore-target"], "required_roles": ["operator", "author", "reviewer"], "required_build_keys": ["suite", "skillstore"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-06: Publish a local skill with independent author and reviewer identities

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Submit a harmless skill from a new suite and review it without sharing actor credentials or changing the review policy.

**Products:** Soulsteads, Agent Skillstore

**Role:** Registry operator, submitting agent and separate human reviewer.

**Human gate:** true (the reviewer inspects and approves only the named disposable candidate)

**Automation class:** browser

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Reserve a fresh private suite volume and a separate upgrade fixture from a prior installation with only the reviewer token. Record the earlier reviewer credential digest without exposing its value.
- Prepare a known-valid harmless skill archive, its digest and two unused versions. Use isolated browser sessions for submitter and reviewer. Do not run the submitted skill.

### Steps

1. Start the combined image on the fresh volume. In private terminals obtain `soulsteads-suite key skillstore-author` and `soulsteads-suite key skillstore`. Verify token file permissions and record only distinctness.
2. Connect with the author, submit the first candidate under **Submit release candidate**, inspect the pending release and try to approve that submission with the same identity.
3. In the separate reviewer session inspect the exact skill, version and digest. Approve it in **Catalog release review**. Compare the global catalog and native release inspection.
4. Recreate the container with the same volume. Recheck the review decision, original credential identities and both actor labels.
5. Start the updated image on the isolated older volume. Check the old reviewer digest and request the author token before explicitly adding the approved author using the documented operator command.
6. Retrieve the new token, submit the second version and approve it using the original reviewer. Stop and restore the upgraded volume into a clean project and inspect the release again.

### Expected results

1. The agent and human credentials differ and each file is private to the suite user. Neither credential is printed by an invocation without a terminal.
2. The pending version is attributed to `local-author`. Self-review is unavailable or refused and the submitted version has no approval.
3. The exact version reaches the catalog once. Inspection identifies `local-author` as agent submitter and `local-reviewer` as human reviewer.
4. The same version and identities remain. Restart issues no replacement credential.
5. The previous reviewer digest is unchanged. The launcher explains that the author token is absent. Only the operator's explicit action creates the new identity.
6. The upgraded registry accepts independent submission and approval. Restored inspection shows the exact reviewed version and the original reviewer.

### Negative / recovery cases

- Present an unrelated fixture token or a stale candidate revision. Approval must leave the catalog unchanged. Sign in as the correct reviewer and open the current candidate before retrying.

### Pass criteria

- Author and reviewer are independently usable and the role boundary holds across initial setup, restart, upgrade and restore.

### Fail criteria

- Credentials are shared, a submitter approves its own change, a previous reviewer is silently replaced or an existing registry gains an unrequested token.

### Blocked criteria

- No eligible upgrade baseline, harmless package, private engine or independent approved reviewer is available. Record which part of the journey remains unverified.

### Evidence

- Masked actor and role labels, version and archive digest, private file modes, unchanged credential comparison, decision result and restored catalog record. Never attach raw tokens.

### Cleanup

- Sign out, remove the two disposable installations and isolated restore copy, and verify no unrelated registry or actor changed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
