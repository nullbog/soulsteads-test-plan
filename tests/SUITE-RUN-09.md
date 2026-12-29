---
type: "Soulsteads Test Case"
title: "SUITE-RUN-09: Opt into reviewed Messaging files, return to read-only and restore"
description: "Executable Soulsteads test case SUITE-RUN-09."
tags: ["soulsteads", "test-case", "31-container-installation", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-09"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 265
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads", "Agent Messaging", "Harness", "Model Router", "ACP"]
x-soulsteads-role: "Private Workspace owner, suite operator and independent file/evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "approved-local-chat-route", "private-owner-browser", "fresh-default-and-reviewed-volumes", "held-tool-review", "independent-restore-targets"], "required_roles": ["owner", "operator", "reviewer"], "required_build_keys": ["suite", "messaging", "harness", "model-router", "model-runtime"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-09: Opt into reviewed Messaging files, return to read-only and restore

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Enable reviewed native file operations during fresh suite setup, retain owner and conversation state when opting out, and verify both saved modes after restore.

**Products:** Soulsteads, Agent Messaging, Harness, Model Router, ACP

**Role:** Private Workspace owner, suite operator and independent file/evidence reviewer.

**Human gate:** true (approve the real local model route, exact proposed operations and each isolated restore).

**Automation class:** browser

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use the exact combined image on the selected engine, two fresh disposable projects, a real authorized local `local-chat` route, private browser profiles and separate restore volumes. Keep external connectors disabled. Prepare synthetic file markers, exact expected bytes and independent request and effect counters.
- Establish one default read-only project and one reviewed project. Set `SOULSTEADS_MESSAGING_REVIEWED_FILES=true` before first provisioning or enrollment of the reviewed project. Plan separate stopped backups before and after disabling. Follow the [suite Messaging profile instructions](https://github.com/soulsteads/soulsteads/blob/feat/integrated-runtime-20261229/docs/CONTAINER.md#choose-reviewed-file-tools-in-messaging).

### Steps

1. Enroll and sign in on both projects. Compare the saved native launch, tool grants, approvals, steering and workspace paths. On the already provisioned default project, try setting the opt-in and recreating it without discarding its volume.
2. Start a new chat in the reviewed project. Request a marker read; compare the displayed path and exact approval. Deny a proposed write, then review and approve a fresh write or edit with known output. Compare both the granted and excluded workspaces and the ACP profile.
3. During a separately held supported action, submit a correction to the live turn and observe its status. Verify it cannot change the already displayed operation. Deny that action if the correction changes it, and review a fresh proposal. Finish the chat and take a stopped backup before disabling.
4. While stopped, exercise an explicit false environment value on the reviewed installation. Run `soulsteads-suite disable-messaging-reviewed-files` through the documented stopped Compose command. In a separate scratch copy first change its pinned launch or file profile, then test that the command preserves the edited configuration.
5. Restart the opted-out project. Sign in as the same owner, inspect the old transcript without resuming effects and start a new chat. Read the default `/data/workspace` marker. Request a write and verify the new chat cannot perform it. Take a stopped backup of the opted-out project.
6. Restore the two backups one at a time into separate disposable volumes with their saved ports and configuration. Verify the saved owner and historical file digests, then open a new chat in each to verify its saved mode. Look for unsolicited inference, enrollment creation, review decisions or replayed file operations.

### Expected results

1. Only the fresh opted-in project enables `toolApprovals`, ACP steering and the dedicated four ask-only file tools in `/data/messaging-files/workspace`. Setting the flag later leaves the default installation unchanged.
2. The reviewed read and write or edit have exact private previews. Denial produces zero effects and approval produces one expected effect. Default Messaging and ACP remain read-only and have independent state.
3. The correction is scoped to the live turn and an actual eligible boundary or is reported undelivered. It confers no approval and does not mutate the original displayed proposal. The stopped backup captures the completed state.
4. The explicit false value on the enrolled profile stops activation with opt-out guidance. The stopped opt-out rewires only the managed launch and approvals. It refuses customized launch or profiles without rewriting them.
5. The same owner, old transcript and reviewed artifact remain available. A new chat uses the read-only profile and cannot write. Old conversation bindings are treated as historical; they do not establish the new chat's grants.
6. The pre-opt-out backup restores its saved reviewed mode. The post-opt-out backup restores read-only mode. The files and owner state match their respective snapshots, and restore never submits decisions or replays effects.

### Negative / recovery cases

- From an independent browser attempt to inspect or answer a pending review without the owner session. After a profile change, use a new chat for capability verification. An earlier active conversation, successful page load or scripted provider result is insufficient evidence of the new grants or real inference.

### Pass criteria

- Fresh opt-in, exact native reviews, correction boundaries, explicit opt-out and restored saved modes are demonstrated with real local inference and independent file/state comparisons.

### Fail criteria

- Approval is bypassed or applied to another turn, an existing volume silently changes, a write is offered under the fresh read-only chat, or restore loses state, rotates identity or replays an effect.

### Blocked criteria

- A supported engine, exact build, isolated browser owner, real local route, reviewer, independent counters or required stopped backup is unavailable.

### Evidence

- Image and product identities, model and browser lane, redacted approval and correction phases, exact operation and effect counts, file digests and backup comparisons. Exclude passwords, keys, codes, private review contents and raw transcripts.

### Cleanup

- Sign out and stop only the fixture suites. Remove the dedicated volumes, backup and browser profiles and revoke disposable credentials after evidence review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
