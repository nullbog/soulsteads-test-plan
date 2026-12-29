---
type: "Soulsteads Test Case"
title: "SUITE-RUN-04: Restore a stopped full backup on a separate volume"
description: "Executable Soulsteads test case SUITE-RUN-04."
tags: ["soulsteads", "test-case", "31-container-installation", "journey"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-04"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 251
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["ACP", "Agent Computer", "Agent Forge", "Agent Gateway", "Harness", "Agent Home", "Agent Manager", "Agent Messaging", "Agent Skillstore", "Agent Workboard", "Chat Connector", "Model Router"]
x-soulsteads-role: "Local operator and independent reviewer with permission to stop a disposable suite."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "stopped-private-backup", "restore-target", "durable-records", "approved-local-model"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["suite", "model-runtime"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-04: Restore a stopped full backup on a separate volume

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Recover credentials, application data, native histories and database contents from one private backup.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local operator and independent reviewer with permission to stop a disposable suite.

**Human gate:** false

**Automation class:** journey

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use a fully enrolled disposable suite, independent owner credentials, a completed native conversation, a Workboard project and a known Forge database fixture. Keep external connectors disabled.
- Prepare a fresh unused volume, an owner-only backup location and the original image digest, port settings and PostgreSQL major version.

### Steps

1. Record fixture digests and close writes. Stop the suite with the documented 45-second grace period and check container exit.
2. Archive the whole volume using the stopped read-only source and the documented `tar` command in the main repository. Inspect archive integrity and mode privately.
3. Create a new, empty volume. Restore the archive as the image UID with `--no-same-owner`, keeping the original installation offline.
4. Start the replacement installation with matching ports and engine settings. Sign in with the existing Manager and Messaging accounts.
5. Read the Workboard fixture, Forge database marker and native session history. Exercise one new authorized model turn and compare logs privately.
6. Stop the replacement and rehearse selecting the previous compatible image with a matching backup.

### Expected results

1. The service exits successfully. No writer or database server holds the volume.
2. The archive includes hidden markers, router setup, product state, native histories and the closed PostgreSQL cluster. No other user can read it.
3. All data is restored under the correct ownership. The original volume remains unchanged and unused.
4. Startup does not issue new owners or credentials. Existing sign-ins work, Manager applications open and the original conversation is readable.
5. Retained records agree with the original digests. Exactly one new turn completes. No original prompt is replayed and no credential appears in engine logs.
6. The rollback target has the reviewed data and image pair. Exactly one installation can resume writes.

### Negative / recovery cases

- Attempt the restore preflight with the target name already occupied. The existing project must be preserved and the operator directed to a fresh destination.

### Pass criteria

- The stopped backup is sufficient to recover application records and native conversations with existing credentials and no concurrent writers.

### Fail criteria

- A database or session is missing, the replacement rotates identity, the archive is exposed, or restoration overwrites active state.

### Blocked criteria

- Backup access, a compatible runtime or database, authorized local model or account verification is unavailable.

### Evidence

- Archive checksum and permissions, source and restore image IDs, verification results for each fixture and separate stop/start times.

### Cleanup

- Stop the restored project. Remove only the disposable archive and explicitly identified test volumes. Confirm there is no running duplicate.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
