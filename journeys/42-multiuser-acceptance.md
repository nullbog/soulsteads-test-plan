---
type: "Test Journey"
title: "Multiuser conformance and personal continuity"
description: "Exercise scoped access, storage parity and continuity with independently authorized disposable fixtures."
tags: ["soulsteads", "test-plan", "journeys", "multiuser"]
timestamp: "2026-12-26T22:00:00Z"
x-soulsteads-path: "journeys/42-multiuser-acceptance.md"
---

# Multiuser conformance and personal continuity

Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md). These acceptance cases describe target behavior. Do not equate a passing plan validator or synthetic fixture with installed product qualification.

## UI-ACCEPT-22: Multiuser — Standalone SQLite by default

**User job:** Standalone SQLite by default without exposing or changing another user's resources.

**Products:** Every stateful product (Forge exception)

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Fresh separate OS login/home, no PostgreSQL reachable or configured; use release or named source per product. For Forge use its documented PostgreSQL/hybrid lane only; for library/local-only product no new server dependency.
- Primary observation surface: Installer, documented service/CLI; browser sign-in where shipped. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Install via documented supported path; record configuration/state/binary path and actual backend selection.
2. Complete first authorized operation, restart, reopen the same resource via real documented UI/CLI; inspect service-owned state and filesystem mode.
3. Attempt a second product install under same private root; verify separate files and previous resource hashes unchanged.
4. Stop unavailable external DB; explicitly choose PostgreSQL only in a supported isolated lane, verify default SQLite instance unaffected.

### Expected results

1. The declared standalone product selects SQLite and creates only its own configuration and state paths; the applicable exception is recorded separately.
2. The same resource ID and content reopen after restart; recorded storage ownership and mode match the supported private setup.
3. The second install has distinct state files and the first resource digest is unchanged.
4. A missing PostgreSQL service does not affect an existing SQLite instance; a qualified opt-in reports the explicitly chosen backend.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Default instance works with no external DB and preserves its own state; roles and data persist across restart.
- Product files are separate and owner-private; standalone CLI/local library remains usable with no Manager dependency.
- Forge current hybrid and local-only exception recorded, not labelled failed merely for an intentional design exception.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Default requires hidden PostgreSQL/Manager, writes another product's file, silently chooses another backend, or creates empty data after error.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Backend/version startup evidence, file path/mode/hashes, actual service and first-operation result.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-23: Multiuser — Bootstrap, invite and independent login

**User job:** Bootstrap, invite and independent login without exposing or changing another user's resources.

**Products:** All products with human account surface; Manager, Workboard, Messaging first

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Separate A and B browser profiles, fresh workspace WA/WB, one owner bootstrap proof; B invited only by owner. Use current supported account workflow; if product has only access key/singleton owner mark target lane blocked until named account support.
- Primary observation surface: Two actual browser sessions; CLI-only account workflow if explicitly supported. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Complete private first-owner bootstrap with A; reload and sign in as A, inspect stable principal and initial workspace.
2. A invites B with the documented membership mechanism; B signs in in independent browser and creates/joins WB according to policy.
3. Open each user's own resource and shared membership view; record which workspace is selected and who is signed in.
4. Sign B out, verify A remains signed in; repeat bootstrap proof after use and confirm no new owner is created.

### Expected results

1. A can reload and sign in as the same stable principal in the initial workspace.
2. B redeems the scoped invite in a separate session and receives the recorded WB membership or ownership, not A’s identity.
3. Both own-resource reads resolve to the signed-in identity and selected workspace; the shared view exposes only the assigned membership.
4. Signing out B leaves A authenticated; used bootstrap cannot create another owner.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- A and B are separately authenticated; stable identities and membership are visible without sharing passwords or cookies.
- Single-use bootstrap cannot create a second first owner; independent login/logout observable.
- A and B have distinct own workspaces and explicit membership only.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Shared owner key is treated as two humans, second bootstrap works, credentials appear in evidence, logout affects wrong account.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Before/after independent browser profiles, principal IDs, invitation lifecycle, sanitized membership screen.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-24: Multiuser — Workspace switch, shared membership and private resources

**User job:** Workspace switch, shared membership and private resources without exposing or changing another user's resources.

**Products:** Every workspace-capable product

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A owns WA and B owns WB; B explicitly invited to WS (A-owned shared workspace) as reviewer/member. Same display names in WA/WB/WS, separate synthetic markers and IDs; private resource in WS visible only to A.
- Primary observation surface: Browser selectors plus direct documented resource read via API/CLI. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Create a same-name resource in WA and WB; A and B open their own via visible navigation.
2. Invite B into WS with narrow read/review grant; B sees only deliberately shared WS resources, not A-private WS resource or WA.
3. Switch B between WS and WB; reload, browser back, deep link and cached navigation; verify exact selected workspace and resource IDs.
4. Remove B from WS while open in separate browser; inspect view/readback after refresh and reconnect; verify A's resources remain intact.

### Expected results

1. WA and WB display equal labels but different resource IDs and each user opens only their own.
2. B can open the explicitly shared WS object and has no A-private or WA content in its view.
3. Back, reload, and deep links follow the effective workspace grant without substituting a same-name object.
4. After removal, B cannot read the WS object through refresh or reconnect; A’s original IDs and values remain intact.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Workspace role takes effect only in its namespace; same-name resource selection follows exact ID and approved workspace.
- Shared access is deliberate and revocable; private resource stays invisible even inside shared workspace.
- No stale data flashes or invalid default workspace after change.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Membership implicitly exposes another workspace/private resource, stale selection gives incorrect ID, or revocation deletes owner data.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Screenshots for both sessions; selected IDs and role matrix, before/after resource hashes and revocation observations.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-25: Multiuser — Deny cross-workspace reads, lists, filters and streams

**User job:** Deny cross-workspace reads, lists, filters and streams without exposing or changing another user's resources.

**Products:** All products with resource API/UI

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- For each resource type create paired synthetic markers A/B plus shared allowed resource. Fixture includes at least one valid response and a real denied request. Use approved disposable endpoints only; never enumerate real IDs.
- Primary observation surface: Actual supported UI plus authenticated service endpoints, MCP/CLI if exposed. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A lists/searches/filters/paginates own resources and opens allowed detail, export and live stream where supported; record positive control.
2. B searches for A marker, queries known exact A fixture ID through documented API and uses A deep link; try list/filter/pagination cursor from A only as authorized test fixture.
3. B requests supported export/attachment/stream, audit and status views for A fixture and compares denied result to own resource success; reconnect any live stream.
4. Repeat after switching to shared workspace and after B membership revocation; inspect response text/counts/cursors/suggestions and service diagnostics for other tenant markers.

### Expected results

1. A’s allowed search, page, detail, export and stream each return the same authorized fixture marker on supported surfaces.
2. B receives the documented denial or own-scope result without A’s marker, foreign ID metadata or usable A cursor.
3. On supported surfaces B can retrieve its own result but receives no A payload after denial or stream reconnect.
4. Switching and revocation reveal no foreign marker in response metadata, counts, cursors, hints or exposed diagnostics.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- All applicable direct, list, search, cursor, export, attachment and stream surfaces enforce same scope; no counts/metadata leakage.
- B's own positive control works; denial is not inferred from missing UI alone.
- Revoked token/session cannot fetch subsequent frames; any already-delivered content is not claimed undone.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-tenant marker, ID, count, file, cursor, log or stream event leaks; unauthenticated error reveals resource existence or denied test is misclassified.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Two authorized positive/negative response pairs per applicable surface, redacted UI/API/stream/status evidence and actual IDs (synthetic).
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-26: Multiuser — Role and resource mutation boundaries

**User job:** Role and resource mutation boundaries without exposing or changing another user's resources.

**Products:** Workspace-enabled products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A workspace owner, B member/read-only where supported; independent agent principal G with one explicitly scoped action; pair valid own and denied foreign edits. Model role names from actual product, not invented permissions.
- Primary observation surface: UI edit/approve controls and documented API/CLI/MCP writes. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Record exact product capabilities; A grants B only one resource read/review and G one mutation in WS.
2. B performs permitted action then attempts disallowed edit, deletion, invite/credential/config action and cross-workspace mutation using known synthetic IDs.
3. G performs its one approved action; attempt a distinct human-only operation in same workspace and a target in WB.
4. Read back durable state and audit actor/target/revision; change role from reviewer to read-only, confirm new attempts denied and no unauthorized changes occurred.

### Expected results

1. The stored grants identify only B’s named resource action and G’s single authorized mutation.
2. B’s allowed operation succeeds and each disallowed write leaves its target at the original revision.
3. Only G’s admitted operation changes state; human-only and WB operations record no effects.
4. Audit links the allowed change to its actual actor and revision; read-only downgrade prevents another write and retains the allowed state.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Only explicitly granted effects occur; browser disabled button is backed by server enforcement.
- Service and human actors remain distinct; denied attempts leave data unchanged.
- Audit records real principal, workspace, resource and decision without secrets.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- A client-provided workspace/role grants authority, unauthorized effect occurs, or audit misattributes agent as human.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Before/after object revision/digest and readbacks, UI control states, redacted authorized/denied service results.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-27: Multiuser — Session, service credential and membership revocation

**User job:** Session, service credential and membership revocation without exposing or changing another user's resources.

**Products:** Human sessions and workload tokens

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A/B separate human sessions, G agent token and M machine identity; WS grant revision, active controlled stream/job if supported. No real provider; if new sign-in/federation is not implemented classify separate lane blocked.
- Primary observation surface: Two browsers, local product API/CLI/MCP and optional federation. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Sign in twice as A in independent browsers; create G and B grants in WS, verify one legitimate read or operation each.
2. Revoke B membership, then G credential, from authorized owner; use already-open B page/token, G connection and fresh request; inspect stream or pending job behavior.
3. Rotate or revoke one scoped credential as documented; verify old token fails, new scoped token works, unrelated A and M identities remain valid.
4. Restart service; verify revocation persists, old sessions follow documented lifetime and cannot resurrect removed scope; inspect unknown in-flight outcome rather than replay.

### Expected results

1. Both A sessions work; B and G each complete their intended own-scope positive control.
2. Existing B and G access no longer starts new work or yields fresh scoped data after revocation; accepted in-flight work has a recorded disposition.
3. The old credential fails, its replacement succeeds only within its grant, and A and M still pass their own controls.
4. Restart preserves the revocation and documented session lifetime; an unknown effect is not replayed.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Revocation immediately blocks new actions and scoped reads; active effects handled under documented safe boundary.
- Credential rotation affects only intended principal; unrelated identities and resources remain available.
- Restart never restores revoked membership/token; completed effects not claimed reversible.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Revoked identity starts new work, another user's credential is invalidated, session/access key shared, or a revoked grant returns after restart.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Redacted session lifecycle, decision timestamps, before/after grant revisions, control results and state/receipt readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-28: Multiuser — PostgreSQL opt-in product roles and schema isolation

**User job:** PostgreSQL opt-in product roles and schema isolation without exposing or changing another user's resources.

**Products:** Products with qualified PostgreSQL backend; Forge current hybrid separately

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Disposable operator-owned PostgreSQL instance, two products supporting backend, distinct nonowner/nonsuperuser runtime roles and dedicated migration role; synthetic row fixtures. No production DB. No invented flag; configured secret reference through supported docs.
- Primary observation surface: Official documented config/CLI, DB admin fixture and actual app operation. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Initialize each product using documented explicit PostgreSQL path, qualified schema/version, runtime role and migration role; capture safe redacted configuration and server version.
2. Exercise real authorized product read/write on each product, inspect schema ownership/grants using admin fixture.
3. Using each runtime role, attempt only a harmless read of the other product's known synthetic table and unauthorized fixture schema create/write; expect denial with no mutation.
4. Break product A's DB connection or supply invalid schema in a disposable config; confirm startup/readiness fails, no fallback SQLite/blank data, B stays available; restore approved config and re-read data.

### Expected results

1. Each service reports the exact opt-in DB, schema and version with separate runtime/migration roles.
2. Real product reads and writes succeed for each role; the fixture admin records matching non-owner runtime grants.
3. Both runtime identities receive permission denial on the foreign schema and restricted object writes; no object or row changes.
4. Only A reports not ready; no fallback database appears, B stays usable, and A recovers its original data after restoring configuration.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Each product can access only own objects; common DB convenience does not grant cross-product permission.
- Runtime role cannot perform unauthorized schema/migration grants; secrets absent from configs/screens/logs.
- Connection failure refuses service or operation explicitly, no fallback or data loss.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Shared superuser/owner runtime credential, cross-schema read/write succeeds, hidden fallback, or unverified TLS accepted.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- DB server/version and sanitized role/grant report, support matrix, actual application results and state digests, denial codes.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-29: Multiuser — Backend equivalence, pooled scope and concurrent transactions

**User job:** Backend equivalence, pooled scope and concurrent transactions without exposing or changing another user's resources.

**Products:** Products supporting both SQLite and PostgreSQL; Workboard/Messaging first

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Equivalent synthetic fixture loaded separately via supported initialization in SQLite and PostgreSQL; A/B with independent memberships; one permitted contested revision/claim; barrier for two clients; no live workload.
- Primary observation surface: Real service/API and independent concurrent clients; no SQL mutation outside fixture. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Run the same authorized and denied CRUD/list/stream cases against both stores; normalize only generated IDs and timestamps.
2. Race two authorized same-resource claim/write/review operations at same revision using independent clients; record winner and loser and re-read exact state.
3. Interleave A/B requests over reused connection pool where supported; observe tenant scope on success, error and cancellation; repeat with both accounts same display names.
4. Restart each backend with preserved state, rerun conflict and denial, verify no double admission, stale lock or permission fallback.

### Expected results

1. The normalized authorized values and denied outcomes match per backend across all the exercised interfaces.
2. Exactly one client commits a successor at the contested revision; readback records one transition.
3. Pooled requests and error/cancellation responses remain tied to the authenticated fixture identity, including when names match.
4. After each backend restarts, stored state is unchanged and the repeated race and scope controls still yield one winner and no foreign access.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Same observable authorization, conflict and result contract across supported stores; exactly one winner when operation is exclusive.
- No cross-request workspace context survives pool reuse; inconsistent transaction state refuses work.
- Data and authorization survive restart, no duplicate irreversible effect.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Backend-specific authorization bypass, double claim/effect, pool scope leak, incomplete rollback or missing positive control.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Exact version, backend/schema, fixture seed, race barrier timestamps, transaction outcome and authoritative readback per backend.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-30: Multiuser — Migration backup, restore and interrupted recovery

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

## UI-ACCEPT-31: Multiuser — Distinct execution identities and filesystem boundary

**User job:** Distinct execution identities and filesystem boundary without exposing or changing another user's resources.

**Products:** Manager, Home, Harness, Computer, Messaging workers

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two approved local OS users or separately qualified isolated workers; distinct mounted roots, credential refs, harmless files with A/B markers. Same-UID lane explicitly reports trusted-local-only, not mutual tenant isolation.
- Primary observation surface: Actual separate OS user or isolated runtime fixture, scoped capability interface. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Register or launch separate A/B workers through documented path; attest actual OS identity/workspace mount/runtime and approved grants.
2. A agent reads its allowed marker via approved tool; B agent reads its own; test explicit shared single-file grant if supported.
3. Attempt only named denied foreign fixture path via normal supported capability, artifact read, job receipt and config export; inspect denial with no filesystem content returned.
4. Revoke shared grant, stop/restart only disposable worker, verify neither A/B files nor native session/credential refs become visible to the other.

### Expected results

1. A and B are bound to the intended distinct OS/runtime identities and private mounted workspaces.
2. Both workers retrieve only their authorized markers; a specifically shared marker is visible only through its named grant.
3. The supported denied operations return no foreign file, artifact, receipt or configuration contents.
4. Revocation survives worker restart and neither worker sees the other’s private files, sessions or credential references.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Actual worker identities and filesystem mounts enforce separation, not merely DB metadata checks.
- Same-UID mode labelled trusted local, not accepted as hostile tenant isolation.
- No access to another tenant's file, path metadata, credentials or engine socket; explicit shared artifact only.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- A cross-root capability succeeds, app claims DB alone isolates native tools, or sandbox is disabled to pass.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actor-to-OS/runtime mapping, mount/owner proof, own and denied fixture read outputs and unchanged hashes.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-32: Multiuser — Workboard workspace claims, evidence and independent reviewer

**User job:** Workboard workspace claims, evidence and independent reviewer without exposing or changing another user's resources.

**Products:** Agent Workboard

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- WA and WB each contain equal issue title, assigned worker/reviewer separately. Shared WS issue explicitly visible to B as reviewer. Exact product build supports workspace/agent scopes or future target blocked.
- Primary observation surface: Actual browser plus documented board CLI/API or MCP claim/review. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A sees WA issue; B sees WB issue; G claims only assigned WA issue; record lease/revision and real UI update.
2. G submits test-artifact/evidence receipt; independent B reviewer checks WS issue only, applies decision within grant; verify no self-review or foreign WA review.
3. Race claim or submit with two permitted clients using same revision; inspect exactly one accepted state transition and no duplicate activity.
4. Revoke worker/reviewer grant and attempt stale lease/receipt/action; restart then re-read own board state and event feed; negative foreign list/claim/review/export via supported API/MCP.

### Expected results

1. Each human sees their own board data and G claims only the assigned issue and exact revision.
2. The tracked receipt matches the artifact; the decision is from an independent, scoped reviewer and no unauthorized review is recorded.
3. The same-revision race records one accepted transition and no duplicate activity.
4. Revoked leases cannot submit after restart, own board and events remain readable, and foreign board actions remain denied.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Board's tenant, actor, lease, review and evidence boundaries survive across real UI/CLI; same issue IDs/title do not collide.
- Exclusive claim/revision winner is deterministic and independent reviewer required where policy configured.
- Revoked/torn claim cannot submit or close foreign issue; audit identifies actual actor.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-board evidence/claim/read leak, self-review accepted, stale lease writes, or duplicate closure.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Issue/lease/revision IDs, audit/event list, actual review outcome and persisted readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-33: Multiuser — Messaging private chats, explicit shared room and connector binding

**User job:** Messaging private chats, explicit shared room and connector binding without exposing or changing another user's resources.

**Products:** Agent Messaging

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A/B separately authenticated humans, own private conversations with same agent display name, WS shared room, two connector installation identities; scripted local backend/controlled chat app fixture, no real external account.
- Primary observation surface: Web workspace plus headless CLI and approved synthetic connector fixture. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A and B each send unique marker and receive genuine controlled local reply in own chats; record backend session binding, not just UI history.
2. Share a WS chat/room explicitly; send through authorized fixture accounts, verify shared thread behavior and other private chats remain private.
3. B attempts A chat/history/attachment/export/stream/cancel/resume and backend config from own session through documented UI/API; verify denied and no provider turn/delivery.
4. Restart test service; reopen each own conversation, check marker and binding, verify no old-turn replay; revoke G installation or member and inspect subsequent delivery/authorization.

### Expected results

1. Both own chat replies contain their intended marker and the reported session bindings are distinct.
2. Only the explicitly shared conversation is visible and usable by both allowed fixture accounts.
3. No private payload, config data, mutation, provider invocation or foreign delivery is observed for B’s denied requests.
4. Restart preserves each own chat and binding without replay; the revoked installation or member cannot deliver or receive new scoped work.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Private chats, explicitly shared rooms and allowed connector installation scope distinct, exact backend bindings do not collide.
- A/B own positive controls and shared room reply actual; denied requests create zero controlled turns or deliveries.
- Restart preserves own state, revoked identity cannot send/cancel/read foreign conversation.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Private history or files leak, default empty allowlist admits multiuser unknown sender, wrong session resumes, or denied operation dispatches.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Two browser screenshots, controlled turn/delivery counters, opaque chat/session identity, redacted service receipts and restart proof.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-34: Multiuser — Messaging cross-backend and queued turn authority

**User job:** Messaging cross-backend and queued turn authority without exposing or changing another user's resources.

**Products:** Agent Messaging

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Disposable workspace with two approved backend aliases A/B and distinct private markers; one authorized agent principal per workspace; delayed first reply fixture; actual supported switch/context mode only.
- Primary observation surface: Documented chat command/CLI/API plus controlled local provider fixtures. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Send one marker in WA and WB; keep same alias display labels; verify current effective model/backend and credentials reference.
2. Use supported backend selection by WA owner; show ordinary selection does not disclose another conversation or context without explicit authorized transfer.
3. Queue a harmless controlled turn, revoke sending principal mid-queue; attempt foreign cancel/retry/resume while own turn pending; compare provider call counters.
4. Restart only idle or controlled interrupted fixture; verify queued job's documented disposition, no duplicate reply/automatic context re-export; inspect exact saved binding.

### Expected results

1. Each turn goes to its expected private binding despite identical backend labels.
2. The authorized backend change records the selected route without disclosing or transferring unrelated conversation context.
3. The revoked queued operation and foreign controls start no unauthorized provider call; each pending result is accounted for.
4. The persisted binding and queue disposition match the documented recovery path, with no duplicate reply or context export.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Per-workspace backend config, turn queue, cancellation and context transfer scoped to actor and approved explicit rule.
- Denial or revocation prevents new dispatch; already in-flight effects reported truthfully.
- Resume/retry does not silently replay or substitute provider/model.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Another user's credentials/context transferred, cancel affects wrong turn, auto retry duplicates provider call, or hidden fallback.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Controlled backend request count, session and binding IDs, exact request/cancel result and redacted receipt.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-35: Multiuser — Manager named humans, machine identity and inventory visibility

**User job:** Manager named humans, machine identity and inventory visibility without exposing or changing another user's resources.

**Products:** Agent Manager

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A owns WA and enrolled machine M-A, B owns WB and M-B; each machine reports same resource display ID; an explicit shared read-only resource WS. Real disposable node identities with host-owned policy, no privilege expansion.
- Primary observation surface: Browser Machines/owner setup + documented node status CLI/API. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A and B sign into separate browsers; enroll only approved test machine via documented method, verify actual node identity and pinned policy/source.
2. Open Machines, storage/activity/status and search views for each owner; check same-name resources resolve correct immutable machine IDs.
3. B uses known A machine/resource deep link/lookup through documented API; attempt read and harmless authorized mock mutation under B's own role; confirm cross-machine denied and A remains unchanged.
4. Grant B read-only WS machine/resource; view shared inventory but refuse write; revoke B and observe list/detail/launch visibility removed, machine still enrolled and healthy.

### Expected results

1. Both sessions are independent and the enrolled test node matches the authorized identity and policy.
2. Each account’s inventory resolves its own immutable machine IDs without conflating equal labels.
3. B receives the documented denial for A’s fixture; A’s recorded machine state stays unchanged.
4. Shared read-only access works without write permission; after revocation, the entries disappear from B’s permitted views without changing machine health.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Machine principal independent of human; host-owned policy remains authoritative and same labels cannot collide.
- Only entitled machines/resources and scoped health/activity/receipts visible.
- Grant/revoke does not unenroll other tenant machines or bypass existing local node policy.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-machine details/action leak, implicit admin scope from console login, altered host policy, or stale revoked UI still reads.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Two human sessions, node identity/policy digest, machine resource IDs and status, allowed/denied operations, unchanged host config.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-36: Multiuser — Manager install and launch tickets bound to authorized actor

**User job:** Manager install and launch tickets bound to authorized actor without exposing or changing another user's resources.

**Products:** Agent Manager

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two owners, separate nodes/resources; use only supported benign test install/preview/launch action and tagged/source UI distinctions. Do not perform real installation or allow unrestricted host operation.
- Primary observation surface: Real browser Software/Setup/launch where qualified, disposable mock product/node. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A opens product preview on own node; inspect requested target, build, revision and approval boundary; B opens own matching display label.
2. Generate authorized fixture launch ticket or reviewed install preview, test B cannot see/redeem A ticket, confirm only owner and target with exact revision can use it.
3. Change target/config revision or revoke A's capability before confirmation; verify stale ticket/decision refused, no write starts; positive control fresh own authorized operation.
4. Read back actual fixture receipt/activity scoped to A; restart and re-fetch, ensure no replay and no cross-workspace receipt/history through UI/API.

### Expected results

1. Each preview binds the selected immutable node, candidate build and approval revision to its actual actor.
2. Only the authorized actor and target can see and redeem the exact ticket or preview.
3. Stale or revoked authorization starts no write; an independently authorized fresh preview works.
4. The scoped receipt survives restart for A only, with no replay or cross-workspace history.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Preview/approval/ticket bound to actual principal, workspace, machine, resource and revision; relevant permission rechecked at use.
- Host helper accepts only approved operation independent of app role; no arbitrary command or root.
- No replay/foreign receipt access, no implicit product SSO admin privileges.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign user redeems a launch ticket, stale approval triggers change, actual node operation exceeds policy, or receipts leak.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Preview ID/target/revision, redacted ticket status (not value), controlled node operation count and receipt, actual UI screenshot.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-37: Multiuser — Manager Vault and host policy non-regression

**User job:** Manager Vault and host policy non-regression without exposing or changing another user's resources.

**Products:** Agent Manager

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Current single-owner Vault lane is separate baseline; target multiuser Vault is blocked until independently scoped identity/envelopes/leases exist. Two synthetic Vault aliases with distinct tenant markers; separate pinned disposable machine policy; no real credentials.
- Primary observation surface: Existing documented Vault UI/CLI and node enforcement, synthetic secrets only. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A creates or unlocks its synthetic Vault under authorized procedure; B signs in independently and checks own credential metadata only, never requests plaintext output.
2. Attempt cross-owner alias list/search/metadata, launch binding and SSH lease using documented UI/API with fixture IDs; verify denial and zero remote operation.
3. Revoke grant/logout/lock A; verify leases expire/revoke as documented, B's own approved operation unaffected; do not infer rollback of completed actions.
4. Restore standalone fixture or compare before/after Vault DB ciphertext metadata, host policy/pins and cache/lease state; no password/secret in evidence.

### Expected results

1. A’s synthetic Vault is usable; B sees only its own approved metadata and no plaintext is returned.
2. Cross-owner metadata and launch requests are denied and the mock remote-effect counter stays unchanged.
3. Revocation, logout or lock expires the intended lease without changing B’s authorized result or claiming rollback.
4. Ciphertext metadata, policy pins and lease state match the expected fixture state with no secrets in the evidence.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Named multiuser identity does not unlock global Vault or grant machine/host operation; each credential access explicitly scoped.
- Vault secrets stay encrypted/private, no cross-tenant plaintext or metadata, stale lease cannot start new work.
- Existing trusted standalone Vault behavior remains supported without new host privilege.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- B sees A's Vault entries/lease/credential, app role bypasses host node policy, shared decrypted identity, or raw secret in evidence.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Masked UI, redacted record/lease ids and denial results, host policy digest, ciphertext/no-plaintext audit.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-38: Multiuser — Skillstore catalogs, proposal and reviewer tenancy

**User job:** Skillstore catalogs, proposal and reviewer tenancy without exposing or changing another user's resources.

**Products:** Agent Skillstore

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two private registries/workspaces and one shared approved catalog where supported; same skill name/version, distinct content hashes. Separate author and reviewer principals; synthetic harmless skill with no scripts.
- Primary observation surface: Browser registry, supported API/CLI/MCP and native install receipt. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A submits skill proposal to WA; B submits same name/version in WB; browse each catalog and inspect own proposal and diff.
2. B attempts WA review/download/install/audit via known fixture ID with no membership; compare positive own proposal operation; approve only explicitly shared reviewed skill in WS.
3. Verify author cannot self-approve where independent policy applies, stale review after revision changes denied; retrieve approved package and digest in authorized Home/agent library.
4. Revoke shared membership, retry download/install and inspect metadata/audit; restart registry and verify existing package access follows documented policy (installed file not magically revoked).

### Expected results

1. Each catalog lists only its own proposal and exact revision despite matching display identity.
2. Foreign operations fail while the corresponding own operation and explicitly granted shared review succeed.
3. Self-approval and stale approvals are refused; the retrieved authorized package matches the independently reviewed digest.
4. Revocation prevents new scoped download/install where declared, audit survives restart and existing installed bytes are not falsely described as revoked.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Proposal, catalog version, reviewer and artifact ownership kept by workspace; shared immutable package only when explicitly allowed.
- Review revision and independent identity enforced; denial produces no publication/install.
- Native install receipts and audit scoped; no false claim that revoke removes previously installed local files.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign skill content/diff/hash/receipt leaked, self-review bypass, unauthorized install, or payload substituted by same label.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Proposal/review IDs, content/digest, browser/API/MCP status, native install receipt and unchanged unauthorized roots.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-39: Multiuser — Forge workflow, schedule, approval and effect ownership

**User job:** Forge workflow, schedule, approval and effect ownership without exposing or changing another user's resources.

**Products:** Agent Forge

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Dedicated disposable Forge supported hybrid home/database, A/B actors with distinct capabilities, same schedule name across candidate tenant workspaces, harmless echo/fail and local mock effect (no external provider). Named multiuser target separately blocked until supported.
- Primary observation surface: Browser dashboard + documented CLI/API/MCP; current DBOS PostgreSQL hybrid. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A and B create own harmless workflow/schedule through documented interface, run and inspect actual run/steps/evidence, verify actor scope.
2. Authorize one mock approval step, use B's own capability to read/decide only intended resource; attempt A approval/run logs/schedule edit from B denied.
3. Interrupt one controlled executor or lose response after mock effect; restart using same home/database, read durable receipt and unknown state; do not replay effect blindly.
4. Revoke actor/grant then trigger own/foreign schedule or retry; compare controlled run/effect counts and observer visibility; distinguish missed schedule tick behavior.

### Expected results

1. Each workflow produces its own actor-bound run, steps and evidence without affecting the other workspace.
2. Only the bound approval may progress; foreign logs, decisions and schedule edits remain unavailable.
3. The same home reports the true durable receipt or unknown state after interruption, without an unapproved replay.
4. A revoked grant cannot start a new run, observer views remain scoped, and the scheduler records missed ticks separately from effects.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Workflow/schedule/run/approval/receipt scoped to actor/workspace, no cross-actor history or decisions.
- Recovery respects supported executor's single owner and effect receipt; at most one authorized mock effect.
- Current hybrid retained; SQLite-only executor never falsely qualified.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Unauthorized schedule/effect/approval, duplicate replay on restart, cross-tenant logs, or hybrid treated as SQLite-only.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Exact DBOS/DB/config version, run/occurrence IDs, approval/effect counts, restart and readback logs.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-40: Multiuser — Router console and inference credential separation

**User job:** Router console and inference credential separation without exposing or changing another user's resources.

**Products:** Model Router

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two named operators or future target blocked; independent A/B inference keys for same display alias, own controlled local model targets and explicit shared target; secret refs separate. Use qualified release vs source UI.
- Primary observation surface: Actual console and documented inference HTTP API with controlled backend. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A and B inspect own console aliases/usage/diagnostics; each calls permitted inference endpoint and receives distinctive controlled fixture reply.
2. Use B inference key to access A target/console and attempt A alias bypass through virtual/shadow route; verify denial/no alternate backend dispatch; A own request still succeeds.
3. Rotate/revoke B key, test stale request/session/affinity/usage and configured quota; verify A's key and quota unaffected, no provider fallback.
4. Restart service and inspect policy revision, revoked key behavior, safe diagnostics export and auth state; shadow preview remains nonmutating.

### Expected results

1. Each scoped request yields its own controlled response and matching console/usage scope.
2. The foreign request is refused before backend dispatch, while the authorized A control still runs.
3. The revoked key cannot continue any old scope; A’s quota and route remain unchanged with no fallback calls.
4. Restart preserves policy and revocation, exported diagnostics remain safe, and shadow preview writes no effect.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Human console and inference workload credentials distinct; alias/target grants and quota/affinity scoped.
- No alternative dispatch for shadow/denied target, no cross-workspace status/usage/diagnostic leakage.
- Revocation & restart preserve policy without stale key fallback.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Inference token logs into console, foreign route executes, usage/affinity leaks, or hidden model substitution.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual request/backend counters, redacted auth results, alias/policy IDs, console/usage screenshots and restart proof.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-41: Multiuser — Gateway scoped external-action approval and receipts

**User job:** Gateway scoped external-action approval and receipts without exposing or changing another user's resources.

**Products:** Agent Gateway

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two owner/workspace principals or future target blocked; distinct allowed fixture capability and target with synthetic credential refs; no real external service or write.
- Primary observation surface: Documented operator UI/CLI/API/MCP and local controlled mock destination. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A issues narrow worker grant to one harmless mock operation; verify G can request and approved A decision produces one receipt/effect.
2. B tries A operation, approval ID, receipt lookup and credential reference from own grant; confirm denial before mock call; B own positive mock control succeeds.
3. Revoke G or change target/revision before approved decision; replay approved request/receipt with B identity or stale grant; verify no second effect.
4. Simulate timeout after mock external effect; inspect durable receipt/unknown outcome before deciding recovery; restart and verify cross-user state/audit hidden.

### Expected results

1. One authorized worker request and exact A approval yield one mock effect and one matching receipt.
2. B is denied before the effect seam and its independently authorized positive control succeeds.
3. Revoked or stale approvals and foreign receipt reuse cause no additional mock effect.
4. Recovery preserves the recorded receipt or explicit unknown without replay; audit and effect records stay tenant-scoped after restart.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Capability, approval, credential reference, effect and receipt belong correct principal/workspace/target/revision.
- Denied/revoked/stale/replayed requests yield zero extra effect; uncertain outcome is not automatically retried.
- Gateway does not broaden credential custody or grant arbitrary external action.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign approval/read/execution accepted, credential revealed, duplicate mock mutation, or uncertainty called rollback.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Mock endpoint count, redacted approval and receipt IDs/revision, exact actor and audit output.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-42: Multiuser — Home private Git/profile, settings and credential bindings

**User job:** Home private Git/profile, settings and credential bindings without exposing or changing another user's resources.

**Products:** Agent Home

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two distinct OS users or qualified per-home workers A/B with same agent/profile name, separate private Git home roots and synthetic secret alias. Linux Secret Service only where supported; other platform capability separately blocked.
- Primary observation surface: Documented local CLI; optional managed catalog/remote UI future only. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Create both private Homes through documented CLI, inspect own manifest and Git history; make distinct harmless config change in each.
2. Plan/apply own settings update and inspect revision; attempt known foreign fixture Home/path via authorized managed interface where implemented, not arbitrary shell under owner's UID.
3. Test scoped credential alias resolution using synthetic values without exposing them; export own portable definition, verify credentials/native sessions excluded; attempt B access to A catalog/file alias.
4. Revoke explicit share and restart managed catalog or local profile launcher; verify private data/digests unchanged and no credential transfer across home or process.

### Expected results

1. Each private Home records its own identity, history and distinct configuration marker.
2. The authorized revision advances only its own Home; the documented managed interface denies the foreign fixture.
3. Export contains the authorized portable definition but no resolved secret or native session, and B cannot resolve A’s private alias.
4. After revoking the share and restarting, private paths and digests retain their expected values without credential transfer.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Local standalone remains CLI/no service; managed mode scopes profiles and settings to owner/workspace.
- Real worker identity and credential store boundaries respected; portable Git/export excludes secrets/native sessions.
- No cross-home access/read/plan/apply or alias/credential transfer through managed API.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Wrong Home mutated, unauthorized data in export, credential read under wrong actor, or identical UID treated as strong multi-tenant proof.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- OS identity/home paths (synthetic), manifest/Git revision, sanitized plan/apply and export hash, vault metadata not value.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-43: Multiuser — Harness run, session journal, evidence and worker fencing

**User job:** Harness run, session journal, evidence and worker fencing without exposing or changing another user's resources.

**Products:** Agent Harness

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two private runtime roots, distinct A/B worker OS identities, controlled local model and workspace, same human-readable session/task label. No real model credentials. Local standalone existing scoped CLI baseline distinct from managed multiuser target.
- Primary observation surface: Actual CLI/TUI/ACP where supported; optional managed control-plane target. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Run A and B independent harmless task, save own artifact and inspect exact session journal/evidence; verify correct working directory and provider fixture.
2. A delegates one scoped child/reviewer if qualified, B tries foreign session/watch/cancel/artifact/approval through managed and documented CLI/ACP route; verify no foreign output or model call.
3. Hold controlled pending task, revoke agent assignment or cancel; compare worker fence/receipt behavior and actual applied effects; another reviewer cannot act as original author.
4. Restart controlled worker, resume only exact own authorized session without duplicate effects; inspect unknown outcome before reexecution; shared artifact explicit and named.

### Expected results

1. Both journals identify the intended provider fixture, working directory, own artifact and distinct session.
2. Only the authorized child is admitted; B receives no foreign content and starts no foreign model call.
3. The authorization fence stops the pending effect where supported, and the independent reviewer cannot act as the original author.
4. Only the exact admitted session resumes after restart, with no duplicate effect or unapproved shared artifact.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Run/session/goal/approval/evidence access uses actual principal/workspace; native journals remain private to worker.
- Revocation and worker ownership prevent concurrent duplicate resume, wrong journal or tool grants.
- Standalone same-UID trust is explicitly not tenant sandbox.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-agent journal/evidence leak, foreign cancel or approval accepted, duplicated effect, or unsupported isolation advertised.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Exact runtime/profile/worker identity, controlled model counts, session/run/receipt IDs and artifact hash, before/after restart.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-44: Multiuser — Computer persistent volumes, artifact permissions and browser handoff

**User job:** Computer persistent volumes, artifact permissions and browser handoff without exposing or changing another user's resources.

**Products:** Agent Computer

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Separate qualified OS/rootless worker identities A/B, same display workspace name with own volumes/engine socket, synthetic files and offline browser report. Mac CLI alone not runtime; no public website or external action.
- Primary observation surface: Actual rootless Linux engine, documented CLI and stdio MCP, local viewer if supported. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Create and start own workspace on each worker, save unique artifact, observe own status and actual volume/container identity.
2. Grant A viewer browser and single artifact permissions; B tries A fixture file/receipt/status through managed path and own MCP, no exec grant; verify denial and own positive control.
3. Where viewer qualified, A takes control of same tab, B cannot reuse viewer credential/epoch or send input; revoke handoff and test stale control rejected.
4. Stop and restart each own workspace; confirm files survive and wrong-volume access denied; start one job with receipt and simulate disconnect; verify no duplicate job/effect on retry.

### Expected results

1. Each recorded workspace resolves to its own runtime/volume, status and unique file.
2. A’s approved viewer and artifact paths work independently of exec; B’s foreign receipt, file and status are denied.
3. A viewer transition works only at its current epoch and revoked control cannot send input.
4. Restart restores each original volume only; uncertain disconnect recovery uses the exact receipt and creates no duplicate job.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Actual guest/volume/engine isolation independent of database; same names and job IDs scoped.
- Browser/exec/artifact/receipt grants distinct; viewer takeover cannot cross users; receipts no replay.
- Mac/native preview limits explicit, no unsupported network/desktop claim.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-volume read/write, foreign viewer input, runtime socket exposed to tenant, duplicate job, or same-UID sharing called isolation.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual engine/UID, volume IDs, file hashes, viewer screenshot/action epoch redacted, job receipt and restart readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-45: Multiuser — ACP trusted client and remote profile separation

**User job:** ACP trusted client and remote profile separation without exposing or changing another user's resources.

**Products:** Soulsteads ACP

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two trusted local agent executables/profiles and independent workspace roots; optional authenticated network service only if documented for build. Default library local stdio, no mandatory metadata DB. Synthetic model response and no live provider.
- Primary observation surface: Rust SDK integration plus supported native CLI/stdio/network fixture. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Connect each supported local SDK/CLI fixture to intended trusted executable/workspace; verify protocol session and own marker.
2. In authenticated network lane, use A scoped credential/profile and B independently; attempt B opening A workspace/session/profile or permission request through documented API; verify refusal before native turn.
3. Disconnect during harmless pending turn; inspect uncertain result, ensure client does not replay automatically, independently test cancellation and scope where supported.
4. Revoke or close credential/profile through supported mechanism, reconnect and verify no foreign session state; retain local library behavior without Manager or DB.

### Expected results

1. The trusted client records its own executable/workspace, session and positive marker.
2. In the authenticated network lane, wrong-profile/workspace/session use is refused before a native turn.
3. Disconnect leaves a truthful uncertain or terminal disposition; no automatic replay is observed and supported cancel affects only the exact session.
4. Revoked credentials expose no foreign state on reconnect; the local SDK control remains available without a new service or DB.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Trusted executable/profile/workspace fixed by operator; no remote arbitrary filesystem or permission escalation.
- Default deny does not become tenant sandbox; network auth scoped and optional.
- Unknown disconnect outcome explicit, no automatic replay.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- B uses A profile/credentials/session, unauthorized permission granted, remote exposure without auth, or local client forced onto DB service.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual negotiation/client version, scoped response, controlled turn/cancel counts and redacted disconnected outcome.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-46: Multiuser — Chat Connector installation identity and provider fixture isolation

**User job:** Chat Connector installation identity and provider fixture isolation without exposing or changing another user's resources.

**Products:** Chat Connector

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two separate connector installation principals over documented synthetic fixture/approved controlled provider, same provider-room label but distinct installation IDs. Library has no standalone user/DB; hosting application owns tenant mapping.
- Primary observation surface: SDK fixture / actual embedding application, controlled local transport. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Start two approved fixture contexts with distinct installation identifiers; route distinct A/B messages and verify response events and acknowledgments scoped to origin.
2. Try a foreign installation's synthetic message callback/control/approval reference using ordinary fixture API under B identity; check no cross-installation dispatch or duplicate event.
3. Rotate/revoke B binding or disconnect B consumer; replay only explicit duplicate synthetic event to its own approved lane; verify dedup and no unauthorized action.
4. Restart hosting fixture with supported state and confirm A continues independently; no caller-supplied provider room alone establishes tenant membership.

### Expected results

1. Both acknowledgements and response events retain their own immutable installation identity.
2. The foreign fixture event causes no cross-installation dispatch or effect.
3. The revoked binding cannot act; the explicitly repeated authorized fixture event is recognized without a duplicate effect.
4. After restart A remains independently usable, and no membership is inferred merely from a provider room label.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Hosting application retains admission/identity/permissions; SDK does not imply account roles or DB support.
- Correct installation namespace and verified sender binding, no cross-message/control delivery; one consumer and no duplicate dispatch.
- Revocation/restart handled as actual supported behavior with unsupported provider lanes blocked.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign event/credential/control accepted, provider room string grants scope, fixture advertised as live hosted bot.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Provider/fixture version, installation IDs, controlled event counters and delivery receipts, redacted logs.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-47: Multiuser — Website, setup documentation and release truth

**User job:** Website, setup documentation and release truth without exposing or changing another user's resources.

**Products:** Website and all product entrypoints

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Current exact website build and corresponding published product assets plus optional source target, desktop/mobile browsers. RFC and proposed pilot code not shipped by themselves.
- Primary observation surface: Actual website and tagged guides + controlled default/opt-in setup. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Open main website and product docs; locate supported standalone and multiuser/storage setup paths for each product, including Forge/SDK exceptions.
2. Compare displayed account/SQLite/PostgreSQL claims with exact released artifact help, tagged guide, actual local positive control and source commit where preview.
3. Check user can distinguish local same-UID trust vs strong multi-tenant execution and explicit shared workspace, database role/schema and no hidden mandatory Manager.
4. On mobile and desktop follow the relevant setup step, inspect unsupported backend/version error or clearly marked target; verify no false recommendation to turn off authentication/TLS.

### Expected results

1. The site and linked setup docs identify each currently supported product/backend and clearly distinguish exceptions.
2. Every public setup claim matches tagged help and observed local behavior or is visibly marked as target/preview.
3. Instructions distinguish same-UID trust from isolated tenants and describe optional database and Manager prerequisites accurately.
4. Mobile and desktop users reach the documented outcome or an explicit unsupported result without weakening authentication.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Only qualified modes are labelled shipped; unsupported target and current single-owner mode visible before install.
- Standalone default SQLite/no server explained with Forge/local-only exceptions and optional PostgreSQL explicit.
- Docs/website point to matching version and user can identify appropriate setup/authority.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Claims true multiuser because DB exists, hides prereqs, confuses source/preview with release, or recommends bypass.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- URL and exact release/source provenance, desktop/mobile screenshots and actual help/setup outcome.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-48: Multiuser — Cross-product identity federation, independent service credentials

**User job:** Cross-product identity federation, independent service credentials without exposing or changing another user's resources.

**Products:** Optional Manager/identity-provider integration across participant products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Approved disposable identity provider or equivalent fixture and two independent product instances; A/B mapped by stable issuer+subject, same display names; independent product audiences/memberships. Not current mandatory architecture.
- Primary observation surface: Actual documented federation UI/protocol only when implemented; standalone controls. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A signs independently into two products via supported mapping; assign A/B different workspace roles; verify local standalone sign-in still works without Manager.
2. Use an A token/assertion intended for Product X at Product Y; use B display name equal to A; verify audience/subject and explicit linking rules refuse wrong identity.
3. Grant A access to shared resource in Y only; check X roles unchanged, then revoke A membership in Y and observe logout/reconnect behavior.
4. Restart one product or temporarily disconnect identity provider; observe explicit documented session/expiration policy, no automatic linking or silent admin fallback.

### Expected results

1. Independently mapped sign-in works for both products and preserves distinct roles and standalone login.
2. Wrong-audience assertion and equal-label B identity authenticate no unintended subject or tenant.
3. Only Y changes when the explicit grant is added or revoked, and Y’s reconnect follows its own scope.
4. Restart or unavailable identity service follows the documented session/expiry policy without linking or admin fallback.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Shared sign-in maps verified issuer/subject to local membership; no shared master cookie/bearer/password or implied admin role.
- Product-specific service credentials/audiences and revocation enforce scope independently.
- Standalone account setup remains available and no silent permissive fallback.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-product token accepted incorrectly, display name/email auto-links, revoked principal gains new access, or Manager becomes implicit superuser.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual issuer/audience configuration (redacted), principal IDs, browser/session responses and role readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-49: Multiuser — Multiuser readiness, backup and evidence gate

**User job:** Multiuser readiness, backup and evidence gate without exposing or changing another user's resources.

**Products:** Suite acceptance across all qualified products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** human

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Case-preflight receipts for two humans/two workspaces/shared membership/agent/machine, exact builds/backends and real runtime identity. Owner authorizes disposable migration/fault tests only.
- Primary observation surface: Independent real browser/CLI/API/MCP lanes and review of results. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Collect individual case results for applicable release and target/source lanes; for each product verify both positive and negative access evidence on actual public surface.
2. Review SQLite default and each explicitly supported PostgreSQL backend separately, including per-product roles/schema, restart/concurrency/revocation and backup/restore.
3. Review cross-file/credential/native execution isolation for real separate workers; treat same-UID fixtures as trusted-local only. Reject secret-containing evidence and unresolved unknown effects.
4. Independent reviewer reconciles per-product UI/CLI/MCP/API/background evidence, blocked lanes and actual supported release matrix; approve only exact build/platform/role/backend tested.

### Expected results

1. The evidence set has per-product build and lane receipts for each exercised positive and negative surface.
2. Each supported backend has distinct role, recovery, concurrency and revocation results, with unqualified backends marked blocked.
3. Worker isolation is backed by actual runtime identity and boundary evidence; same-UID results, secret-containing artifacts and unknown effects do not certify isolation.
4. The reviewer’s decision names only exact build/platform/role/backend combinations whose receipts support the claim.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- All claimed multiuser paths have actual observed allowed and denied results; unsupported target lanes explicitly blocked.
- No database-only proof substituted for runtime/file isolation; no merge/release claim from synthetic plan validation.
- Independent reviewer signs exact artifact/role/backend evidence with zero unmitigated tenant/credential leaks.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Any cross-tenant security failure, unknown actor/effect, fake result, hidden blocked lane, or unqualified shipped claim.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Case receipts, fixture identities, schema/backend and build matrix, redacted evidence links, independent reviewer decision.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-50: Multiuser — Forge Plugins inherit job and workspace grants

**User job:** Forge Plugins inherit job and workspace grants without exposing or changing another user's resources.

**Products:** Forge Plugins and Agent Forge

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two fixture actors/workspaces with same plugin name, one approved immutable plugin/version and explicit host-grant scope. Use only a benign local mock plugin and no production credentials; if framework cannot support per-workspace plugin admission, target lane blocked.
- Primary observation surface: Actual supported installed plugin through local fixture host, no third-party provider. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Install or enable approved fixture plugin in WA only using documented owner procedure; verify A's qualified job can call it with intended scope.
2. B views own plugin catalog and tries WA plugin/version/action through own worker grant, then runs an own allowed benign action; inspect actual plugin invocation counters.
3. Change grant/config version or revoke A's plugin permission while a controlled job is queued; verify execution rechecks permission without granting raw credentials or host commands.
4. Restart host with preserved plugin/receipt state; confirm no cross-workspace plugin output/receipt and no duplicate uncertain action.

### Expected results

1. Only the authorized WA fixture job invokes the pinned plugin release under the expected grant.
2. B’s own control increments its counter; foreign plugin execution increments none.
3. Queued work rechecks the changed grant or version before invocation; no raw credentials or host command privilege is added.
4. Restart preserves authorized receipts and neither leaks output nor duplicates uncertain effects.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Plugin inherits owning product actor/workspace/operation grant, version bound to admission.
- Denied or revoked plugin calls cause zero invocation, and plugin cannot receive broad shared database or host-secret authority.
- Existing explicitly approved standalone plugin path remains intact; no mandatory DB for a plugin library.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign plugin call/output, arbitrary host command or database credential exposed, stale grant executes, or uncertain effect replayed.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Approved plugin version/digest, controlled invocation count, actor/job/receipt and redacted host logs.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-51: Multiuser — Invitation expiry, duplicate redemption and last-owner safeguards

**User job:** Invitation expiry, duplicate redemption and last-owner safeguards without exposing or changing another user's resources.

**Products:** All named-account workspace products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A owns the fresh invitation target WA; B starts without membership. Use separate fresh targets with no recipient membership for the expired, revoked and wrong-role controls. Use only documented membership operations and two independent fixture clients.
- Primary observation surface: Actual human membership administration UI and supported service endpoints. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A creates an unused invitation for B with explicit scope and expiration. Record its grant and audit baseline without retaining the proof in evidence.
2. From two independent fixture clients for B, concurrently redeem the same unused invitation; read grants and audit as A. On independent fixtures, try an expired invite, a revoked invite and redemption for a role different from the invitation grant using the supported membership interface. Read membership and audit after each control.
3. Attempt to remove or demote the final owner in WA, including concurrent authorized owner-role changes in a fixture with two owners; observe one consistent allowed outcome or refusal.
4. Restart and inspect membership list/audit, test B's correct login and forbidden scope; keep owner recovery documented without leaking proof.

### Expected results

1. The unused invitation is scoped to the intended workspace, role and expiration.
2. Exactly one concurrent redemption yields one membership and audit grant. Expired and revoked invitations grant nothing. The wrong-role control produces no unauthorized role, extra membership or extra grant. If the documented interface redeems the invited role instead, verify only that exact role and one corresponding grant.
3. The final owner remains; concurrent owner-role transitions do not leave the workspace ownerless.
4. Restart preserves the admitted membership and audit, B authenticates only within its grant, and no invitation proof is exposed.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Invitation bound to intended workspace/role/recipient and expiry, single-use even across racing acceptance.
- Last-owner rule protects recoverability under concurrent membership changes, no lost owner or implicit privilege promotion.
- Revoked/expired invites and memberships stay invalid after restart.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Expired or reused proof grants membership, unauthorized role promoted, workspace loses its last owner, or invite secrets leak.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Invite lifecycle status not token, member/role revision and race outcome, two UI sessions and audit readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-52: Personal assistant continues a task after the browser closes

**User job:** Ask for a harmless task from personal Messaging, close the browser, and come back to independently reviewed evidence and one completion result without needing a database server or a Manager console.

**Products:** Agent Messaging, Agent Harness, Agent Workboard; optional Agent Manager.

**Role:** Personal owner A, its explicitly assigned worker G-A, and an independent reviewer R-A scoped to the same approved workspace. Keep owner B with a separate workspace as a negative control; B does not receive results or monitor A's work.

**Human gate:** true (approve the exact disposable task, worker/model and optional local notification fixture; no real provider credentials, external publication, or unsolicited message).

**Automation class:** journey

**Severity:** P0

**Variants:** personal-sqlite, team-sqlite, team-postgresql

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md). Record exact installed Messaging, Harness, Workboard and optional Manager build/version, actual documented supported integration, worker identity, workspace/task IDs, expected artifact and independent evidence acceptance criteria. Fresh supported personal setup uses separate, private product SQLite state wherever supported, no external DB configured, no Manager prerequisite. Harness keeps its native files/journals under its approved worker; do not invent automatic integration or durable features that are not implemented.
- Use a controlled local model/harmless task fixture (e.g. generate and validate a short synthetic report), one scoped local work item and a separate reviewer. Reserve one approved local completion notice/delivery counter; use a controlled destination, not an actual chat recipient or real outbound service. Keep B's unrelated task and marker in a separate fixture workspace.
- Primary observation: real Messaging browser, actual worker/Harness task and Workboard evidence/review UI or documented service/CLI, optional Manager read-only status. Mark each unsupported routing, durable background, review or notification surface blocked until qualified. A single prompt transcript is not proof of the cross-product journey.

### Steps

1. Start a disposable fixture for the selected documented variant. For `personal-sqlite` verify default private SQLite and no required Manager or remote DB. For `team-sqlite` verify scoped team membership and SQLite. For `team-postgresql` verify team membership and the explicitly configured PostgreSQL server, product role and schema without SQLite fallback. A signs into Messaging, submits one bounded synthetic task and reads back the admitted Harness run and Workboard item/assignee.
2. Close only A's browser tab/session (not the backend or browser process hosting the test service). Observe the actual Harness worker continues and produces the expected artifact and journal/receipt. Verify the Workboard worker posts the task's evidence against the same issue/revision; count one actual artifact/effect, not a promised result.
3. An independent authorized reviewer checks the artifact and records only the intended completion decision. A signs in again from a clean browser, opens the same saved conversation/task, and follows the evidence link to its exact reviewed Workboard submission and artifact. If notifications are supported, verify the expected result and recipient in a successful local delivery, and exercise ambiguous delivery separately. Record unsupported delivery as blocked, not as a successful notification.
4. Separately, if Manager reports this feature on the tested build, open its authorized view as A and check actual run stage, authoritative status source and last-check timestamp, without treating Manager as execution owner or a dependency. Try B's authorized own status and then known A task/evidence/notification fixture IDs as B, including supported direct read/stream surfaces; verify denial and no foreign content or notification.
5. Restart the disposable service at the documented safe checkpoint and reopen the exact task. Inspect Workboard receipt, Harness state and notification evidence; unknown delivery must not silently replay or resend. Execute and check each variant with its own fixture, task/run IDs and matching lane. A combined summary groups those independent records under a common test-campaign ID (`scope.run_id`) and consistent build baseline; it does not share or reuse any product run ID. Report different builds separately.

### Expected results

1. The accepted task is tied to the exact Harness and Workboard IDs and assignee. Personal SQLite uses no required Manager or remote database; team SQLite preserves the team scope in SQLite; team PostgreSQL uses its explicitly selected role and schema without fallback.
2. The actual browser closes before completion, and the same run produces one artifact and one Workboard evidence submission for the recorded issue revision.
3. An independent reviewer records the exact decision and the returning owner sees one matching scoped result. Its evidence link opens the independently reviewed Workboard submission and matching artifact for the same admitted run; a broken or mismatched link fails. A supported delivery positive control produces exactly one notice and receipt for the expected recipient and result. An independent ambiguous control remains explicitly unknown without a silent resend.
4. Optional Manager status reports source/stage/check time without becoming an execution dependency; B’s own control succeeds and A’s scoped data stays hidden.
5. The recovered run, receipt and committed effect are unchanged; ambiguous delivery is not automatically retried and each deployment scope produces a separate run record.

### Negative / recovery cases

- User closure must not cancel valid delegated work or create a second run when returning; if a supported operation explicitly requires continued user interaction, mark the autonomous target lane blocked, not a pass.
- Wrong workspace/agent or revoked grant must not send a completion, leak evidence or authorize an unrelated action. A timeout or missing response alone is not proof of denial. Do not replay a potentially delivered message simply because its acknowledgment was lost; inspect actual delivery counter and durable outcome.
- Do not start a real connector, expose a local listener, weaken client/host/model permissions or invent an automatic review/notification path to pass the case.

### Pass criteria

- Fresh personal path works with qualified default SQLite products and no required Manager or external database server; actual A task is admitted once and continues after browser closure.
- Workboard issue, Harness run and produced artifact are corresponding authoritative records; independently authorized reviewer observes actual evidence and records one exact outcome.
- A reconnects to the same task/result. A supported delivery positive control yields exactly one authorized notice and receipt; an independent ambiguous delivery stays unknown without silent replay. B cannot read or receive foreign task, evidence or notification.
- Optional Manager status matches actual run stage, source and check timestamp, distinguishes stale/unavailable, and is not required for task continuation. Team/PG and remote/device lanes only count if independently executed and qualified.
- Actual positive and negative observations must belong to this exact build/roles/fixture/backend; blocked support is not a pass.

### Fail criteria

- Browser closure silently cancels/duplicates work, artifact or reviewer result is fabricated, wrong issue/result or foreign recipient receives evidence, or unknown delivery is retried silently.
- Hidden required PostgreSQL/Manager, claimed team/PG or status support without corresponding actual proof, or stale/inaccurate progress presented as current.
- Any real unintended effect, secret disclosure, foreign data or unsupported authority expansion.

### Blocked criteria

- An actual supported product, backend, durable continuation path, independent reviewer, authorized notification fixture or cross-product integration is not yet available. Record each missing surface and exact release/source/OS/backend, and keep separately testable baseline lanes running.

### Evidence

- Exact installed artifacts/builds and backend/schema, task/work item/run/grant IDs, initial and reopened browser state/screenshots, worker process/receipt and actual artifact digest, Workboard evidence and reviewer readback, controlled notification recipient/counter/status, optional Manager stage and check timestamp, B's denied access/own positive control, restart and no duplicate count.
- Record timestamped expected versus observed results and independent readback; include only sanitized fixture markers and evidence links, never real credentials, recipient details or private transcripts.

### Cleanup

- Stop/dispose only approved test instances, workers, credentials and fixture state after preserving redacted evidence. Keep unknown delivery/effect records for reconciliation; no real external recipient or production work is modified.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-53: Revoked grants stay revoked across reinvitation and restart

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
