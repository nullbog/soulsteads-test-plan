---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-11: Remote access"
description: "Executable Soulsteads test case MGR-ONBOARD-11."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-11"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 111
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-10"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Authorized remote fixture owner and separate nonmember tester"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-11: Remote access

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-10](MGR-ONBOARD-10.md)

**User job:** Reach console from another computer safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Authorized remote fixture owner and separate nonmember tester

**Severity:** P0

### Preconditions / fixtures

- Two authorized test devices in disposable tailnet, actual Manager loopback console, valid product-supported private tunnel or exact HTTPS origin lane; no real tailnet changes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Verify local Manager login and loopback listener, note exact upstream URL/version
2. On second authorized device follow product-documented private SSH tunnel via tailnet where supported; record working local-browser mapped URL
3. If explicitly authorized and supported, qualify private Tailscale Serve HTTPS separately: actual certificate, correct origin, upstream loopback, product auth required
4. Open actual console from authorized phone or second laptop and sign in, check local server inventory not client localhost
5. With ordinary browser from non-tailnet fixture confirm private endpoint unavailable; disconnect/reconnect authorized device and check state


### Expected results

1. The local console requires login and its listener and version are recorded.
2. The approved tunnel reaches the intended upstream through the documented local browser URL.
3. If qualified, private HTTPS has the expected certificate, origin and loopback upstream and still requires authentication.
4. The second device sees the intended server inventory after normal sign-in.
5. The non-tailnet fixture cannot reach the private endpoint; reconnect retains authorized state.

### Negative / recovery cases

- Disconnect the approved private route and verify the console is unavailable on that route; restore it without publishing the listener.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Remote authorized device reaches correct instance and normal product login remains required
- Private HTTPS/TLS and tunnel lanes recorded independently; no public Funnel or open listener
- Network loss/recovery understandable, prior state retained

### Fail criteria

- Only same-host browser tested, incorrect remote localhost link, private service published, certificate exception, or wrong product sign-in
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Private endpoint origin redacted, client versions, actual remote and phone screenshot, local listener, outside-device ordinary access result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
