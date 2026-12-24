---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-04: Tailscale private Manager access from another device"
description: "Executable Soulsteads test case UI-ACCEPT-04."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-04"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 218
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-severity: "P0"
---

# UI-ACCEPT-04: Tailscale private Manager access from another device

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Open the console from a phone or laptop on my private tailnet, with normal product sign-in.

**Products:** Manager, Tailscale

**Role:** Tailnet owner approves private test access; second authorized device; independent non-tailnet test device.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Two test devices in authorized disposable tailnet, Manager working on loopback; record client versions, device roles, DNS name and approved access policy.
- Prefer product-documented private SSH tunnel for baseline; explicitly authorized HTTPS Serve trial is a separate lane. Read [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) and [Manager private HTTPS reverse proxy guide](https://github.com/soulsteads/soulsteads-agent-manager/blob/main/docs/service.md#private-https-reverse-proxy). Do not change user tailnet policy, expose a public endpoint, enable Funnel, or bind Manager publicly.

### Steps

1. From host, confirm console works locally and listener is loopback-only. Record service address and build; do not capture access key.
2. From authorized second device, follow current product-supported private tunnel approach using test tailnet destination; browse printed local URL. Confirm actual sign-in and local inventory, not merely port reachability.
3. If authorized and supported, configure private HTTPS Serve for test instance through its documented exact browser-origin mode; keep upstream on loopback. Open the resulting private HTTPS URL from second device, confirm valid browser TLS, no mixed-content warning and product-level sign-in still required.
4. Sign in as owner, open Machines and reload; sign out and relogin. Compare with local lane: same real state, correct account and no accidental switch to client-local localhost.
5. From a tester device outside the authorized private network, check just the test URL using ordinary browser navigation; console does not load. If policy distinguishes authorized and unapproved test users, normal access refusal is expected.
6. Disconnect second test device from tailnet or stop only disposable proxy, observe actionable connection loss; reconnect and confirm same record/session policy. Capture actual mobile phone result separately.

### Negative / recovery cases

- No certificate bypass, broad firewall changes, public sharing or pasted keys into URLs. Serve connectivity is not app authorization.
- If browser origin/cookie/proxy compatibility fails with supported configuration, reproduce as product-specific compatibility failure; do not loosen app security.

### Pass criteria

- Approved second device opens console and authenticates; private route, valid TLS for HTTPS lane and exact origin are recorded; local listener unchanged.
- Unapproved/outside test device cannot reach private console; authorized user never gets automatic product login solely from tailnet membership.
- Disconnect and recovery preserve state; real phone proof is labeled physical device, desktop emulation separate.

### Fail criteria

- Only localhost from same host tested, public exposure, invalid TLS workaround, wrong host/origin redirects, secret in URL, auth skipped or network reconnect loses persisted data.

### Blocked criteria

- ['No authorized test tailnet/second device, HTTPS capability or product version support; private SSH can pass separately while Serve remains blocked.']

### Evidence

- ['Redacted tailnet client versions/status, private endpoint origin (alias/redact host), TLS status, host loopback receipt, screenshots before login/after login/on reconnect, ordinary outside-device result.']
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only test proxy mappings and test device state after approval; leave real tailnet policies and user services unchanged.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
