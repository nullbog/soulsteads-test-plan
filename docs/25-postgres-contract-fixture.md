---
type: "Test Plan Document"
title: "Disposable PostgreSQL tenancy contract fixture"
description: "Conformance for a possible shared PostgreSQL server with isolated product principals and explicitly scoped application workspaces."
tags: ["soulsteads", "test-plan", "database", "multiuser", "conformance"]
timestamp: "2026-12-26T22:11:07Z"
x-soulsteads-path: "docs/25-postgres-contract-fixture.md"
---

# Disposable PostgreSQL tenancy contract fixture

This is a **database conformance fixture only**, not a product implementation,
installer, live upgrade, or evidence that any Soulsteads product has shipped
multiuser or PostgreSQL support. SQLite remains the intended out-of-the-box
backend. Optional PostgreSQL must later pass the identical product-specific
business contract at installed service/CLI/UI entrypoints.

## What it proves

One fresh PostgreSQL cluster creates a synthetic database and two distinct
schemas. The server uses SCRAM password verification and listens only on
loopback inside a private network namespace. Each schema has a different,
non-owning and non-superuser runtime principal and
contains memberships and revisioned records with identical IDs in workspaces
A and B. The fixture explicitly applies workspace, principal, active grant and
generation conditions to reads and compare-and-swap updates. It verifies:

- Positive controls for each product and each workspace; cross-product schema
  read and write denial confirmed by PostgreSQL permission SQLSTATE `42501`.
- Application-scoped same-name isolation, unauthorized workspace writes affect
  no row, and runtime principals cannot modify membership or create objects.
- Concurrent conditional revision writes accept one successor; a rollback
  preserves the prior record. Revocation denies stale G1 read/write context
  and also denies G2 with a matching generation but inactive membership.
  Denied writes use the current revision so a revision mismatch cannot hide
  a missing membership check. The other workspace stays unchanged.
- Explicit same-principal re-enrollment advances the revoked generation rather
  than reviving the first granted context: G1 was active, G2 revoked, G3 freshly
  admitted. G1 and G2 reads and writes remain denied; fresh G3 performs one
  bounded new revision while B stays unchanged.
- Real cluster stop/start preserves exact ordered membership/record readback,
  revocation, and positive controls. `pg_dump` and `pg_restore` into a fresh
  second database preserve the same rows and schema read/write permissions.
  Both stages retry denied G1/G2 writes at the current revision and verify the
  exact snapshot again after the denial checks.
- The exact newly created cluster identity is checked on every startup.
  Shutdown is confirmed before the private fixture directory is removed.

The schema names have no connection to existing product schemas. The runtime
principal for a schema is trusted application authority; workspace predicates
are application checks, **not PostgreSQL row-level security or protection
against arbitrary SQL under a compromised product credential**. The fixed
queries consume only synthetic constants. A production app must derive scoped
identity from verified credentials and bind parameters rather than adopting
this fixture's fixed SQL construction. In a real service, tests must include
requests held during revocation, races at authorization/mutation boundaries,
credential custody, deny-by-default transport admission, and audit/receipt
consistency as appropriate. Restore here is a database-level drill within the
same disposable cluster, reusing synthetic role definitions, not full cluster
or cross-host disaster recovery. Loopback SCRAM is not production TLS proof.

## How to run

Use a disposable Linux host or workspace with Bubblewrap (`bwrap` on `PATH`)
and a trusted, matching PostgreSQL server/client toolchain. Run as a non-root
user. The script uses `bwrap --unshare-net --unshare-pid` before allocating a
cluster or binding a port. Its clients and server share a new loopback that
cannot reach host listeners. The workspace filesystem is still accessible;
this is network and process isolation, not a filesystem sandbox.

The script uses fixture-only passwords, a private temporary directory, and
isolated client environment settings. It accepts no DSN, existing data path,
or remote host. Missing Bubblewrap, blocked namespace creation or a blocked
listener makes the fixture **blocked**; there is no non-isolated fallback.
Do not supply real credentials or lower host security controls to run it.

```bash
python3 scripts/qualify-postgres-tenancy-contract.py \
  --bin-dir /path/to/trusted/postgresql/bin \
  --confirm-disposable-fixture
```

If testing a locally extracted distribution, a matching `--share-dir` can be
provided for `initdb`. The trusted tools must include `initdb`, `pg_ctl`,
`postgres`, `psql`, `pg_dump` and `pg_restore`. The script refuses a missing
explicit confirmation and does not accept any external DSN or existing cluster
directory. Errors do not print passwords or SQL error bodies; inspect only
your own private fixture diagnostics if shutdown cannot be confirmed.

## Observed qualification

Before private namespace enforcement was added, official Debian Trixie
packages verified through signed package indices were *extracted*, not installed
into the host. PostgreSQL 17.12 (`17.12-0+deb13u1`) initialized and ran as an
ordinary user without system service changes. Two consecutive runs of the
extended fixture each reported 69 PASS lines, including positive/negative scope checks,
revision compare-and-swap, rollback, explicit re-enrollment and refusal of old
pending authority, real restart, logical restore and
confirmed teardown; missing-confirmation and external-DSN negative CLI
controls also passed. No production database, user, product service, live
account or registry was contacted or changed. Record exact script hash,
PostgreSQL version, platform, exit status and the categorical PASS log for a
future run. Do not upload credentials or the private temporary cluster.

## Pass criteria

- The exact checked script starts only its disposable cluster inside a private
  network namespace and proves the expected local listener; both schemas have
  distinct constrained principals.
- Both authorized A/B controls and unauthorized scope/role controls behave as
  documented. Revocation/re-enrollment, old pending-context refusal, new-generation
  positive control, transaction collision, rollback, restart and restore
  produce expected values and the script confirms teardown.
- Repeated fresh execution is reproducible. Missing confirmation or any option
  attempting to select an external DSN is refused. No production access or host
  changes occur.

## Fail criteria

- Wrong or missing actual row, cross-schema access success, stale grant access,
  double revision successor, incorrect restore/readback or a failed required
  cleanup. Treat an unconfirmed process stop as an outstanding fixture blocker;
  do not delete a potentially running cluster directory.
- A claimed product or SQLite/PostgreSQL parity result based only on these
  synthetic database checks; product runtime, UI/CLI, role lifecycle and
  migration/backup tests are separate.

- [ ] Pass
- [ ] Fail
- [ ] Blocked
