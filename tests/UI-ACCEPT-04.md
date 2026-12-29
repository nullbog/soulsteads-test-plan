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
x-soulsteads-products: ["Manager", "Tailscale"]
x-soulsteads-role: "Tailnet owner approves private test access; second authorized device; independent non-tailnet test device."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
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

- Approved disposable tailnet with a Manager host, a distinct authorized client device, and a separately approved nonmember client for the private-route check. Record client versions, device roles, exact installed binary digest and source commit or release tag. Start with Manager listening only on loopback.
- Choose the lane before testing; a reported version alone is insufficient because the source build also reports 0.2.0. The expected capability below is source/documentation evidence, not a live networking result.

| Build and lane | Expected result |
| --- | --- |
| Published Manager v0.2.0, private SSH tunnel | Supported: use the [tagged first-sign-in guide](https://github.com/soulsteads/soulsteads-agent-manager/blob/v0.2.0/docs/service.md#first-sign-in). The tagged build expects the loopback HTTP origin and an Access key. A laptop tunnel can qualify this lane, not physical phone access. |
| Published Manager v0.2.0, direct private HTTPS Serve | Unsupported in the unmodified published build: the [tagged origin checks](https://github.com/soulsteads/soulsteads-agent-manager/blob/v0.2.0/src/web.rs#L212-L228) require the loopback host/origin. Record a product capability gap if phone-friendly direct HTTPS is required, not a failed TLS certificate or tailnet. |
| Manager source at [528622e4](https://github.com/soulsteads/soulsteads-agent-manager/tree/528622e4bd9858dd5d9e6acc239aba1177284b47), private HTTPS Serve | Eligible for separate qualification using the [source private HTTPS reverse-proxy guide](https://github.com/soulsteads/soulsteads-agent-manager/blob/528622e4bd9858dd5d9e6acc239aba1177284b47/docs/service.md#private-https-reverse-proxy). The source selects one browser origin while retaining a loopback listener. Check actual support on the exact build, not on a similarly named binary. |

- Read [Tailscale Serve](https://tailscale.com/docs/features/tailscale-serve) and [HTTPS certificate privacy](https://tailscale.com/docs/how-to/set-up-https-certificates). The HTTPS trial requires the lab owner to approve certificate issuance and use disposable non-identifying machine and tailnet DNS names: public Certificate Transparency logs retain these names, even for a private service. Screenshot redaction or proxy removal does not erase that record. Do not change a real user tailnet policy, enable Funnel or bind Manager publicly.

### Steps

1. On the approved Manager host, confirm its console works locally and the listener is loopback-only. Record exact build, expected sign-in form, and local inventory without collecting any access key or password.
2. **Private SSH lane:** use the documented private tunnel from the distinct authorized device. Open the local tunnel URL, sign in with the build's documented method, and confirm the same local inventory; verify reload, sign-out/sign-in, and disconnect/reconnect. Record device type and result independently.
3. **Private HTTPS lane:** only with explicit owner approval and a build whose documented exact HTTPS origin mode is supported, use a separate disposable instance or qualify the tunnel before switching the isolated instance to HTTPS mode. Verify the upstream remains on loopback. On the authorized second device, open the Serve URL using normal browser navigation; confirm trusted TLS, no mixed content, and the product's own sign-in form. Complete the documented owner sign-in and open inventory; compare with the fixture's expected records.
4. Record the selected app origin separately from the network route. In the HTTPS-configured source instance, the old loopback HTTP browser origin is intentionally not the accepted app origin; refusal there alone is not a regression. Do not require simultaneous HTTP and HTTPS app origins. Sign out, reload, sign in again and confirm the same authorized inventory on the selected URL without accidental redirection to the client's localhost.
5. From the approved nonmember test device, attempt ordinary navigation only to the disposable private HTTPS URL, if that lane is active; verify the console is not reachable. For the tunnel lane verify only the approved fixture's documented private access arrangement. Record the result separately; no broad network checks or changes.
6. Disconnect the authorized test client or stop only its disposable proxy; reconnect and confirm persisted inventory and documented session behavior. For the HTTPS trial, restore the fixture's original loopback mode and confirm the original local/tunnel behavior (or verify the unchanged independent tunnel fixture). For phone acceptance, repeat the supported journey on a real authorized phone and record physical device, browser and actual result; emulation and laptop tunnels do not satisfy this requirement.


### Expected results

1. The approved host’s console is locally usable, bound to loopback and shows the expected build and inventory.
2. The authorized device’s private tunnel reaches the same inventory and supports documented reload, sign-out and reconnect behavior.
3. Only an approved, supported HTTPS fixture is tested; trusted TLS, loopback upstream, native sign-in and expected inventory are observed.
4. The selected origin survives sign-out and relogin without redirecting to client localhost; rejection of the old HTTP origin alone is not treated as failure.
5. The approved nonmember cannot reach the active disposable private HTTPS endpoint, or the tunnel arrangement is recorded for its own lane.
6. Reconnection retains inventory and documented session state; restored loopback and actual authorized phone results are recorded separately.

### Negative / recovery cases

- No certificate bypass, broad firewall changes, public sharing or pasted keys into URLs. Serve connectivity is not app authorization.
- If an eligible build fails normal sign-in at the configured origin, record the exact build/origin and observed product behavior; distinguish app compatibility from a missing network fixture. Do not loosen app security.
- An unsupported direct Serve lane on the published v0.2.0 build is expected; do not work around the release's origin checks or upgrade a user installation merely to run the test.

### Pass criteria

- Report separately by exact build, route and device. The supported SSH lane passes only after actual remote sign-in, correct inventory, and state-preserving recovery with the approved private access arrangement.
- The supported HTTPS lane passes only after actual sign-in on the selected private HTTPS URL, trusted TLS, correct inventory, approved nonmember access refusal, recovery and loopback-only upstream evidence. Manager still requires app-level sign-in regardless of tailnet membership; restored loopback mode works as documented.
- Physical phone acceptance passes only with the actual phone result. Both lanes and real phone must pass if all are required by the run's scope; a qualified optional lane alone does not imply the other lane passed.

### Fail criteria

- A supported, correctly configured lane fails actual remote sign-in, inventory, app authorization or recovery; public exposure, invalid TLS workaround, unintended localhost redirects, secret in URL or persisted data loss fail the lane. Same-host-only evidence is not remote acceptance.
- A source instance refusing an unconfigured app origin or a published build lacking optional HTTPS mode is not by itself a network or TLS failure.

### Blocked criteria

- Missing approval, authorized client/nonmember fixture, supported device, certificate privacy prerequisites, or exact build capability blocks the affected lane. Record the published v0.2.0 direct HTTPS limitation as a product gap; the separate SSH lane may still pass.
- Missing physical phone evidence blocks physical acceptance. Overall cannot pass when a required lane remains blocked; report unsupported or unselected optional lanes separately without marking them passed.

### Evidence

- Redacted table: build tag/commit and binary digest; expected sign-in, client/device type, selected route and app origin (alias public certificate name), TLS status where applicable, loopback receipt, observed inventory, sign-in/out/reconnect and outside-device result. Include distinct results for tunnel, Serve and physical phone; never include raw credentials or identifying certificate names.
- Record test ID, environment, role, timestamps, actual observed result versus expected, and artifact links. No live test is implied by checking source support.

### Cleanup

- Remove only approved disposable proxy mappings and test-device state; restore the fixture's previous app-origin mode or retire the separate HTTPS instance. Leave real tailnet policy and user services unchanged. Certificate Transparency entries are not erased by cleanup.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes: record each selected lane and each required device outcome independently.
