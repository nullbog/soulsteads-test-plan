---
type: "Test Reference"
title: "Fixture catalog"
description: "Soulsteads test plan concept: Fixture catalog."
tags: ["soulsteads", "test-plan", "reference"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "reference/fixture-catalog.md"
---

# Fixture catalog

| Fixture | Purpose | Must prove |
|---|---|---|
| Mock model | Deterministic Harness/Messaging/Router | Text, tools, streaming, timeout, error |
| Worker/reviewer/observer/outsider | Identity boundaries | Edit, review, read-only, denied |
| Sample skill | Skillstore/Home | Valid root, invalid root, rollback |
| Release workflow | Forge | Import, run, schedule, failure |
| Gateway routes | Approval/upstream | Auto, approval, deny, expiry, 502 category |
| Manager policy cases | Health/setup | Reachable, missing path, wrong port, unsupported kind |
| Long-content seed | Scale/UI | Overflow, search, filters, mobile |
| Six provider fixtures | [Chat routing](../journeys/30-chat-routing-and-settings.md) | Authorized sender and room, distinct excluded sender and room, event replay, typed mention and delivery counts |
| Saved account directory | [Browse channels](../tests/CHAT-SCOPE-05.md) | Similar names, distinct IDs, excluded rooms, partial pages and an independent read counter |
| Provider menu and session | [Provider controls](../tests/CHAT-MENU-01.md), [app and backend matrix](../tests/CHAT-MENU-02.md) | Registered or typed entry point, scoped selection receipt, capability report, inactive session and held turn |
| Native approvals | [Per-app decisions](../tests/CHAT-MENU-03.md), [local inference and files](../tests/MSG-NATIVE-04.md) | Provider receipt, held turns, wrong requester, expiry, actual allow and deny counts and isolated directory digests |
| Session usage and context maintenance | [Attached usage and compaction](../tests/CHAT-MENU-04.md) | Known and partial usage counts, preserved original history, exactly one eligible compaction and same-session recovery |
| Enrolled owner | [Update sign-in](../tests/MSG-SETTINGS-03.md) | Separate browser sessions, recovery key, prior transcript and durable storage |
| Existing owner Workspace | [Ordinary settings](../tests/MSG-SETTINGS-01.md) | Same onboarding controls, approved directory, write-only settings, cancelled draft, separate existing and new chats |
| Native agent workspace | [Review file access](../tests/MSG-NATIVE-02.md) | Exact grant boundaries, marker absent from prompt, request count, changed and unchanged files after decisions; generated reviewed-file mode and downgrade; held active turn and scoped correction |
| Engine and isolated volumes | [Installation](../journeys/31-container-installation.md) | Actual architecture, source revisions, image digest, private data, stopped backup, distinct restore destination |
| Browser and API client | [Browser controls](../journeys/32-web-ui-controls.md) | Existing session and anonymous control, real persisted action, working API during opt-out, no extra owner; separate product logins and private fixtures on distinct loopback ports for session isolation |
| Local model and editor | [Harness](../journeys/33-harness-workflows.md) | Served model and runtime, approved isolated workspace, journal, exact bytes, no early inference |
| Native background and long-session model | [Harness background](../journeys/35-harness-background.md) | Approved destination and budget, isolated home, held permission and request controls, independent effect counters, bounded provider peer, nine-link fixture and checkpoint evidence |
| Bundled Router and background workspace | [Suite background](../tests/SUITE-RUN-08.md) | Ready scoped route, fixed grants, exact task identity and effects after launcher exit, credential failure, and stopped-volume recovery |
| Questions on existing container volumes | [Standalone questions](../tests/HARN-BG-05.md), [suite questions](../tests/SUITE-RUN-08.md) | Explicit profile opt-in, original profile and receipts, exact live selection, separate tool approvals and stale-answer refusal |
| Default and fresh reviewed Workspace | [Suite Messaging profiles](../tests/SUITE-RUN-09.md) | Independent browser owner and test volumes, reviewed grant and correction boundaries, explicit opt-out and pre/post-change restore baselines |
| Reviewed waiting goal and charged summaries | [Goal worker controls](../tests/HARN-GOAL-01.md), [Goal checkpoints](../tests/HARN-GOAL-02.md) | Separate tool and goal reviewers, held admission and approval, controlled Workboard review/unavailable sequence, independently verified file/Workboard outcome, durable budget and recovery evidence |

The [fixture requirements](dispatch-prerequisites.json) list exact role, build and receipt names by case. Use [run records](../docs/24-recording-a-run.md) to separate real devices and provider accounts from emulation and protocol fixtures.

## Scoped chat and Harness fixtures

| Fixture | Cases | Must prove |
| --- | --- | --- |
| Verified Socket Mode threads | [Slack links and shortcuts](../tests/CHAT-SLACK-01.md), [Slack native models](../tests/MSG-SLACK-01.md) | Acknowledgement order, held canonical lookup, same-channel reply and root mismatch, shortcut with zero lookups, excluded actor, private responses and independent request counts |
| Mattermost registrations and proxy | [Mattermost legacy and aliases](../tests/CHAT-MM-01.md) | Original two triggers, selected optional aliases with separate tokens, exact team/root/actor, unauthorized and repeated callbacks |
| Existing owner browser and provider fixture | [Discord binding import](../tests/MSG-DISCORD-01.md), [Slack settings](../tests/MSG-SLACK-01.md) | Normal connector settings, stale and legacy writes, exact saved values, restart, and separately observed synthetic interactions |
| Offline session handoff and path aliases | [Harness handoff](../tests/HARN-HANDOFF-01.md) | Separate private homes and output, physical and symlinked project paths, controlled loopback model, synthetic private markers, independent request/effect counters and byte snapshots |
| Exact-project work and saved suite volume | [Harness work](../tests/HARN-WORK-01.md), [suite work](../tests/SUITE-WORK-01.md) | Active, waiting, stopped and stale evidence, another project, unchanged journals, limits, and an initialized isolated volume for Router-free inspection |
| Mixed file batch with competing destinations | [Reviewed creation](../tests/HARN-EDIT-01.md) | Original and absent paths, owned parent, exact review, refusal of occupied or substituted paths, partial receipt and separate reversal |
| Numbered ACP and Workspace questions | [ACP questions](../tests/HARN-ACP-QUEST-01.md), [owner questions](../tests/MSG-QUEST-01.md) | Opted-in and unsupported clients/profiles, exact local model, held and stale replies, select and decline, independent preview and file permission |
| Harness route diagnostics | [Offline](../tests/HARN-DOCTOR-01.md), [live](../tests/HARN-DOCTOR-02.md) | Private config markers, zero-dispatch counter, approved exact models, fixed synthetic probes and independent request counts |
| Named child fixtures | [Role grants](../tests/HARN-ROLE-01.md), [activity and correction](../tests/HARN-ROLE-02.md) | Narrowed tool grant, foreign identity, held child, shared counts, processed correction and process-loss evidence |
| Recoverable editor removal | [ACP](../tests/HARN-ACP-REMOVE-01.md) | Idle and active owned sessions, unresolved review, foreign project and before/after journal digests |
| Full-screen question fixtures | [Approved local routes](../tests/HARN-TTY-QUEST-01.md), [synthetic controls](../tests/HARN-TTY-QUEST-02.md) | PTY, unique numbered labels, separate file preview and denial, escape and retired input |
| Suite worker control and restore | [Detached suite work](../tests/SUITE-BG-01.md) | Dedicated engine, saved default and opted-in profile, held review/correction/question, exact receipts and separate stopped restore target |

The suite inspection and detached work cases require evidence scoped to the selected engine and volume. A receipt for a synthetic callback, browser save, model request or container startup covers its own observation. Use the approved real local model receipt for the applicable `qwen38` variant.

## Package and private model fixtures

[Native package notices](../tests/NATIVE-NOTICES-01.md) require the selected product’s release toolchain, target-specific dependency graphs, verified upstream text and registry archives, Linux baseline notice trees and actual Apple artifacts. A simulated binary covers notice collection only.

[Router service staging](../tests/ROUTER-SERVICE-01.md) requires a native Linux or macOS host and disposable homes with short and long temporary roots. Keep native service inventory and the generated unit checks separate. [Messaging configuration](../tests/MSG-CONFIG-01.md) uses an isolated project, synthetic settings and local request counters. Record the exact default or reduced build and Connector checksum. Never reuse results across variants.

[Release verification](../tests/CHAT-PACKAGE-02.md) uses read-only access to the exact native run and attempt, aggregate ZIP, release attachments and original qualification-only run at workflow commit `666928d`. Record the tagged SDK under `chat-connector` and the dispatch revision under `qualification-workflow`. [Registry and Messaging verification](../tests/CHAT-PACKAGE-03.md) additionally needs both distinct reviewed 0.3.0 archives, public registry/index/docs evidence, an exact committed Messaging lock, isolated Cargo caches and mocked future-publication controls. Keep both crate digests, ZIP digest and GitHub release ID separate. No test uses a registry upload token.

[Connector package qualification](../tests/CHAT-PACKAGE-01.md) needs exact source commits, a reviewed archive digest, locked dependencies and the committed Messaging consumer. A CI workflow definition alone is not an observed CI run. [Private model setup](../tests/MSG-PRIVATE-01.md) needs a specifically approved address, keyless independently instrumented peer and existing profile; the offline browser fixture proves only its simulated checks. [Scoped native controls](../tests/CHAT-MENU-05.md) need two distinct chat/session scopes, a held turn, capability advertisements and separate actor identities.

## Chat controls and installed clients

Start with [CHAT-MENU-02](../tests/CHAT-MENU-02.md). Set `SOULSTEADS_CHAT_TEST_CONFIGS` to a private JSON file mapping backend names to the corresponding Messaging `acp.backends` entries for disposable clients. Run the selected fixture from the Messaging checkout.

```sh
cargo test --test telegram_model_menu installed_clients_use_the_private_telegram_controls -- --ignored --nocapture
cargo test --test wire_api_replay installed_clients_use_threaded_socket_chat_controls -- --ignored --nocapture
```

The first test uses a Telegram API fixture and checks help, command discovery, model readout, and eligible mode and effort menus. The second uses verified Slack Socket Mode and a Discord Gateway fixture to check typed settings and command discovery within the originating chat scope. Both start the configured client process.

Record the actual installed client or the identified ACP stand-in for each provider variant. A provider fixture against a stand-in establishes transport behavior. A direct client probe establishes the advertised capabilities. The paired record needs evidence from the same provider event and attached client. Record settings, approved harmless native commands, held-turn cancellation and previous-picker behavior separately. If an isolated client requires unavailable authentication, record the blocker and leave its live session steps pending.

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
