---
type: "Test Reference"
title: "Multiuser conformance fixtures and product acceptance"
description: "Reusable identities, storage lanes, trust boundaries and exact pass/fail evidence for the proposed Soulsteads multiuser architecture."
tags: ["soulsteads", "test-plan", "multiuser", "security", "storage"]
timestamp: "2026-12-26T22:00:00Z"
x-soulsteads-path: "docs/24-multiuser-conformance.md"
---

# Multiuser conformance: two people, two workspaces, explicit sharing

> **Target contract, not shipped support.** This plan implements acceptance criteria for the proposed [multiuser RFC, exact draft 2a708ea1](https://github.com/soulsteads/soulsteads/blob/2a708ea1ef1e6a13affd3d19641e7c563c85c512/docs/MULTIUSER.md). The user selected SQLite as the out-of-the-box default wherever qualified. No product was executed for the preparation of this plan. A passing design, schema or static test does not establish multiuser readiness.

Use the [multiuser acceptance journey](../journeys/42-multiuser-acceptance.md) cases UI-ACCEPT-22 through UI-ACCEPT-53. Each is an independent executable case concept with an explicit human gate, existing preflight, and pass/fail/blocked result. Do not substitute direct SQL checks for the user journey. Run the actual browser, CLI, API, MCP or worker surface that the exact build advertises. Where multiple surfaces exist, prove the common authorization decision on all applicable surfaces; a missing UI route does not prove an API is protected.

## Test fixtures and identity matrix

Use a disposable test-only installation with known unique IDs and neutral synthetic markers. Obtain owner approval for the installation, identity creation, network or runtime change, scope of negative fixture checks and any intended controlled effects. Do not test production accounts, real provider credentials or services. The tester knows both fixture IDs to perform a deliberate scope check, never arbitrary discovery of third-party records.

| Principal / resource | Initial scope | Explicit shared scope | Denied |
|---|---|---|---|
| Human A, independent normal login/browser A | WA owner; own private resource A-private | WS owner; can grant a named WS resource according to product policy | WB by default; unassigned machine and credentials |
| Human B, independent normal login/browser B | WB owner; own private resource B-private | WS member/reviewer or read-only, *only* the selected shared resource | WA, A-private in WS, A's credentials/session, grant escalation |
| Agent G-A and G-B | Separate service identity with exact workspace + capability and credential audience | Optional explicitly scoped shared job/artifact | Human-only actions, another agent's sessions, foreign task or credential, arbitrary host operation |
| Machine M-A and M-B | Separately enrolled machine identities, explicit node policy, actual host/runtime attestation | Optional one permitted named read-only resource | Other node, root/shell/credential privileges beyond existing node policy |
| WA and WB | Distinct immutable IDs, both may use the same display name, issue ID label, alias, filename or job label | None | Inferred access based on a matching name/path |
| WS | One deliberate shared workspace, A and B separately authenticated; private A and explicitly shared resources within WS | Specific member/resource role granted by owner | Assumption that membership shares all files, credentials, transcripts or approvals |
| Reviewer R | B may serve as independent reviewer only if product admits B and B is not the author | Exact reviewed revision and work evidence | Self-review, stale revision, broader execution rights |
| Database roles | Product A runtime and Product B runtime, nonowner/nonsuperuser and own schema; separate migration/admin fixture | None by default | Cross-schema reads/writes/grants, shared admin credentials |

Use actual divergent data values (e.g. fixture marker `wa-test-report-01`, `wb-test-report-01`), not tokens or personal data. Use a controlled model endpoint or mock effect counter, no live model quota, bot account, external mutation or real deployment. Every negative must have a positive own-resource control before and after: correct build, reachable service, correct credential scope and authorized operation produce an observed result. An empty page, disabled button, timeout or absent reply alone is not evidence of denial.

## Deployment lanes and required receipts

| Lane | Required setup and evidence |
|---|---|
| Published release baseline | Exact release asset digest, actual installed binary and reported version, documented existing single-owner or trusted-local contract. Do not fail a release for a proposed feature it has never advertised; mark target lane blocked. |
| Exact proposed source | Commit/tree, build instructions and actual binary/fixture digest, explicit feature opt-in and qualifier. No release-ready claim. |
| SQLite default | Fresh non-root normal user where supported; no remote DB configured. Verify private product-owned state path/mode, schema version, transaction/readback, restart and default service usability. No SQLite on shared network filesystem. |
| PostgreSQL opt-in | Disposable server/databases and exact supported version; two services separately configured with dedicated roles and product schemas (or separate databases). Separate migration/backup role from nonowner/nonsuperuser service role. Verify schema isolation and TLS for remote DB. Database/server administrators remain trusted infrastructure operators; schema ACLs do not protect against them. |
| Forge existing hybrid | Verify supported dedicated PostgreSQL/DBOS plus local admission SQLite and single execution owner; no SQLite-only success claim without equivalent executor, queue, receipt/recovery proof. |
| Local/library-only | Home, Harness, Computer and ACP/Connector library paths can stay file/runtime-backed or stateless. No mandatory Manager or DB service merely to make a uniform catalog. Managed metadata support is a separate target. |
| Runtime isolation | Same-UID trusted local executions are a baseline, never proof of mutually distrustful tenants. Use separate OS-user permissions or separately qualified worker/container/VM identities, private runtime socket and volume, explicit mounted root, controlled local input. |
| Actual application surface | UI on supported desktop/mobile as applicable, two independent browser profiles, authorized API/CLI/MCP and actual background operation. Keep browser emulation, physical device, synthetic provider and live account evidence separate. |

Use the existing [case preflight contract](21-okf-executable-test-flow.md) and [evidence format](05-evidence-and-reporting.md). At minimum each case receipt carries:
- case ID, target/released/source lane and qualification status, product/commit/version, original release asset SHA256 or actual built binary digest, executable path, OS/architecture/device/runtime, and timestamp;
- selected backend, DB version and schema/migration revision, writer/concurrency mode and product schema/role identity (no passwords), positive/negative/recovery test method;
- fixture ID, human IDs and role/grant revision, workspace and resource IDs, agent/machine identity, runtime/host trust boundary, explicit approval of the disposable effect;
- annotated expected/actual outcomes and authoritative readback (before/after revision, count or hash, operation/receipt ID; actual worker/provider invocation counter for denied or uncertain effects), independent reviewer decision and redacted evidence links.

Classify **Pass** only where all applicable requirements are observed for the exact declared lane. **Fail** any claim of released support contradicted by observed behavior, authorization bypass, cross-tenant metadata/data/credential/effect leak, duplicated effect, stale privilege or unsupported readiness claim. **Blocked** means a dependency, implementation, version, authorization, runtime or test fixture is unavailable; include owner/next action and continue independent lanes. A source-only preview stays preview; a fixture alone is not actual external provider or physical-device qualification. Stop on real unintended effect or secret disclosure and retain only sanitized evidence. Severity P0 for isolation/credential/authority/data loss/duplicate effect; P1 for misleading product/setup readiness without an observed security break.

## Product-specific surfaces and exact baseline

Source commit references are the audited RFC snapshots, not moving main; published release links are the current verified tag listings when this plan was prepared. Tagged guides dictate actual commands and labels. New identity/PG settings and role names in the RFC are conceptual, not existing CLI flags. Re-audit exact candidate help and documented UI before execution. Refer to existing product cases for installation and normal-function controls rather than duplicating those checks.

| Product and released baseline | Source baseline / actual current surface | New cases and blocked target path |
|---|---|---|
| [Workboard v0.5.0](https://github.com/soulsteads/soulsteads-agent-workboard/tree/v0.5.0) | [source](https://github.com/soulsteads/soulsteads-agent-workboard/tree/9c721f8a611f61799db65e9b073be6e493b1a700); browser, board CLI/HTTP/MCP and worker claims. SQLite; separate human account and board actor scopes. | UI-ACCEPT-32: workspace namespaces and explicit actor grants across claims, review, receipts; PG parity only when implemented. |
| [Messaging v0.7.0](https://github.com/soulsteads/soulsteads-agent-messaging/tree/v0.7.0) | [source](https://github.com/soulsteads/soulsteads-agent-messaging/tree/ad72543b10b751de97546dc7a0fd88c50ac462b7); private web, headless CLI and supported chat connectors; local workspace SQLite and native bindings/files. | UI-ACCEPT-33/34: named owner/member private/shared room, connector and backend/session turn scope. Controlled synthetic reply, never live-account claim. |
| [Skillstore v0.3.0](https://github.com/soulsteads/soulsteads-agent-skillstore/tree/v0.3.0) / [Rust beta](https://github.com/soulsteads/soulsteads-agent-skillstore/tree/rust-v0.2.0-beta.1) | [source](https://github.com/soulsteads/soulsteads-agent-skillstore/tree/d7f83c5b1ce7a54afb6b13469d55453d3ab1ffbc); registry UI/API/CLI/MCP and per-agent tracked library, immutable files and separate reviewer/writer authority. | UI-ACCEPT-38: private catalog/review/install/auth/audit tenant support; prove stable vs beta and actual native package parity separately. |
| [Forge v0.4.0](https://github.com/soulsteads/soulsteads-agent-forge/tree/v0.4.0) | [source](https://github.com/soulsteads/soulsteads-agent-forge/tree/f10fad150aef1a01b49a3ae4dde4721b686d5b33); dashboard + actor-token API/CLI/MCP, local admission and DBOS executor PG. | UI-ACCEPT-39/50: named human scope over actor workflows, schedules, approvals, plugins and receipts; current hybrid remains canonical until alternative proven. |
| [Manager v0.2.0](https://github.com/soulsteads/soulsteads-agent-manager/tree/v0.2.0) | [source](https://github.com/soulsteads/soulsteads-agent-manager/tree/bcfbaba8c3eed21721e676bce6bbe9f9dc8c7a11); released access-key console; current-source first-owner enrollment, fleet/node policy, activity/storage/Vault SQLite. | UI-ACCEPT-35/36/37: named user and machine scope; separate high-authority Vault phase with no privilege expansion. |
| [Router v0.4.0](https://github.com/soulsteads/soulsteads-model-router/tree/v0.4.0) | [source](https://github.com/soulsteads/soulsteads-model-router/tree/cacafd2832f7e3f8dcfc28d0d3183d1b639a7b41); operator dashboard and inference API use different credentials; singleton operator and scoped verifier SQLite. Current-source editor/first endpoint separate. | UI-ACCEPT-40: scoped human console, workload credential, route, quota/usage, audit, state and no fallback. |
| [Gateway v0.2.0](https://github.com/soulsteads/soulsteads-agent-gateway/tree/v0.2.0) | [source](https://github.com/soulsteads/soulsteads-agent-gateway/tree/55c682bebf94f1a68c326278af118e11cf6c89fa); trusted local operator/worker credentials, SQLite grants/audit, approved external effect/credential refs. | UI-ACCEPT-41: separate tenant authority, exact approval/receipt/revocation, local mock only; trust roots remain separate as needed. |
| [Home v0.4.0](https://github.com/soulsteads/soulsteads-agent-home/tree/v0.4.0) | [source](https://github.com/soulsteads/soulsteads-agent-home/tree/92fe69f84c0045f853dfc55868492442003203d9); Git manifest/private homes and native config/runtime files, local CLI, Linux Secret Service. | UI-ACCEPT-42: optional managed home catalog and sharing; no mandatory database, do not expose native credential store or private files. |
| [Harness v0.3.0](https://github.com/soulsteads/soulsteads-agent-harness/tree/v0.3.0) | [source](https://github.com/soulsteads/soulsteads-agent-harness/tree/f800aacbf3d3c95870bd0415aeedfb1adaf54bd9); local CLI/TUI, ACP where qualified, native private session journal and tool grants; not untrusted tenant sandbox. | UI-ACCEPT-43: managed worker/session scope, independent runtime and fenced receipts; maintain standalone. |
| [Computer v0.2.0](https://github.com/soulsteads/soulsteads-agent-computer/tree/v0.2.0) | [source](https://github.com/soulsteads/soulsteads-agent-computer/tree/6b183cbd950b662df1cec78a8162532ff918fc00); rootless Linux workspace CLI/MCP, optional local viewer and private receipts; Mac CLI not runtime host. | UI-ACCEPT-44: optional metadata and real separate rootless worker identities, never share engine socket or volumes across tenants. |
| [ACP v0.2.0](https://github.com/soulsteads/soulsteads-acp/tree/v0.2.0) | [source](https://github.com/soulsteads/soulsteads-acp/tree/6837a8aaf8b34f87523612d8c8cb2ef8de58b78e); trusted local Rust SDK stdio and separately configured authenticated network CLI. | UI-ACCEPT-45: explicit profile/executable/workspace grant and disconnect/permission boundaries. No mandatory DB. |
| [Chat Connector v0.2.0](https://github.com/soulsteads/soulsteads-chat-connector/tree/v0.2.0) | [source](https://github.com/soulsteads/soulsteads-chat-connector/tree/a10f3b70d9b36fb76d5abb0713f310c49cd614e7); source SDK and synthetic loopback fixtures; caller owns hosting/admission and approved actions. | UI-ACCEPT-46: installation and sender identity/receipts. No direct claims for hosted bot or account roles. |
| Website and Forge Plugins | Public website/docs discovery, separately qualified plugin execution under owning product actor policy. No standalone plugin release or user DB inferred. | UI-ACCEPT-47/50: accurately describe supported mode; host-granted plugin/version, no raw credentials/other product grant. |

## Personal and managed-assistant continuity

The personal first-success lane is UI-ACCEPT-52: an actual harmless task accepted in Messaging continues in Harness and records independent Workboard evidence/review when the browser closes. A sees one authorized completion result on return; Manager is optional, read-only status with actual stage/source/check time, not an execution dependency. Qualify team and PostgreSQL variants separately. Unknown delivery is never silently replayed.

UI-ACCEPT-53 qualifies the identity lifecycle: revoking an original principal with pending work, approval and notice stays effective after a distinct replacement is invited and the service restarts. A transferable workspace-owned schedule requires a new execution grant **and a separate recipient grant**. Completed effects stay committed; unresolved effects are reconciled rather than blindly replayed.

## Manager pilot phase plan (after shared identity/Store contract)

Do not implement additional runtime privilege paths ahead of Workboard and Messaging pilot qualification. The present Manager is a trusted console. In exact audited source [owner account](https://github.com/soulsteads/soulsteads-agent-manager/blob/bcfbaba8c3eed21721e676bce6bbe9f9dc8c7a11/src/owner.rs) stores a singleton owner record and process-local sessions; [web](https://github.com/soulsteads/soulsteads-agent-manager/blob/bcfbaba8c3eed21721e676bce6bbe9f9dc8c7a11/src/web.rs) uses global fleet/journal/storage/Vault and loopback; [machine enrollments](https://github.com/soulsteads/soulsteads-agent-manager/blob/bcfbaba8c3eed21721e676bce6bbe9f9dc8c7a11/src/enrollment.rs) coexist with host policy; [Vault](https://github.com/soulsteads/soulsteads-agent-manager/blob/bcfbaba8c3eed21721e676bce6bbe9f9dc8c7a11/src/vault/enabled.rs) has one wrapped identity and unlock authority. Published v0.2.0 does not have source-only account enrollment; always test actual tagged sign-in separately.

| Phase | Bounded candidate work | Acceptance and explicit non-goal |
|---|---|---|
| M0: baseline | Record existing private user installation, one-owner sign-in, native policy and current SQLite activity/storage/Vault path; verify actual binary and loopback service. | Existing single-owner behavior, no system-mode or broader setup permission inferred. Reuse UI-ACCEPT-01 and Manager product cases. |
| M1: identity + catalog only | Optional named human principals, workspace membership and stable machine/resource catalog IDs; first owner bootstrap, single-use invites, role revision and authorization for read-only inventory. SQLite out of box. | UI-ACCEPT-23/24/25/35/51 positive and negative read-only inventory. Host fleet and pinned node policy remain authoritative; no new machine enroll, install, action, root/sysservice or Vault grants. |
| M2: scoped metadata + receipts | Repository contract for workspace-scoped activity, storage history, operation request/readback and audit. Bind previews to principal/resource/revision; enforce reads/denials across browser and documented API. | UI-ACCEPT-26/27/36, exact existing authorized operation policy unchanged; no new capability or unbounded host executor. Separate migrations only after backup/restore rehearsal. |
| M3: supported PostgreSQL metadata | Explicit PG catalog/activity/storage adapter after SQLite contract passes. Preserve host state and existing node config: not a migration of Vault or native files. Dedicated runtime role/schema, controlled migrations and transaction parity. | UI-ACCEPT-28/29/30; correct connection failure and no blank fallback. Single-instance proof is not replicated writer/worker qualification. |
| M4: separately reviewed Vault and launch | Optional explicit workspace and user-scoped encrypted credential refs, distinct tenant key envelope/unlock authority, revision/expiry lease, audience-scoped launch handoff. | UI-ACCEPT-37/48 and actual host-policy refusal, independent review. No shared unlocked identity, root/shell access, arbitrary host key, secret export or inherited Manager superuser. No phase starts just because metadata exists. |

## Pass criteria

- Every new case is executable by the existing plan graph with explicit preflight, actual positive/negative evidence and a bounded cleanup path.
- The fixture set demonstrates two humans and independently scoped agent/machine identities, private and explicitly shared workspace resources, SQLite default and only qualified opt-in PostgreSQL, actual host boundaries and restart/recovery.
- Product matrix distinguishes exact release/source/preview, current trust limits and not-yet-implemented multiuser target; Manager phases do not expand Vault or host privilege.
- All preexisting cases/validators remain intact; test-plan validation is not a product test result.

## Fail criteria

- Membership, credentials, data, telemetry, receipt, background effect or runtime access can cross workspace without authorization; no positive control, unsupported feature silently passed, secret-bearing evidence or a product advertised as qualified without actual proof.
- Shared database role gives cross-product access, migration or connection failure silently creates a blank state, or DB namespace is presented as runtime isolation.
- Existing plan cases or safeguards removed, weakened, duplicated or incorrectly indexed.
