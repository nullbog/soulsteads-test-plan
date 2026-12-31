---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-30: Multiuser \u2014 Migration backup, restore and interrupted recovery"
description: "Executable Soulsteads test case UI-ACCEPT-30."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-30"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 322
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["All stateful products"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-30: Multiuser — Migration backup, restore and interrupted recovery

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Migration backup, restore and interrupted recovery without exposing or changing another user's resources.

**Products:** All stateful products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Disposable A/B data, known resource counts/digests, private media/path refs, separate operator/migrator identity. Only declared supported migrations; don't manually alter production DB.
- Primary observation surface: Actual supported migration/backup and restore interfaces; operator review. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Create consistent authorized backup by documented mechanism; record schema version and fixture digest (no secrets).
2. Restore to a new isolated target; compare A/B membership, objects and permissions, verify active runtime files/credentials restore only with separate authorized procedure.
3. Interrupt one disposable migration or backup at documented safe checkpoint; restart and observe incomplete state/refusal or resumable verification.
4. Try incompatible version or failed DB connection; verify no empty fallback, no cross-tenant export, prior backup unchanged; repeat query after supported recovery.

5. **Workboard SQLite restore subcase (target, not a current capability):** use a separate, authorized local fixture with a scoped viewer, a named passive recipient and an independent mock inbox outside the backup. Create one authorized Done event held pending delivery; take the board/account/outbox snapshot while that event and grant are pending, before revocation and before the recipient records a notice. On the original fixture, deliver that event once while authorized, record its independent receipt and deliberately leave its acknowledgement unconfirmed using a documented fixture control. Revoke the viewer and old delivery grant, then stop the original sender before restoring to a new isolated target with the same logical project/task identifiers. Observe through the supported fixture interface whether the pre-restore proof and pending grant remain invalid and the prior notice is not replayed. If delivery outcome cannot be established, it must be Held (or the documented equivalent requiring reconciliation), not guessed. Authenticate and authorize new grants explicitly; produce one genuinely new Done event and verify exactly one new passive notice and the intended scoped read. Run ordinary restart as a separate positive control; verify the unrelated workspace remains untouched. No real recipients, live ACP turns or tool calls.

### Expected results

1. The approved backup has a verified schema version and digest tied to its exact authorized fixture.
2. The isolated restore gives the recorded A/B rows, role grants and scopes; native credentials are not implicitly restored.
3. Recovery reports the interrupted operation accurately and either resumes with verification or refuses without changing unrelated state.
4. Unsupported schema or failed connection does not create a blank store or leak data; backup bytes match and the approved recovery restores the authorized result.
5. The old proof and pending grant remain invalid, the original notice is not replayed, and uncertainty produces Held or the documented equivalent. One newly authorized Done event produces one new receipt; ordinary restart passes independently and unrelated workspace state is unchanged.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Migration/restore preserves tenant, scope and durable receipts without restoring revoked live authority; unsupported/incompatible starts fail closed.
- In the Workboard SQLite target subcase, stable logical event identity and independent recipient receipts prevent replay, while old proofs and grants stay invalid after restoration. Unknown outcomes require reconciliation; newly authorized scoped read and one fresh event succeed exactly once, with no agent turn/tool call.
- Backup access is separately authorized; unshared credentials/files remain excluded or encrypted by design.
- Interrupted operation has explicit outcome and safe deterministic recovery without duplicate effects.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-tenant backup visibility, skipped migration version, silent blank state, unauthorized restore, or destructive retry.
- Restoring an old snapshot reactivates a revoked proof/grant, repeats a recorded notice, treats an uncertain outcome as confirmed, or wakes an agent; a restart result alone cannot qualify snapshot restore.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Backup/restore manifest, schema revisions, digest comparisons, redacted failure and readback. For the Workboard target, include snapshot boundary, original and restored logical identifiers, grant lifecycle, independent receipt/notice counts, held disposition, restart control and fresh allowed read/notice; distinguish fixture-only from actual product support.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
