---
type: "Soulsteads Test Case"
title: "IMAGE-PODMAN-01: Build, operate and replace each standalone image on rootless Podman"
description: "Executable Soulsteads test case IMAGE-PODMAN-01."
tags: ["soulsteads", "test-case", "31-container-installation", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "IMAGE-PODMAN-01"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 250
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["ACP", "Agent Computer", "Agent Forge", "Agent Gateway", "Harness", "Agent Home", "Agent Manager", "Agent Messaging", "Agent Skillstore", "Agent Workboard", "Chat Connector", "Model Router"]
x-soulsteads-role: "Local operator and independent reviewer with a private test engine and disposable state."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["podman"], "required_receipts": ["dedicated-engine", "isolated-product-state", "runtime-dependencies", "installed-image-smoke"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["podman"], "variant_build": true}
x-soulsteads-variants: ["acp", "computer", "forge", "gateway", "harness", "home", "manager", "messaging", "skillstore", "workboard", "chat-connector", "router"]
---

# IMAGE-PODMAN-01: Build, operate and replace each standalone image on rootless Podman

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Run one product independently on rootless Podman with its documented user, required dependencies and durable state.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local operator and independent reviewer with a private test engine and disposable state.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** acp, computer, forge, gateway, harness, home, manager, messaging, skillstore, workboard, chat-connector, router

### Preconditions / fixtures

- Select the row above. Prepare the documented service dependencies and authorization before starting. Record the exact working tree, architecture and rootless Podman version.
- Use the current unprivileged user’s Podman storage. Confirm rootless mode, mapped volume ownership and any required Netavark support.

### Steps

1. Build from the selected checkout with `engine=podman` and a unique local image tag. Record the image ID, configured user, runtime entry point and build inputs.
2. Run the selected installed-image smoke with disposable state. Record exit, effective UID, home ownership, writable paths and the documented network mode.
3. Start the documented service or CLI and perform the positive operation for the selected row. Check the corresponding authenticated read or authoritative local record.
4. Repeat with a missing prerequisite on a separate copy, such as an absent required config or unavailable service. Restore the original prerequisite and retry.
5. Stop the service, create a replacement from the same image and reattach only its dedicated state. Recheck the operation and compare the original records.
6. Remove just the disposable project and inspect leftover container, network and volume names.

### Expected results

1. The pinned build completes on rootless Podman. The runtime has the documented non-root identity and entry point. Operator credentials and local runtime data are absent from the context.
2. The installed binary runs with its expected effective permissions. No broad host privileges or unrelated host directory are required.
3. The row’s concrete product outcome is visible and agrees with the persistent store or protocol response. A help command alone cannot satisfy the operation.
4. The failure is visible and actionable without exposing credentials or silently replacing state. The original fixture remains usable.
5. The original process stops within its grace period. Declared durable data and permissions survive. Stateless fixtures start cleanly without replaying an earlier action.
6. No fixture process or unexpected engine resource remains. Other projects have not been touched.

### Negative / recovery cases

- Use a non-writable data mount or unsuitable UID only on a throwaway copy. Confirm the documented failure or safe recovery. Never make the data world-writable to pass.

### Pass criteria

- The native build, installed smoke, actual operation, negative path and replacement succeed for this exact engine and product.

### Fail criteria

- A build is broken, an effective UID cannot perform required writes, an advertised operation fails, identities change on restart or the test damages unrelated state.

### Blocked criteria

- The selected local engine, product dependency or authorization is missing. An image imported from another engine cannot establish a native build.

### Evidence

- Source and image digests, engine configuration, sanitized build and smoke results, runtime record ID and pre/post replacement proof.

### Cleanup

- Remove only the uniquely named resources created by this case. Retain the redacted failure summary and record any incomplete teardown.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
