---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-35: Multiuser \u2014 Manager named humans, machine identity and inventory visibility"
description: "Executable Soulsteads test case UI-ACCEPT-35."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-35"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 327
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-35: Multiuser — Manager named humans, machine identity and inventory visibility

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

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
