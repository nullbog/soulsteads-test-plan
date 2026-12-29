---
type: "Soulsteads Test Case"
title: "CONTRACT-06: Harness MCP/A2A/ACP contract"
description: "Executable Soulsteads test case CONTRACT-06."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-06"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 161
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CONTRACT-05"]
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Harness", "ACP"]
x-soulsteads-role: "Harness operator and assigned local A2A peer using a disposable workspace"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-06: Harness MCP/A2A/ACP contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-05](CONTRACT-05.md)

**User job:** Compose agents

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Harness, ACP

**Role:** Harness operator and assigned local A2A peer using a disposable workspace

**Severity:** P0

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Connect only documented local fixture MCP tools and inspect exposed capabilities.
2. Delegate a harmless local fixture task to an assigned A2A test peer through supported route and verify actual result.
3. Use supported ACP fixture session for a bounded ordinary exchange; record exact session and result.
4. Use normal supported owner tool revocation after explicit fixture approval; check displayed capabilities and retained prior evidence.

### Expected results

1. Harness lists only the documented fixture MCP tool capabilities admitted by the selected profile.
2. The assigned A2A fixture peer returns the expected benign result through a traceable task or result identity.
3. The ACP exchange yields the expected bounded response associated with its actual session ID.
4. The documented revocation is reflected in the exposed capability list, and prior recorded evidence remains readable.

### Negative / recovery cases

- Use the documented owner revocation for one previously allowed fixture MCP tool. A fresh capability check omits that grant, and the earlier authorized result remains readable in the correct session.
- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Scoped tools/revocation

### Fail criteria

- Privilege leak

### Blocked criteria

- Block missing documented supported interface, local peer/fixture dependency, session or approval for any fixture grant; a tool-list/capability display is not completion evidence.

### Evidence

- Transport/version, fixture peer/session IDs, scoped capability summary, benign returned artifact/receipt, ordinary revocation status and per-interface result.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close local ACP/MCP/A2A sessions, revoke disposable fixture grants through supported workflow, stop local peers and retain redacted receipts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
