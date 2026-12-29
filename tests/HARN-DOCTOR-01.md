---
type: "Soulsteads Test Case"
title: "HARN-DOCTOR-01: Check local readiness without dispatching or revealing private configuration"
description: "Executable Soulsteads test case HARN-DOCTOR-01."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-DOCTOR-01"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 301
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Harness operator and independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["isolated-harness-profile", "private-redaction-markers", "independent-offline-counters"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness"]}
x-soulsteads-variants: ["offline"]
---

# HARN-DOCTOR-01: Check local readiness without dispatching or revealing private configuration

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

**User job:** Determine whether the selected profile can start and which local approvals it would use.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** offline

### Preconditions / fixtures

- A credentialless procedure, private marker config, counted synthetic endpoint, two workspaces and an initially absent home.

### Steps

1. Run `soulsteads-harness --config agent.toml --home ABSENT doctor` and repeat with `--json`. Compare the selected adapter, model, HTTP(S) origin, availability and versioned checks with the fixture.
2. Use unique markers in the URL path, credential configuration, instructions, workspace path, command arguments and MCP settings. Compare both reports with the input markers and the call counter.
3. Set different effective approvals on built-in tools, including a live-gated question tool. Use an unavailable workspace, invalid config and missing credential in separate trials.
4. Repeat with a provider process that deliberately fails immediately if contacted. Compare the approved workspace override with an unavailable override while watching the home path.

### Expected results

1. The two forms agree on the selected route and readiness. Provider traffic stays at zero, the absent home stays absent and the existing home is unchanged.
2. The report omits private markers, states whether a configured credential is available, and leaves MCP servers unchecked. Commands and integrations never run.
3. Approval entries reflect the selected profile and surface requirements. Unavailable inputs produce stable redacted diagnostics and nonzero status with zero dispatch.
4. The valid override changes local readiness only, and the unavailable override is reported by its fixed code. The process receives zero connections and neither override creates state.

### Negative / recovery cases

- Repeat using an origin containing credentials, a query or a fragment. Verify the report hides the unsafe origin and records no request.

### Pass criteria

- Compare route selection, local approval and readiness with both reports. Verify every redaction marker is absent and request and home counters stay at zero.

### Fail criteria

- Readiness misidentifies the route or approval, exposes a marker or changes local or provider state.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Selected revision, output, exit statuses, request count, private-marker scan and before/after home checks.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
