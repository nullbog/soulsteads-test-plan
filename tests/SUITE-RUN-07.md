---
type: "Soulsteads Test Case"
title: "SUITE-RUN-07: Complete combined-container browser tasks"
description: "Executable Soulsteads test case SUITE-RUN-07."
tags: ["soulsteads", "test-case", "31-container-installation", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-07"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 260
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads", "Agent Workboard", "Agent Forge", "Agent Gateway"]
x-soulsteads-role: "Local owner and operator using separate scoped synthetic credentials."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "private-owner-browser", "private-volume", "scoped-synthetic-key"], "required_roles": ["owner", "operator"], "required_build_keys": ["suite"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-07: Complete combined-container browser tasks

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Complete real first tasks in the combined installation and recover their state after container replacement.

**Products:** Soulsteads, Agent Workboard, Agent Forge, Agent Gateway

**Role:** Local owner and operator using separate scoped synthetic credentials.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** docker, podman

### Preconditions / fixtures

- Start a fresh isolated combined installation on a supported native Linux host-network lane, with a private persistent volume, unused ports and a clean browser. Record exact image digest, engine version and documented startup configuration. No external provider or upstream is needed.
- Prepare a harmless Workboard project and issue description, Forge's documented built-in no-model echo workflow, and a Gateway synthetic workload identity with no upstream request. Obtain credentials only through supported private operator paths and keep them out of evidence. Run the independent Skillstore author/reviewer and upgrade journey in SUITE-RUN-06 separately.

### Steps

1. Open Workboard from Manager, authenticate as its fixture owner and create the project and one issue. Record their identifiers in the native view.
2. Open Forge, authenticate and run the built-in echo workflow once. Inspect the completed run and its actual output in the native view.
3. Open Gateway, complete owner enrollment and create a narrowly scoped synthetic key. Inspect its metadata without copying or using the key against an upstream.
4. Try the relevant private views without authentication in a separate clean browser and attempt an ordinary out-of-scope operation with the synthetic identity where supported.
5. Gracefully replace the container using the same volume and configuration. Sign in again and inspect the Workboard records, Forge run history and Gateway key metadata.
6. Compare the native views with the owning product's supported durable source and record the actual output or state, separating transient workflow execution from persisted records.

### Expected results

1. The project and exactly one issue exist under their recorded identifiers in the combined installation.
2. The actual completed workflow output appears in Forge; a process status or imported workflow alone is not a completed run.
3. Gateway enrolls the intended owner and shows the intended scoped key metadata; no real upstream request or credential disclosure occurs.
4. Anonymous access to private records and the supported out-of-scope operation are denied without changing fixtures.
5. The same durable records and scoped identity survive replacement without silent credential rotation or duplicate creation; any transient execution state follows the documented contract.
6. Each observed native result agrees with its owning source, with build and persistence limitations recorded independently.

### Negative / recovery cases

- Cancel a supported creation before submission and verify no record appears. Correct one ordinary invalid field and retry once; do not broaden credential scope to pass.
- If the build does not offer a required native action or durable source, record the affected step as blocked, or fail an advertised missing capability.

### Pass criteria

- The three bounded browser tasks produce their actual results, preserve documented durable state on replacement and enforce the tested access boundaries.

### Fail criteria

- A task only displays health or a definition, an unauthorized operation succeeds, secrets are exposed, or replacement loses documented durable state.

### Blocked criteria

- The required engine, native browser action, private volume, credential, supported fixture or product dependency is unavailable.

### Evidence

- Image digest, engine and build identity, redacted native screenshots, fixture IDs, workflow output, scoped key metadata and before/after source observations. Never retain keys, passwords or real user data.

### Cleanup

- Revoke the synthetic key where supported, sign out, stop the test project and remove only its disposable volume and browser profile.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
