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

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
