---
type: "Soulsteads Test Case"
title: "SUITE-WORK-01: Inspect suite background work with the Router and services stopped"
description: "Executable Soulsteads test case SUITE-WORK-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-WORK-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 296
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads Suite", "Harness", "Model Router"]
x-soulsteads-role: "Isolated container operator and independent volume reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "fixed-background-project-volume", "both-background-profiles", "stopped-state-and-router-negative"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["suite", "harness"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-WORK-01: Inspect suite background work with the Router and services stopped

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Recover the visible state of suite-managed work from a saved volume.

**Products:** Soulsteads Suite, Harness, Model Router

**Role:** Isolated container operator and independent volume reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** docker, podman

### Preconditions / fixtures

- Use the exact suite image and Harness pin on one dedicated engine. Seed a private data volume with `/data/background/workspace` and Harness state from both suite profiles. Hold or seed valid living and stopped receipts plus foreign project or unrelated Messaging/ACP journals.
- Prepare an instrumented approved fixture route that can be unavailable and an independent volume snapshot. Select a separate Compose project or equivalent named container and record engine, image and volume identities.

### Steps

1. While the isolated suite is running, invoke `soulsteads-suite work` through a new exec process and `soulsteads-suite work --limit 1 --json`. Compare the candidate tasks and suggested actions against both background profiles.
2. Try an unrelated project, a foreign session, an invalid limit, and a supplied `--workspace` override. Inspect an absent or untrusted background path using a separate test volume.
3. Stop the Router and verify the report on the same state. Stop the fixture suite, then run `docker compose run --rm --no-deps suite work --json` on the same Compose project or an equivalent one-shot rootless Podman run using the same disposable volume.
4. Run the suggested inspection controls in the relevant authorized fixture context, and compare profiles, receipts, session bytes, output and Router request counts before and after.

### Expected results

1. The wrapper includes valid tasks from both same-workspace profiles with ordinary redaction. The bound is applied and any truncated report records limited coverage.
2. The suite keeps its fixed background workspace. Foreign and unrelated journals stay outside the view, invalid options are refused, and missing or unsafe paths fail without repairing or provisioning the volume.
3. The report reads local saved state and does not require credentials, Router replies or startup of dependency services. A stopped or unresolved task is described conservatively. No hidden replacement job starts.
4. Inspection commands refer to the correct task/session and leave saved records and original profiles unchanged. No model or approval action occurs during inventory.

### Negative / recovery cases

- Use an entirely empty volume and a symlinked background path. An unsupported engine or a Docker route failure cannot qualify the Podman evidence.

### Pass criteria

- The selected engine reports the correct fixed-workspace state before and after stop with no Router requests, writes to saved state or private details in the inventory.

### Fail criteria

- Read-only inventory starts services or mutates saved state, accepts a path escape, includes another project, or suggests automatic replay.

### Blocked criteria

- The exact image, selected engine, correct initialized volume, or isolated snapshots are unavailable. Synthetic wrapper tests alone do not qualify a container run.

### Evidence

- Image digest, selected engine, suite and Harness revisions, volume/scope identity, redacted reports and safe actions, and unchanged snapshots and peer counters.

### Cleanup

- Remove only the one-shot container, test Compose project or named container, and disposable cloned volume.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
