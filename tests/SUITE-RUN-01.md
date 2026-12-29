---
type: "Soulsteads Test Case"
title: "SUITE-RUN-01: Start all products and inspect real runtime boundaries"
description: "Executable Soulsteads test case SUITE-RUN-01."
tags: ["soulsteads", "test-case", "31-container-installation", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-01"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 254
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["ACP", "Agent Computer", "Agent Forge", "Agent Gateway", "Harness", "Agent Home", "Agent Manager", "Agent Messaging", "Agent Skillstore", "Agent Workboard", "Chat Connector", "Model Router"]
x-soulsteads-role: "Local fixture owner and independent reviewer using a disposable engine and an isolated browser."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "source-lock", "private-volume", "service-dependencies"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["suite"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-01: Start all products and inspect real runtime boundaries

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Bring the suite up in one non-root container and see which products are ready before a model is connected.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local fixture owner and independent reviewer using a disposable engine and an isolated browser.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Build the main image from the reviewed revision. Keep the local source lock, product builds and image digest. Use the default service set, fresh private state and no model credentials.
- Install Python 3.11 or newer with PyYAML. Use an isolated test network for the smoke and leave the host service ports untouched.

### Steps

1. Run `python3 -B -m unittest discover -s containers`, inspect the Compose configuration and start `python3 -B containers/smoke.py "$engine" "$image"`.
2. Inspect `soulsteads-suite versions`, `soulsteads-suite status`, UID, mounts, capabilities and private state in the running image.
3. Inspect startup of Router, Workboard, Skillstore, Forge, Gateway, Messaging, ACP and Manager. Check PostgreSQL’s effective listener and socket.
4. Check anonymous Workspace, Manager and inference requests. Attempt nonterminal credential access and compare the service logs with the disposable secret values privately.
5. Create a Home agent and run `soulsteads --agents-dir /data/agents verify reader`. Check the Computer, Harness and ACP CLIs and packaged Chat Connector fixtures.
6. Compare listener health with the missing model state. Stop with the documented grace period.

### Expected results

1. The launcher validation succeeds and the smoke uses only disposable engine resources. Duplicate or invalid service selections are refused.
2. Twelve source revisions match the lock. The runtime is UID 10001, private data is writable, the root is read-only and no privileged runtime socket or device is attached.
3. All expected listeners answer on loopback. Forge uses its private PostgreSQL cluster through the local Unix socket. No database TCP port is listening.
4. Protected requests return 401. Nonterminal key display exits nonzero with empty stdout. No bootstrap or service credential appears in service logs.
5. Home verifies the selected agent. The tools are installed and do not start a guest, standalone fixture or external chat connection by default.
6. The suite reports service availability separately from model readiness. All supervised processes close and the volume remains available for reuse.

### Negative / recovery cases

- Run a second writer on the same volume. It must fail with no changes to existing keys. Restore the original service selection after checking the rejection.

### Pass criteria

- Service listeners, installed tools, isolated database, identity protections and expected startup status agree with the chosen deployment.

### Fail criteria

- A service is absent or public, a credential appears in logs or nonterminal output, or a healthy listener is presented as proof of inference.

### Blocked criteria

- An image, platform dependency or isolated volume is unavailable. Missing host guest support is separately recorded in the Computer case.

### Evidence

- Source lock comparison, image properties, listener and authentication statuses, UID and mode summary, verified Home record and exit status.

### Cleanup

- Confirm all smoke resources were removed. Keep the original installation outside the test unchanged.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
