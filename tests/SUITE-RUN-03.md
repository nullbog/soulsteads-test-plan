---
type: "Soulsteads Test Case"
title: "SUITE-RUN-03: Recover a partial startup, failed child and port conflict"
description: "Executable Soulsteads test case SUITE-RUN-03."
tags: ["soulsteads", "test-case", "31-container-installation", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-03"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 256
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["ACP", "Agent Computer", "Agent Forge", "Agent Gateway", "Harness", "Agent Home", "Agent Manager", "Agent Messaging", "Agent Skillstore", "Agent Workboard", "Chat Connector", "Model Router"]
x-soulsteads-role: "Local operator and independent reviewer with permission to stop a disposable suite."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "disposable-child-process", "partial-install-copy", "port-conflict"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["suite"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-03: Recover a partial startup, failed child and port conflict

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Spot a broken installation and restore service without losing an existing account or data.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local operator and independent reviewer with permission to stop a disposable suite.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use only a throwaway project and isolated network. Keep a known-good separate backup with recorded account and Workboard markers. Obtain the supervised child PID from the disposable container.
- Reserve a local test port with a disposable helper. Create a second fresh volume with an incomplete product directory and unique marker.

### Steps

1. Start `SOULSTEADS_SERVICES=workboard,manager` on a fresh volume. Check `status`, account creation and a persisted Workboard record.
2. Stop the instance. Attempt startup on a conflicting port or with a changed saved port. Compare the marker and saved port file.
3. Use the separate incomplete volume and attempt to start the matching product. Compare its marker before and after.
4. Restore valid ports and the original good volume. Terminate only the supervised Workboard process in the disposable container. Observe the parent and other service.
5. Start the full default service set on the good volume. Verify the existing account and Workboard item.

### Expected results

1. Only the requested services run. The selected ports match the input and no unused database is initialized.
2. Startup fails with a specific port diagnostic. The original service, account and settings are not replaced.
3. Unrecognized or incomplete state is refused. No new key, blank profile or replacement database is created over the fixture.
4. The supervisor reports the unexpected exit, stops the remaining product and exits nonzero. No stale healthy state remains.
5. The existing records survive and newly selected services initialize once. Repeating startup with the same selection is safe.

### Negative / recovery cases

- Use `SOULSTEADS_SERVICES=messaging` without Router and an invalid duplicate selection. Both fail before writing new service state. Restore the documented dependencies.

### Pass criteria

- Each injected failure is visible, no marker is replaced, and the healthy project returns with its saved work.

### Fail criteria

- A partial installation is overwritten, a stopped child is reported healthy, an unselected product starts or a failure destroys an existing record.

### Blocked criteria

- A safe disposable state copy or independent mechanism to induce the selected failure is unavailable.

### Evidence

- Service selection, before/after marker and identifier digests, sanitized exit diagnostic, service and supervisor states, recovery observations.

### Cleanup

- Release the helper port and remove isolated partial test volumes after preserving sanitized results.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
