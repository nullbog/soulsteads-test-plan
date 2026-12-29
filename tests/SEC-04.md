---
type: "Soulsteads Test Case"
title: "SEC-04: Revocation and offboarding"
description: "Executable Soulsteads test case SEC-04."
tags: ["soulsteads", "test-case", "security", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-04"
x-soulsteads-source: "journeys/13-security-and-abuse.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 70
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SEC-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Gateway"]
x-soulsteads-role: "Fixture administrator and departing worker"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-04: Revocation and offboarding

Source: [journeys/13-security-and-abuse.md](../journeys/13-security-and-abuse.md)

Depends on: [SEC-03](SEC-03.md)

**User job:** Remove human/agent access completely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Gateway

**Role:** Fixture administrator and departing worker

**Severity:** P0

### Preconditions / fixtures

- Disposable test workspace, test owner and second test identity, supported product-specific session/key issuance and offboarding; preserve one unaffected control identity.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record each supported product identity and existing session behavior; verify both authorized test identities can perform their harmless assigned jobs.
2. Use documented owner offboarding controls for the selected test identity only after explicit approval.
3. Verify visible removal/revocation receipt and clarify any separate session expiry or independent product credential lifecycle.
4. Using the ordinary login/use path, check the removed test identity no longer has access as specified for the selected product.
5. Confirm unaffected control identity still works and historical issue/run/decision evidence retains identity attribution without credentials.

### Expected results

1. Both identities can complete their own permitted operation, with separate records of the session lifetime for each product.
2. The owner confirmation names only the selected identity, scope and affected product. The control identity remains enrolled.
3. The receipt identifies the revoked access and its effective time. Independently managed sessions or keys have separately recorded outcomes.
4. At the documented enforcement point the removed identity cannot reopen the protected view or use the retired grant.
5. The control user still completes the original action. Older records retain attribution to the removed identity without exposing credentials.

### Negative / recovery cases

- After removing the worker, refresh the member list. An ordinary sign-in for that identity stays unavailable and unrelated active workers can still complete their assigned jobs.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Explicit revocation targets the correct identity and scope
- Official supported sign-in/use path respects documented revocation/session policy
- Unrelated identity and existing durable record remain intact

### Fail criteria

- Removed access remains available beyond documented behavior
- Wrong identity removed, historical audit lost, or unsupported cross-product revocation claimed universal
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/after role and record IDs, redacted revocation receipt, ordinary sign-in result and unaffected control result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
