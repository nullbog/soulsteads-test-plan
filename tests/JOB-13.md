---
type: "Soulsteads Test Case"
title: "JOB-13: Operate agents across machines"
description: "Executable Soulsteads test case JOB-13."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-13"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 65
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-12"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Messaging", "Forge", "Gateway", "Skillstore", "Model Router"]
x-soulsteads-role: "Fleet operator repairing and opening enrolled services"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-13: Operate agents across machines

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-12](JOB-12.md)

**User job:** See and fix suite health from Manager.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Model Router

**Role:** Fleet operator repairing and opening enrolled services

**Severity:** P0

### Preconditions / fixtures

- Actual Manager build, authorized disposable local and second fixture host where available, registered harmless native service and matching independently reachable local endpoint; version-specific setup capability recorded.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Register resources/apps.
2. Break path/service/app URL.
3. Follow finding to fix.
4. Open native apps.

### Expected results

1. Each registered resource appears with its exact machine, app address and management or observation role.
2. The fixture produces distinguishable findings for the path, service and app address problems with relevant freshness.
3. The repair link leads to the exact affected configuration or service. After repair the recorded health updates for that resource.
4. Launching a ready native app reaches its actual registered origin and follows the documented sign-in boundary.

### Negative / recovery cases

- Stop one disposable enrolled service using normal documented controls, inspect changed reason/freshness and actual app response; repair/restore within explicit fixture consent then recheck same resource identity.

### Pass criteria

- Reachable/observed/controlled/needs-setup consistent with fix links.
- Setup generates valid policy.

### Fail criteria

- Health pages contradict; setup invalid; sign-in handoff unexplained.

### Blocked criteria

- Block missing second host/private tunnel, documented control grant or native app login; one local host passing is not cross-host proof.

### Evidence

- Host/resource IDs and scope labels, before/after status time, setup validation, actual service/app response, sign-in handoff and repair receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Restore/stop test services, remove test enrollments and credentials using supported path; leave other host state untouched.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
