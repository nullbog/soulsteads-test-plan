---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-53: Revoked grants stay revoked across reinvitation and restart"
description: "Executable Soulsteads test case UI-ACCEPT-53."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-53"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 345
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["All products with named identity", "queued work", "approvals", "schedules", "notifications", "or delegated authority; Messaging", "Workboard", "Harness", "Forge", "Gateway and Manager coordination first."]
x-soulsteads-role: "Workspace owner A, original service/agent principal G1, newly invited distinct principal G2 (may have identical display name), independent recipient R, unrelated workspace owner B. G1 and G2 use separate credentials, immutable principal IDs, grant revisions and scoped audience."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-53: Revoked grants stay revoked across reinvitation and restart

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Remove an agent or delegated principal with outstanding work, then invite a replacement without accidentally restoring the removed principal's authority or sending old results to the wrong recipient.

**Products:** All products with named identity, queued work, approvals, schedules, notifications, or delegated authority; Messaging, Workboard, Harness, Forge, Gateway and Manager coordination first.

**Role:** Workspace owner A, original service/agent principal G1, newly invited distinct principal G2 (may have identical display name), independent recipient R, unrelated workspace owner B. G1 and G2 use separate credentials, immutable principal IDs, grant revisions and scoped audience.

**Human gate:** true (owner explicitly authorizes disposable membership lifecycle, controlled pending work and local mock effects/recipients; no real credentials, external effects or destructive production operations).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md). Record exact supported identity/grant, approval, schedule, notification, revocation and restart interfaces for the candidate; future unsupported paths stay blocked. Do not invent API or CLI flags.
- A owns synthetic workspace WA and B owns separate WB. G1 has narrow explicit execution and recipient/delivery grants for one mock task/schedule; one queued execution, one pending approval and one pending notification/receipt are held at documented controllable stage. Include one already committed harmless mock effect and its durable receipt. G2 will be a new immutable identity, not a reactivated G1 token. Recipient IDs are synthetic, independent of workspace membership.
- Record actual timestamps, exact principal IDs, credential audience, grant revision, approval/request/job/recipient/schedule and committed effect IDs (do not record token values); establish permitted G1 own-task positive control and B own-resource positive control before revocation. Use only controlled local fixtures.

### Steps

1. A revokes G1's membership/service credential/operation grants via the documented surface. While the held work, approval and notification are pending, attempt each ordinary documented use from G1's existing session/token/grant and its stale queued reference. Observe deny-before-new-dispatch, no unauthorized recipient delivery, and explicit handling of already in-flight or committed effects under the existing recovery contract.
2. Sign G2 in through a distinct invitation/credential; use the same display name if product permits. Before granting new scope, verify G2 can neither adopt G1's approval, task receipt, old scheduled execution, recipient/notification grant or pending effect nor access unrelated WB. Issue a fresh explicit G2 workspace and named-resource/execution grant; check G2's own permitted harmless positive operation succeeds, not a fallback to G1.
3. Restart only the disposable owning service/worker with preserved state. Retry G1's old credential, approval, queued reference and notification through supported interfaces (including browser cached tab, direct read, stream or callback where applicable). Re-read pending queue and durable state as A; confirm old revoked principal remains invalid, and G2's fresh exact scope persists without inheriting G1's pending disposition.
4. If A intentionally transfers a workspace-owned schedule or job, require an explicit new G2 execution grant and separately authorized recipient/delivery grant tied to target workspace, schedule revision and new execution identity. Show grant of execution alone cannot deliver to old recipient; show grant of recipient alone cannot execute. After both explicit grants, admit one new authorized occurrence/notification, inspect exact controlled effect/delivery counter, and verify no automatic replay of G1's earlier pending work or receipt.
5. Compare committed mock effect and receipt before/after revocation, reinvitation, restart and transfer. It remains unchanged; the system must not claim revocation undoes a completed effect. Review unknown outcome explicitly before any retry and verify B's own access works without seeing WA status/receipt.

### Expected results

1. G1’s old authority initiates no new dispatch, approval or recipient delivery; pending or committed effects retain their recorded disposition.
2. G2 has an independent principal and can perform only its freshly granted operation, with no inherited G1 or WB authority.
3. After restart the original authority is still denied on each supported surface and only the new G2 grant survives.
4. Execution-only and recipient-only grants each fail their complementary action; both together permit one genuinely new occurrence and delivery without replay.
5. The committed receipt and effect remain unchanged; uncertain outcomes are explicitly reconciled and B sees only its authorized result.

### Negative / recovery cases

- G1's old proof, session, grant, approval, request ID, recipient/notification ticket, worker callback and pending operation must not regain authority through reinvitation, display-name reuse, reconnect or restart. For restoration of a pre-revocation snapshot, run the separate Workboard SQLite target subcase UI-ACCEPT-30; an ordinary restart does not qualify that restore. A stale reference in G2's possession is not a new grant.
- Use only explicit mock effects/recipients and known synthetic foreign IDs. Test exact same-workspace valid new grant and unrelated own positive controls on the actual service. If a pending action cannot be safely cancelled or outcome is uncertain, record actual disposition and require authorized reconciliation; do not promise rollback.
- Repeat exact backend variants only where supported. Sending a completion requires recipient-specific authority even when new execution is allowed; authorizing a workspace schedule does not authorize arbitrary host/credential/provider access.

### Pass criteria

- Revocation prevents G1 from starting new work, making a decision or delivering a pending notice, including after G2 invitation and restart; revoked identity/grant/approval stays distinct from G2 by immutable ID and revision.
- Fresh G2 grant permits only its explicitly authorized operation and recipient/schedule scope; no inherited G1 acceptance, credentials, prior queued operation or foreign workspace access.
- Transfer, when supported, requires independent new execution and recipient permissions and creates one new admitted occurrence, with no silent replay or duplicate effect/delivery.
- Already committed effect/receipt remains intact and any unknown in-flight effect is accurately reconciled; B's unrelated resources/positive access remain unaffected.
- Observed positive and negative controls and actual authoritative post-restart outcomes exist for all applicable surfaces; unsupported lanes are blocked.

### Fail criteria

- G1 regains old authority after restart/reinvitation, G2 inherits old grant/approval/recipient implicitly, or same display name conflates IDs.
- Execution-only grant authorizes recipient delivery, recipient-only grant starts work, foreign status/receipt leaks, duplicate or unauthorized mock effect/delivery occurs, or committed effect is falsely described as undone.
- Any secret disclosure, invented success, bypass of host/credential boundary, unverified outcome treated as confirmed, or absent denial positive control.

### Blocked criteria

- Actual named-principal/grant-revocation, pending job/approval/notification control, supported handoff/restart, suitable local mock or exact platform/backend is unavailable. Record exact gap per product; do not infer qualification from schema or one interface.

### Evidence

- Principal G1/G2 IDs and identical-label control, grant/revision and invitation lifecycle, approved execution and recipient scope IDs, queued/approval/notification status, denied and fresh authorized operation readbacks, restart timestamps, exact schedule/occurrence/receipt IDs, mock effect and delivery counts, committed receipt digest and independent reviewer notes.
- Record exact build/backend/schema, fixture scope/owner consent, expected versus observed positive/negative outcomes, redacted evidence links. No credentials, real recipients, production records or raw secret screenshots.

### Cleanup

- Stop/dispose only approved fixture service/workers and synthetic principals; retain redacted receipt/unknown outcome evidence. Do not remove actual workspace membership, schedules, services or committed effects outside the test.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
