---
type: "Test Journey"
title: "UI-first installation, private access and complete onboarding"
description: "User-observable acceptance lanes for published installs, Tailscale, Manager-led setup and real product jobs."
tags: ["soulsteads", "test-plan", "journeys", "ui", "onboarding", "tailscale"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-path: "journeys/29-ui-first-acceptance.md"
---

# UI-first installation, private access and complete onboarding

Run this acceptance lane against actual products, first as a new user of **published** packages, then as a separate exact source/candidate lane. This is not a claim that all desired Manager-led setup ships today. The current published Manager v0.2.0 access-key/Setup flow and newer source owner-enrollment/Software features can share the same version string: record build SHA or asset digest as well as version. Follow each product’s documented path and record missing desired features as failures against the target, even if a manual fallback can complete the released baseline.

## Run order and evidence

1. Clean-machine discovery, curl installation and failure/upgrade lane (01–02).
2. Owner identity and private connectivity (03–05): local, authorized private tunnel, actual private HTTPS proxy/Tailscale Serve, and physical phone are separate observations. No public Funnel, broad access changes, insecure certificate exceptions, or credential sharing. Missing authorization is blocked, never an instruction to configure the user's real network.
3. Manager machine/profile, product installation and guided setup (06–08); distinguish discovered, staged, installed, configured, running, authenticated and first useful operation.
4. Actual app/product jobs (09–16), non-web interfaces (17); run independent fixtures separately rather than requiring all products for a single product pass.
5. Complete reviewed team job (18); accessibility/mobile/human comprehension (19–20), and autonomous completion (21). Record each lane separately. Use only benign fixture data. Required release-gate blocked cases prevent a full acceptance pass.

Use explicit observation after each step, a unique fixture identifier, positive and failure/recovery evidence, and an independent reviewer. Record missing capabilities, wrong links and manual CLI escapes as usability findings. A screenshot is useful only when paired with actual run state and provenance; markup, mock, terminal output, or simulated chat cannot replace real end-user UI/client evidence. No automated execution may skip human gates. See [the existing quality standard](../docs/22-detailed-test-quality-standard.md), [known failures](../docs/06-known-failures-2026-12-24.md), and [release gate](../checklists/release-gate.md).

### Published curl-entrypoint inventory (verify current README before running)

The plain line is the desired **interactive** entrypoint. Test the exact public README command on the recorded release baseline, including its existing failure guard if shown. For every URL below test a completed, verified download and visible success receipt; automation must stage a completed download before running it, never use a bare pipeline exit code as success. Links below are public installer sources, not permission to execute on a real host. For a service, verify its actual endpoint and credentials after installation. For CLI-only software, verify an actual first command before claiming first use.

| Product | Public installer URL/path | Outcome to verify, not assume |
|---|---|---|
| Manager | [install.sh](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-manager/main/install.sh) / [CLI installer](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-manager/main/scripts/install-release.sh) | Service + local console vs CLI only; exact installed release, first login and local resource |
| Messaging | [install.sh](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-messaging/main/install.sh) | Private Workspace setup; x86-64 Linux automatic install, compatible backend must be independently available |
| Workboard | [Installer](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-workboard/main/install.sh) (press Enter for a user service or choose **n** to run in the foreground) | CLI only vs Linux user service/foreground; actual board, key and first issue |
| Harness | [release CLI](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-harness/main/scripts/install-release.sh) | Real CLI/TUI, endpoint and first harmless reply; no assumed dashboard |
| Model Router | [release CLI](https://raw.githubusercontent.com/soulsteads/soulsteads-model-router/main/scripts/install-release.sh) | Binary only; independently configured endpoint/alias and actual response |
| Gateway | [install.sh](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-gateway/main/install.sh) | CLI only; fixture policy/service and real benign decision |
| Forge | [release CLI](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-forge/main/scripts/install-release.sh) | Binary only; dedicated PostgreSQL and actual run; demo path is separate |
| Home | [install.sh](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-home/main/install.sh) | Installed package, actual portable Home create/verify; no assumed browser UI |
| Skillstore | [CLI installer](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-skillstore/main/install.sh) / [Linux service](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-skillstore/main/scripts/install-service.sh) | CLI vs authenticated running registry; stable Python and Rust preview separately |
| Computer | [install.sh](https://raw.githubusercontent.com/soulsteads/soulsteads-agent-computer/main/install.sh) | CLI only; guest host/runtime required, actual workspace/viewer not implied |
| ACP, Chat Connector, Forge Plugins | Official product README/release or source example | CLI/library or source companion; no invented generic standalone installer or dashboard |

For example, after verifying the current public Manager command and inspecting the installer, the intended simple human entrypoint is `curl -fsSL https://raw.githubusercontent.com/soulsteads/soulsteads-agent-manager/main/install.sh | bash`. On an actual fresh supported host record the success receipt, then use the installer’s printed URL; if there is no receipt do not continue as if the install succeeded. The release gate independently verifies published asset checksum and actual running executable. For any subsequent product, apply the same per-product URL and arguments, not an assumed universal service install.

## UI-ACCEPT-01: Public entrypoint and correct curl install

**User job:** Get from a search result or GitHub README to a working local Manager console without a checkout.

**Products:** Website, Manager

**Role:** First-time owner on fresh supported Linux; repeat macOS desktop and ARM64 where released.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Clean disposable account, normal login session, supported architecture, recorded glibc/platform, curl/Bash/OpenSSL, no preexisting binaries or state.
- Use the live website and product README, recording URL, displayed release and the exact command. For the target simple interactive path, use `curl -fsSL https://raw.githubusercontent.com/soulsteads/soulsteads-agent-manager/main/install.sh | bash` only after the operator approves the script; distinguish current documented wrapper from target presentation.

### Steps

1. Open website then Manager README; identify the service installer rather than CLI-only, Homebrew or source build. Record the platform and prerequisites before copying.
2. Run the displayed command as the test user; time download/install and record sanitized terminal output. A blank or interrupted pipeline is not a success even when its exit status is zero.
3. Check the explicit installation receipt and printed local URL; compare the actual running service executable and installed binary digest with the published asset manifest. The CLI version alone cannot distinguish same-version source from release.
4. Open the printed URL in a new clean browser; observe a usable sign-in or enrollment screen appropriate to the installed build. Verify the reported service is live under the test user, not a previously running process.
5. Sign in through the documented private credential route, open Machines, verify local/console. Record first-console time; zero enrolled agents is not a setup failure.
6. Repeat the same supported installer path on an occupied test home only as documented; verify no silent replacement or duplicate service, and original state remains.


### Expected results

1. The selected service installer, platform and prerequisites are identifiable before execution.
2. The sanitized output and elapsed time show the actual installation result; missing receipt remains unverified.
3. The receipt, URL, running executable and asset digest identify the selected published release.
4. A clean browser reaches that test user’s live service and its build-appropriate sign-in screen.
5. Documented private sign-in reaches Machines with the local console; zero agents is reported honestly.
6. The documented rerun preserves the original home and avoids silent replacement or duplicate service.

### Negative / recovery cases

- Run the published CLI-only curl path in a separate fresh fixture; it must not claim to start a service. Compare with the service installer.
- Model an empty/failed download using a disposable fixture; confirm no success receipt or new installed state. Never infer success from pipeline exit status alone.

### Pass criteria

- User can identify and copy the correct published installer before running it; no clone, compiler or sudo required for the advertised binary path.
- Observed running binary matches the exact release asset; first launch and account screen match documented version.
- One local console is visible, receipt and next step are clear, state remains intact on documented retry.

### Fail criteria

- Wrong installer linked, unsupported platform disclosed only after mutation, partial transfer counted as success, stale binary mistaken for new install, secret printed into evidence, or setup claims automatic agent discovery.

### Blocked criteria

- No supported clean machine, user service session, released artifact or operator installation consent; classify each missing platform separately.

### Evidence

- Source URL, literal command, architecture/OS, asset SHA256 and binary path/digest, redacted output, timestamps, blank sign-in and signed-in local console screenshot.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Stop and uninstall only the disposable fixture using documented procedure; preserve results and clean test home separately.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-02: Installer failure, recovery, upgrade and removal

**User job:** Understand exactly why an installation did not succeed and recover without losing data.

**Products:** Manager and each advertised curl-installable product

**Role:** Host owner, separate clean and occupied disposable setups.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Record public product install URL, release pin, contract (binary/service/demo), supported OS and dependencies. Seed one harmless record before upgrade.
- Use supported test doubles or an isolated fixture for missing prerequisite, occupied port, and interrupted script/asset transfer; no modifications to public installer or real state.

### Steps

1. For every advertised root or script installer, check clean supported path and compare expected receipt to actual installed version/digest; distinguish CLI-only and service.
2. On separate unsupported fixtures, attempt documented preflight with missing user session, dependency or incompatible host; observe clear reason, no unexpected state or an exact partial-state receipt.
3. Exercise failed empty/partial transfer and retry from a clean state; no success receipt means fail or expected refusal. Verify a complete transfer produces the documented first-use receipt.
4. Use documented upgrade method on prior supported build; confirm version/digest changes and seeded record survives. If upgrade is refused, verify the refusal protects data and points to an explicit supported method.
5. Restart service where applicable and open UI with existing credentials; confirm record and service state.
6. Run documented removal only from disposable fixture; distinguish binary, unit and retained data; verify no running process when removal promises to stop it.


### Expected results

1. Each supported path’s receipt, actual digest and service or CLI-only outcome are recorded.
2. Each unsupported fixture reports its specific blocker and either leaves no unexpected state or identifies partial work.
3. A partial transfer does not produce a false success receipt; a complete retry gives the documented first-use receipt.
4. The supported upgrade changes the verified binary while preserving the seed, or safely refuses with an explicit path.
5. The restarted service accepts the existing credential and shows the seeded record.
6. Removal affects only the disposable fixture and reports the retained data, removed unit/binary and promised process state.

### Negative / recovery cases

- Repeat on each supported architecture; unsupported Windows/macOS host runtime paths must be labeled rather than faked.
- Automation uses a completed, verified download and status, not bare curl pipeline exit; do not bypass checksum or service safety checks.

### Pass criteria

- Each product has an exact outcome, observable success receipt and a recovery instruction.
- No state changes on preflight refusal beyond explicitly documented artifacts; prior record and existing login survive supported upgrade.
- Removal behavior matches docs and never deletes retained records silently.

### Fail criteria

- No receipt, false success, overwrites different binary silently, unexpected service activation, data loss, unclear rollback, or user is instructed to weaken host permissions.

### Blocked criteria

- Missing actual prior/new release, supported test host, or documented removal/upgrade path; mark that lane blocked or desired-feature fail according to baseline.

### Evidence

- Per-product/OS table, exact URL, old/new digest, sanitized terminal receipt/error, original/retained item ID, service status and screenshots of recovery.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Restore the disposable snapshot; do not remove a real installation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-03: First owner setup and session lifecycle across dashboards

**User job:** Create one owner login and know which credential belongs to which app.

**Products:** Manager, Messaging, Workboard, Skillstore, Forge, Gateway, Model Router; Computer session viewer separately

**Role:** Host owner then ordinary user; new isolated browser profiles.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Fresh disposable state per product, old already-enrolled fixture, app-specific owner enrollment or legacy key documented for exact release/source. No production tokens.
- Record checklist by product: code-based owner, legacy key, named member, session-bound viewer, unsupported. Do not assume global SSO.

### Steps

1. Open each actual running login page before entering credentials; capture blank screenshot and confirm help says where the documented local proof comes from.
2. Follow the documented first-owner path on source build that provides it: host issues private code, enter username/password, submit; verify code can only be used once and setup becomes normal sign-in. For released legacy-only build, verify key sign-in and mark new enrollment unavailable against target.
3. Verify invalid credentials show non-destructive, actionable feedback and no private content; use correct credential and open first product page.
4. Refresh and reopen a tab, sign out, then reload/back; verify no previous private content remains and ordinary login works. Record session persistence policy rather than demanding every product share one session.
5. Restart exact service with same state, sign in again; verify seeded account and record retained. Attempt new setup from the existing-account screen; no reset of existing record.
6. Compare actual installed login screens and docs, record missing one-time enrollment as target gap, not release pass.


### Expected results

1. Each actual blank login screen and its documented local proof guidance are captured.
2. A supporting source build accepts the one-time owner proof once and transitions to normal sign-in; legacy-only enrollment is recorded as unavailable.
3. Invalid credentials reveal no private content and offer recoverable feedback; correct credentials reach the product.
4. Refresh, tab, sign-out and back follow each product’s documented session policy without exposing stale private content.
5. Restart retains the seeded account and record; existing-account setup cannot reset them.
6. Differences between installed screens, documentation and the target enrollment requirement are recorded without claiming a release pass.

### Negative / recovery cases

- Use only disposable incorrect/expired/reissued codes where supported, no raw secrets in screenshots, logs or URLs.
- Computer: verify per-session viewer identity and explicit closure semantics; do not require a global owner account unless the selected build advertises one.

### Pass criteria

- Each supported onboarding and normal login flow completes; wrong credential recovery and one-time proof semantics are observable.
- Logout clears local private content; ordinary relogin/restart works; legacy API/MCP credentials remain supported when documented.
- Each screen is matched to exact release/source and role; no secret or ambiguous cross-app key.

### Fail criteria

- Credential confusion, repeat enrollment, existing account replaced, stale signed-out data visible, source-only screenshot presented as released, or missing required new enrollment silently accepted.

### Blocked criteria

- No actual service or local setup proof; unavailable owner flow is a target failure when it is a requirement, not a successful legacy test.

### Evidence

- Per product build SHA or package digest, blank enrollment and sign-in/screenshots desktop and mobile, redacted result of logout/relogin/restart, exact role and seeded record ID.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Discard only disposable accounts/setup codes and sessions; keep evidence redacted.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-04: Tailscale private Manager access from another device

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
| Manager source at [528622e4](https://github.com/soulsteads/soulsteads-agent-manager/tree/528622e4bd98), private HTTPS Serve | Eligible for separate qualification using the [source private HTTPS reverse-proxy guide](https://github.com/soulsteads/soulsteads-agent-manager/blob/528622e4bd98/docs/service.md#private-https-reverse-proxy). The source selects one browser origin while retaining a loopback listener. Check actual support on the exact build, not on a similarly named binary. |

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

## UI-ACCEPT-05: Private native app handoff over the tailnet

**User job:** Open each enrolled dashboard from Manager on a remote device and understand its separate sign-in.

**Products:** Manager, Messaging, Workboard, Skillstore, Forge, Gateway, Router, Computer

**Role:** Authorized test owner using workstation and phone.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Each relevant native service is independently working locally; Manager test inventory has the exact registered resource URL. Test private access only using each product’s documented origin/tunnel mode, and use separate service mappings; no public forwarding.
- Baseline separately records local loopback, SSH-tunnel, actual private HTTPS Serve and physical-device coverage.

- Dispatch readiness: a reviewed case-specific fixture preflight and matching passed `manager-private-route` and `registered-native-services` receipts from the actual selected app/Manager, authorized owner, exact build, private route and device lane are required. A separately qualified fixture may supply these receipts; local-only results do not qualify private access. Do not require an unrelated optional app or physical-phone lane to proceed with a remote desktop lane.

### Steps

1. Open Manager remotely and select a registered app; read intended host, app name, role and its status. Open its visible launch target.
2. Confirm the remote URL targets the server’s actual service, not the phone’s own 127.0.0.1. If the product documents only loopback access, test its supported tunnel route; record no private HTTPS support as target gap.
3. On each real UI, use its documented native login or explicit authorized Vault launch when supported; confirm same registered test object. Do not assume Manager owner credentials work in native apps.
4. Reload, open in separate tab and sign out of native app; verify app-session and Manager-session boundaries, origin and identity are understandable.
5. Pause one disposable native service and refresh Manager; confirm stale/unavailable state and repair path, no misleading green. Restore it and confirm same object.
6. Repeat for actual phone; specifically test Messaging composer streaming, Workboard issue, Router status, Forge run detail, Skillstore search, Gateway status and Computer viewer if supported.


### Expected results

1. Manager identifies the selected app, host, role, status and launch target.
2. The remote URL reaches the server-side service through a supported route; absent private HTTPS support is recorded as a gap.
3. Each native UI authenticates by its documented method and opens the registered fixture identity.
4. Reload, separate tab and native sign-out show understandable app and Manager session boundaries.
5. The stopped fixture becomes stale or unavailable; restoration returns the same registered object.
6. Actual phone evidence records the supported native operations for each listed product separately.

### Negative / recovery cases

- Denied or unavailable native app should not silently reuse another app’s identity; browser navigation only with disposable test roles.
- For unsupported private HTTPS origin, keep local/tunnel lane evidence and mark requested remote route fail/blocked separately.

### Pass criteria

- Every supported app has working authorized remote route, correct target/identity, native sign-in and actual first-use screen.
- Unavailable app and expired session communicate next action; independent services and persisted state survive recovery.
- Unsupported transports or app integrations clearly marked, not counted as pass.

### Fail criteria

- Dead localhost link on remote device, false green, mixed content or invalid-origin loop, mistaken SSO, private data shown after logout, or a diagram/mock counted as working.

### Blocked criteria

- Missing product runtime, authorized remote test device/proxy, real viewer or permitted app credential.

### Evidence

- App-by-app remote access matrix, target alias, local vs remote actual screenshot, role, auth mode, error/recovery screenshot and signed-out reload.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Stop only temporary mappings and disposable app sessions; preserve test records until review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-06: Manager enrolls the first machine and agent profile

**User job:** Start with empty inventory, add a machine/profile, and see what is enrolled and what is merely observed.

**Products:** Manager, Hermes/OpenClaw/Harness as applicable

**Role:** Local owner and test remote host owner; read-only observer if supported.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Two disposable machines with known host identities; Manager installed. Seed only one harmless supported agent profile and test service. No credentials in plan.
- Use exact source/release help; never grant broad control simply to make UI pass.

### Steps

1. Open fresh Overview after sign-in; verify only local console appears and identify Setup/Add machine or documented alternative.
2. Register local profile with real supported kind and name; inspect generated preview/validation, apply only after approval on fixture. Verify one exact profile, resource and displayed owner.
3. Register second authorized test host using hostname/IP or tailnet hostname through supported workflow. Verify host identity confirmation and private credential guidance; no hidden autodiscovery.
4. Open Agents and Machines, compare reporting/reachability/service counts and resource dependencies. Add an observed but unmanaged resource; confirm control is absent or explicitly unavailable.
5. Open supported Hermes/OpenClaw profile view where present; verify enrolled profile and plugin status are distinguished from discovery and actual running.
6. Disconnect second fixture host; confirm stale timestamp/reason and restore connection; records remain distinct with no duplicate identity.


### Expected results

1. Fresh Overview shows only the local console and the supported setup or machine entry point.
2. The approved local profile matches the validated preview, resource and displayed owner.
3. The second host is enrolled with confirmed identity and documented private credential guidance.
4. Agents and Machines distinguish reporting, dependencies and unmanaged observation from control.
5. Where supported, the selected profile and plugin status are distinguished from discovery and runtime state.
6. Disconnect reports stale or unavailable with a timestamp/reason; restore retains distinct stable identities.

### Negative / recovery cases

- Invalid hostname or unsupported component kind handled by validation, with no partial mutation or silent substitution.
- Do not attempt remote actions beyond explicit owner approval; verify read-only view as normal role.

### Pass criteria

- First local and remote records use supported kinds and clear validation, human-readable identity and explicit observation/control state.
- Status consistent across views; unavailable remote host does not appear ready and recovery retains records.
- First profile enrollment is reproducible through visible UI or clearly documented owner-only step.

### Fail criteria

- Manual hidden config required without documentation, wrong machine associated, unsupported kind offered then rejected by generated config, observer granted control, stale status green, or profile silently discovered without approval.

### Blocked criteria

- No second supported test host or authorized private access, no released feature for requested path; local case may pass separately.

### Evidence

- Before/after Overview, generated preview and validation result redacted, enrollment resource IDs, both machine states, disconnect/recovery UI.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only fixture enrollments via documented workflow after review; do not delete real credentials or machine state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-07: Manager-led staged installation for every product

**User job:** Choose a product in Software and know whether it is installed, configured, running and usable.

**Products:** Manager, Messaging, Workboard, Router, Harness, Gateway, Forge, Computer, Home, Skillstore, ACP, Chat Connector, Forge Plugins

**Role:** Owner on clean supported test host.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual installed Manager build provenance: public v0.2.0 uses Setup/access-key and prepared Skillstore exception; current source may support staged native packages. A source version string alone is insufficient.
- For each product verify published artifact/maturity, platform, package digest and prerequisites; distinct outcomes CLI, service, library, preview or no package. Stage only owner-reviewed exact test artifacts.

### Steps

1. From Manager Overview open Software or Setup as provided by exact build. Inspect all product rows, platform suitability, version, target host, available action and docs link.
2. Select Messaging, inspect staged install preview and target; cancel once and verify no new package receipt. With approval, stage/confirm exact supported release; compare receipt binary path/version/digest with actual executable.
3. Repeat supported install for Workboard, Router, Harness, Gateway, Forge and Computer. For Home/Skillstore stable Python, ACP CLI, Chat Connector library and Forge Plugins source example, check actual support; use documented route if Manager offers only references. Record separate desired Manager onboarding failure instead of pretending these are installed.
4. Open each installed item and identify next setup action; verify install receipt is not marked configured, running, signed in or first success. Collect required dependency guidance (model, PostgreSQL, container engine, etc.).
5. Complete ordinary setup for products via documented route; register service/reporting as applicable. Check actual service and app access independently.
6. Rerun check on same installed package; expected no duplicate install or state loss. Close Manager and use independently installed tools to verify standalone behavior.


### Expected results

1. The exact build’s catalog identifies product availability, platform, version, host, action and documentation.
2. Messaging cancel creates no receipt; the approved staged package receipt matches the executable and digest.
3. Each supported product’s actual install is recorded; reference-only or unsupported onboarding remains an explicit gap.
4. Installed items identify their next prerequisites without claiming configuration, runtime or first-use success.
5. Documented setup is followed by independent service and app access checks.
6. A repeat check avoids duplicate installation or lost state, and the independently installed tools remain usable without Manager.

### Negative / recovery cases

- Unavailable platform or missing staged archive: actionable status, no automatic download, broad credential use or mutation.
- Do not mark public release capable solely because source code or staged receipt exists. No real agent/service installs outside fixtures.

### Pass criteria

- Per product, exact receipt matches actual expected artifact or unsupported/library/preview state is explicit.
- Manager labels catalog, installed, configured, running and first success separately; exported links match release.
- Desired one-console onboarding pass requires every promised supported step through Manager or a clear explicit owner handoff, then actual product first use; missing feature remains fail for target.

### Fail criteria

- Package-only marked ready, unsupported product offered as installable, wrong target or version, unclear prerequisites, duplicate mutation, or a release-only user cannot find next step.

### Blocked criteria

- Unavailable artifact, supported machine, or approved installation; distinguish not-shipped desired feature from environment blocker.

### Evidence

- Matrix of 13 products/actual build, target/receipt path and digest, before/after screens, approval/cancel record, service readiness and later first-use evidence links.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Keep fixtures for chained product tests; dispose of test installations after evidence review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-08: Manager guided setup, Vault and service lifecycle

**User job:** Configure the tools I have, launch each app safely, and repair an enrolled service without hunting for secret files.

**Products:** Manager plus actual Workboard and Messaging; expand to Router/Skillstore/Gateway/Forge where supported

**Role:** Fixture owner and test read-only user.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Installed binaries/services from prior test or independent documented install, supported managed UI versions and exact role grants. Use dedicated dummy credential records; real access keys stay private.

### Steps

1. Open Setup, select a first team job and local machine; verify required product fields and prerequisites before generating policy. Preview generated change, validate, cancel once, then confirm fixture-only change.
2. Register Workboard and Messaging apps using actual service addresses; open Applications and independently verify both apps respond. Record any required owner terminal steps as handoffs.
3. Open Vault only when credential storage is needed. Create/lock/unlock disposable Vault using documented flow, bind an approved native app credential by explicit resource identity if integration supports it. Check labels and missing/manual states.
4. Launch native app through documented flow; verify authenticated account/project and sign out of native app without treating Manager as universal SSO.
5. From Services select only a test service explicitly permitted for control; inspect exact name/target and effect; cancel restart and observe no state change; then approved restart and verify native app first operation.
6. Open Activity/Overview to compare observed vs desired state, sanitized receipt and any unresolved configuration; repeat after Manager restart.


### Expected results

1. The selected job and machine show prerequisites; cancel preserves state and only the confirmed fixture preview is applied.
2. Registered app addresses correspond to independently responding Workboard and Messaging services; terminal handoffs are recorded.
3. The disposable Vault locks/unlocks and, where supported, binds only the approved resource; missing/manual states remain visible.
4. The native app shows its own authenticated identity and can sign out independently of Manager.
5. Cancel leaves the test service unchanged; the approved restart is confirmed by an actual native operation.
6. Activity and Overview distinguish observed and desired state and retain sanitized receipts and unresolved configuration after restart.

### Negative / recovery cases

- Wrong credential or locked Vault gives clear manual recovery, no automatic alternate credential. Resource lacking control offers no mutation.
- Treat source-only Vault adapter/support or unsupported app as target gap, not proof of native sign-in.

### Pass criteria

- Setup generates valid policy and names next action; cancel leaves fixture unchanged.
- Vault/App bind supported paths preserve correct identity and do not expose credentials; unsupported paths honest.
- Service restart on exact enrolled fixture verified by real first operation, not merely process status.

### Fail criteria

- Invalid generated policy, vague target, unexpected restart on cancel, hidden Vault/login state, credential printed, app link wrong, no distinction between console and native session, or green despite service failure.

### Blocked criteria

- Required build, credentials, supported app binding, or owner approval unavailable.

### Evidence

- Setup preview/validation, cancel and approved receipt, blank Vault screens, redacted app binding identity, service and app before/after, Activity state.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only test bindings and stop the test service if requested; never rotate real credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-09: Messaging web chat, command picker and continuity

**User job:** Talk to a real supported backend and switch model/backend without losing the conversation.

**Products:** Messaging, Harness and/or supported Hermes/OpenClaw, Model Router where configured

**Role:** Single owner; desktop and mobile.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual Private Workspace at exact release or dev/source SHA, approved disposable backend with harmless deterministic reply, distinct available model/backend labels where supported, fixture folder with README and harmless report file.
- Use normal UI and real service; no fake transcript. Local loopback model fixture is functional UI proof, live model quality separate.

### Steps

1. Sign in and capture empty chat; identify selected backend/model/workspace and composer. Send a unique harmless question; observe pending, tool activity (if enabled), final reply and cleared waiting state.
2. Type `/model`, select a visible option from picker with mouse, keyboard and mobile tap; verify visible committed change or clear confirmation and first subsequent request uses chosen available model. Do not treat a highlighted menu as executed.
3. Repeat `/backend` on disposable supported alternate, observe required new-chat confirmation; cancel once and verify original chat/backend remains; then confirm and verify correct new session and reply.
4. Send a bounded long fixture job, watch progress/allowed tool previews, use the UI stop control, observe stopped state and send another harmless turn. Ensure no duplicate submission and retained transcript.
5. Reload, switch tab and restart service per test fixture; confirm previous transcript/session according to documented contract and no stale waiting state.
6. Repeat at desktop, 411x814 folded and 749x654 unfolded emulation and actual phone IME; capture keyboard open, menu selection, streaming and send.


### Expected results

1. The empty chat identifies available session context; the unique request reaches a final reply and clears waiting.
2. The selected model is visibly committed or requires explicit confirmation, and the next request uses the supported selection.
3. Cancel retains the original chat/backend; confirmation creates the documented new session and yields a real reply.
4. The bounded job shows its supported progress and stops without duplicate submission; a later turn works with transcript retained.
5. Reload, tab switch and restart follow the documented transcript/session contract without a stale waiting indicator.
6. Desktop, both emulated sizes and the actual phone capture usable IME, picker, streaming and send behavior separately.

### Negative / recovery cases

- Unavailable backend or model shows actionable reason and preserves prior session; tool arguments are not expected unless privacy setting explicitly allows them.
- Source dev behavior is not released v0.7.0 behavior; record UI dispatch and actual provider/session result separately.

### Pass criteria

- Real first reply and stop/recovery; `/model` and `/backend` actions either commit or display documented confirmation/error, not silent no-op.
- Correct identity, transcript continuity, no duplicate messages or phantom tool results, privacy defaults retained.
- Composer/picker usable at each tested viewport with physical result separately labeled.

### Fail criteria

- Selection not sent, misleading model/backend label, stale busy state, lost conversation, duplicated replies, hidden composer, or private arguments visible contrary to settings.

### Blocked criteria

- Unavailable compatible backend/model or only mocked service; actual device unavailable means physical lane blocked.

### Evidence

- Exact Messaging/ref/backend, transcript IDs, before/after selector and actual reply, sanitized tool/status evidence, stop and reload screenshots, physical device/viewport.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Close disposable workspace, stop only its fixture backend, retain redacted transcripts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-10: Chat connector setup and actual client first reply

**User job:** Configure my chat app from the web UI or CLI and receive one real agent reply.

**Products:** Messaging / Chat Connector: Telegram, Slack, Discord, Mattermost, Matrix, WhatsApp where shipped

**Role:** Test bot/app owner and separate authorized test user.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- For each advertised connector, obtain explicit authorization for dedicated test bot/workspace/room and harmless message; source and deployed versions known. Record credentials by label only; no production accounts, broad permissions or public rooms.
- Separate simulator/WebChat, official app real delivery and unsupported/preview lanes. Follow actual setup guide linked from project.

### Steps

1. From Workspace configuration choose each advertised connector, identify required fields and provider setup instructions. Check existing status vs empty/disabled; fill test credentials through intended UI/CLI privately.
2. Save configuration, verify status and whether documented live application or restart is required. If target requires no restart, verify existing service PID/session remains and configuration becomes active. Never claim saved means provider connected.
3. In the official test app, send a unique harmless question in intended private chat/channel/thread; verify correct identity and exactly one reply in same destination with expected transcript.
4. Send long Markdown/code, attachment within documented limits, tool activity/status and normal stop if supported; compare readable rendering, spacing and thread routing with web UI.
5. From fixture authorized user, disconnect/reconnect or rotate test credential through documented flow; verify stale/failed status, repair, and next real reply without unintended session reset.
6. Repeat for Telegram, Slack, Discord, Matrix, Mattermost, WhatsApp only where supported; record unsupported operations, E2EE/platform limits and official client evidence separately.


### Expected results

1. Each advertised connector shows its required fields, provider instructions and actual existing or disabled state; fixture credentials stay private.
2. Saved configuration reports whether restart or live application is needed; connection is not claimed until observed.
3. The official test client receives exactly one reply from the expected identity in the intended private destination and thread.
4. Supported formatting, attachments, status and stop render readably and stay in the intended thread.
5. The documented disconnect or rotation exposes failure/recovery and the next real reply without unintended session loss.
6. Each supported provider has separate official-client evidence and explicit unsupported or E2EE/platform limitations.

### Negative / recovery cases

- Missing token/invalid field or provider connection gives actionable status; no raw secret in UI screenshot or logs. Do not test by sending to unrelated users.
- A connector simulator pass is not real Slack/Discord/Telegram proof, and a saved credential does not establish delivery.

### Pass criteria

- Each supported connector completes authorized official-client round trip, correct identity and thread, exactly one reply; setup help and status truthful.
- Bad configuration and recovery clear; current ability to apply live without restart measured against desired behavior per build.
- Attachment and formatting evidence from actual client; caveats documented.

### Fail criteria

- Never-sent command, silent failure, wrong channel/thread, duplicate delivery, leaked token, false connected state, misleading simulated/native label, or required restart hidden.

### Blocked criteria

- No dedicated test provider account/approval, unsupported connector or service; mark each separately, do not infer from simulator.

### Evidence

- Per-provider build/config screen (redacted), official client message/reply and thread ID, web transcript correlation, before/after status, service PID or restart evidence.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Disconnect only test bot, revoke only fixture credentials with owner authorization, retain redacted evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-11: Workboard UI: issue to reviewed completion

**User job:** Give a worker a specific task, review evidence, and know whether the job is done.

**Products:** Workboard, optional Harness worker

**Role:** Owner, worker, independent reviewer and read-only observer using separate test identities.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual board with empty state, documented account/token setup, separate test roles; fixture issue “Write a 3-line release checklist” and evidence text file. No repository writes.

### Steps

1. Open empty board as owner, identify create issue action; create issue with title, description, acceptance, assignee/ownership and due/dependency where supported. Verify exact issue ID and board entry.
2. Sign in as worker using supported role surface, open assigned issue, claim/start if supported and add progress. Observe current owner/status on owner view.
3. Submit actual small report evidence with expected criteria; if UI needs a required evidence field, leave it empty once to confirm field-level recovery, then complete it without losing other fields.
4. Sign in independently as reviewer; inspect issue, evidence and criteria, request a harmless revision then approve corrected report. If approval and Done are separate steps, perform and verify each explicitly.
5. Refresh all roles and reopen direct issue link; check history/next actor and final status agree. Restart service with same database and verify issue/evidence remain.
6. Repeat main decisions on mobile and keyboard, using filter/no-match and long title to verify board layout.


### Expected results

1. The created issue has the recorded ID, supported fields and matching board entry.
2. The worker’s supported claim/progress is reflected in the owner’s view with correct actor and state.
3. Required evidence validation preserves the remaining input; valid report evidence is actually submitted.
4. An independent reviewer can inspect criteria and evidence, request revision and approve the corrected report; Done is separately verified where required.
5. All role views and the direct link agree on history, next actor and final state; restart retains issue and evidence.
6. Mobile and keyboard decisions, filtering and long-title layout remain usable without duplicate creation.

### Negative / recovery cases

- Observer can inspect only documented visibility and cannot perform normal owner actions. Use sanctioned roles, not technical bypasses.
- If agent registration/claim currently requires CLI, show actual documented handoff; target UI-first gap remains.

### Pass criteria

- One durable issue with explicit ownership and acceptance; worker and reviewer can finish reviewed task via visible supported steps.
- Approval vs Done is transparent; evidence/criteria/history and restart persistence agree.
- Invalid evidence preserves draft, no accidental duplicate issue; mobile actions usable.

### Fail criteria

- Missing next actor, evidence submission silent failure, approval wrongly means Done, inconsistent status, duplicate issue, unreviewed completion, lost evidence or hidden mobile control.

### Blocked criteria

- No supported named-human/agent roles or actual board runtime; record exact role and fixture prerequisite.

### Evidence

- Issue ID, role-labeled screenshots before/claim/revision/review/Done, evidence digest, reload/restart state and mobile result.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Archive disposable issue after proof; keep report and test records until review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-12: Model Router dashboard: route a real harmless request

**User job:** Configure and inspect a model route without guessing what an alias maps to.

**Products:** Model Router, Messaging or Harness

**Role:** Dashboard owner and test inference client.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Dedicated actual Router, two local deterministic model fixtures with distinct harmless markers, no paid provider credentials; supported released/source UI version. Record routes and API vs dashboard credential roles.

### Steps

1. Open dashboard with no routes if supported; verify helpful first endpoint instructions; for release requiring existing endpoint, follow documented path and label gap.
2. Use supported endpoint/route UI to add fixture A, alias and policy; preview/draft if available and confirm only test config. Confirm dashboard route health is observed, not proof of inference.
3. Send harmless first request via documented client, verify expected marker and visible route/alias/trace; add fixture B and change routing only as approved test policy, confirm resulting marker.
4. Navigate between available overview/routes/policies/alias pages without losing unsaved draft unexpectedly; cancel and verify previous policy remains.
5. Simulate an unavailable fixture endpoint and observe reason/status/fallback only if explicitly configured; restore endpoint and verify next request.
6. Reload, keyboard navigate, and repeat compact mobile status/route inspection; check dashboard sign out and separate inference API role remain clear.


### Expected results

1. A supported empty dashboard explains first endpoint setup, or the release’s documented prerequisite is recorded as a gap.
2. The approved fixture A route, alias and policy match the reviewed configuration; health is labeled as observation.
3. The real client response carries the expected fixture marker and matches the visible route/alias; the approved B change produces its own marker.
4. Navigation preserves documented draft behavior, and cancellation leaves the previous policy active.
5. The unavailable endpoint has an understandable status and only configured fallback; restoration permits the next request.
6. Reload, keyboard and compact inspection preserve understandable status, sign-out and separate inference API authority.

### Negative / recovery cases

- Invalid alias, unavailable route or model lacking tool capability gives meaningful category; no silent route to real or paid provider.
- Editable vs read-only build is labeled; no false pass based on source screenshots.

### Pass criteria

- Actual request marker and route status agree for selected alias, policy changes validated and recoverable.
- Unsupported route/alias capability and failed endpoint explained; canceled draft leaves config unchanged.
- Visible identity, role, health/freshness and navigation remain clear on tested UI.

### Fail criteria

- False green without response, wrong alias/endpoint, silent fallback, draft lost without warning, exposed key, or dashboard screenshot alone counted as actual inference.

### Blocked criteria

- No supported test model fixture or Router build; fixture response not proof of real provider behavior.

### Evidence

- Alias/route IDs, sanitized request and actual marker, policy preview, status and recovery UI, mobile viewport.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only fixture routes after review; stop fixture providers.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-13: Skillstore and Home: reviewed skill becomes locally usable

**User job:** Find a skill, review it, then use the exact approved version from a portable Home.

**Products:** Skillstore, Home, Harness optional

**Role:** Fixture author, reviewer, reader; local owner for Home.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Actual empty Skillstore registry and supported stable Python/native preview lanes separate; harmless Markdown checklist skill with named version and digest, separate review identities; disposable Home.

### Steps

1. Open catalog in browser; verify empty/register role, submit or documented CLI handoff. Submit harmless skill, record exact version and review status.
2. From reviewer account find pending item, inspect content and metadata, request revision then approve chosen fixture version; verify author and unrelated reader do not see misleading authority.
3. Search and open approved skill as reader, verify status/version/digest. Observe install instructions and explicit Home setup; install exact approved version only using documented local path.
4. Open or inspect portable Home via supported interface/CLI, verify file and version, execute only harmless read/checklist use in fixture runtime if available.
5. Upgrade to second reviewed fixture version then use documented rollback/pin; confirm chosen version/digest and no silently changed Home.
6. Restart registry, reload catalog, and re-open Home, confirming status and artifacts survive. Repeat relevant browser views at mobile widths.


### Expected results

1. The catalog shows the actual role and empty/submission path; the submitted fixture has a recorded version and review status.
2. The reviewer’s revision and approval apply to the selected version, while other roles do not gain misleading authority.
3. The reader sees the approved version and digest and installs exactly that version through documented Home setup.
4. The portable Home contains the expected file/version and any fixture runtime check is harmless and separately recorded.
5. The supported upgrade and rollback/pin produce the chosen reviewed digest without silent Home changes.
6. Registry restart and Home reopening retain the observed status and artifacts; mobile evidence is recorded.

### Negative / recovery cases

- Unapproved version remains unapproved; invalid package input gives actionable error, no silent trust. Do not install unknown executable plugins.
- Native beta and stable Python capability/owner-auth parity are independently tested.

### Pass criteria

- Actual review and approved skill version are visible and used; local Home contains exact selected digest.
- Revision/upgrade and optional rollback explicit, roles and signatures/status clear; recovery retains records.
- User can follow visible/linked setup without guessing an unpublished native UI feature.

### Fail criteria

- Catalog empty dead end, review controls hidden, wrong version installed, unapproved marked approved, Home use not demonstrated, or stable and beta evidence mixed.

### Blocked criteria

- Missing actual registry/Home build, role fixture or compatible runtime; optional inference separately blocked.

### Evidence

- Skill ID/version/digest, role screenshots, review status, Home receipt/file digest, restart and mobile captures.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove disposable Home/registry after review, not shared skill catalog.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-14: Forge dashboard: run and inspect repeatable work

**User job:** Run a workflow once, schedule it, and inspect the completed result and recovery state.

**Products:** Forge

**Role:** Fixture operator and read-only observer where supported.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Real Forge service with dedicated empty test PostgreSQL, supported release/source; harmless bundled two-step echo/checklist example, no GitHub/live provider actions.

### Steps

1. Open actual dashboard, find first workflow guidance, import documented disposable example via UI or explicit CLI path; verify definition identity.
2. Open workflow and Run action; choose parameters, submit once, observe pending/running/completed steps and final expected report; compare CLI/report only as corroboration.
3. Open Runs detail, inspect each step output, end state, timestamp/timezone and report; reload and verify same result.
4. Create a test schedule using documented near-term occurrence or fixture clock, observe exactly one occurrence linked to its actual run, pause it; do not confuse schedule creation with completed run.
5. Run a separate harmless fixture that returns a known failure, observe failure reason and supported retry/recovery without claiming undo. Restart actual service/database and verify prior run report remains.
6. Use keyboard/mobile to find Runs and review the report; distinguish read-only observer view from operator.


### Expected results

1. The actual dashboard or documented CLI imports the disposable definition with a verifiable identity.
2. One submitted run shows its actual step progression and expected final report; CLI evidence is corroborative.
3. Runs detail and reload show the same outputs, end state, timestamp/timezone and report.
4. The test schedule has exactly one observed occurrence linked to a real run and can be paused.
5. The known failure has an understandable reason and supported recovery; restart retains the earlier report without claiming undo.
6. Keyboard and mobile users can reach Runs and inspect the report with observer and operator roles distinguished.

### Negative / recovery cases

- Duplicate request key/ordinary repeated submission semantics validated according to docs; no real external effects.
- Optional release-readiness report collector is metadata only; no publish/approval or binary integrity claim.

### Pass criteria

- Definition, run, step output, schedule occurrence and final report independently visible and persist after restart.
- Failure and pause/retry clear; actual result not inferred from scheduler or imported bundle.
- Dedicated database and no-model sample documented; operator UI remains usable.

### Fail criteria

- Hidden Run action, status green without actual report, wrong schedule/timezone, lost result, duplicate job without indication, or source-only screenshot treated as release proof.

### Blocked criteria

- No dedicated empty PostgreSQL or supported Forge runtime; fixture schedule environment unavailable.

### Evidence

- Workflow/run/occurrence IDs, actual Runs screenshot, expected report text/digest, failed step and recovery, restart evidence, device/viewport.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Pause only fixture schedule and stop disposable Forge/database; keep report evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-15: Gateway UI: inspect and decide a harmless pending action

**User job:** Review a precise authorization request and understand its recorded outcome.

**Products:** Gateway, optional Messaging status handoff

**Role:** Fixture owner/approver and scoped test client.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual Gateway service and supported fixture policy. All operations target an isolated benign local test service; no real external write or third-party target. Explicit owner permission for synthetic approval and denial.

### Steps

1. Sign in, open policy/routes and confirm selected test service identity, scope and status. Use documented setup rather than inventing UI policy editing.
2. Create one benign simulated request from test client under existing fixture policy and open actual pending approval list; verify exact request ID, action, fixture destination and expected consequence.
3. Cancel review dialog and confirm pending remains/no fixture effect. Deny a separate test request and confirm status/receipt reflect denial.
4. Approve the specifically authorized benign fixture request, observe actual single expected fixture response and resulting recorded decision. Compare request ID to approval and audit receipt.
5. Observe expired/pending test fixture state or stopped local fixture service, verify clear status/error and next action. Restore fixture and check state without broadening policy.
6. Reload/restart dashboard and check approved/denied status and audit records remain; repeat mobile review and keyboard focus.


### Expected results

1. The selected Gateway service, policy scope and route status are identified through documented setup.
2. The actual pending item matches the benign request ID, action, destination and consequence.
3. Cancel leaves the first request pending with no effect; the separate denial has a matching status and receipt.
4. The approved fixture request produces one expected response and matching approval and audit IDs.
5. Expiry or service failure shows its actual status and next action; restoration does not broaden policy.
6. Reload/restart retains the decisions and audit evidence; mobile and keyboard review retain context.

### Negative / recovery cases

- Only benign fixture operations; no live third-party actions or permission expansion. Unsupported approval surface is target fail rather than substitute API-only proof.
- Ordinary read-only role sees supported status but no unauthorized controls; record UI behavior, not technical bypass attempt.

### Pass criteria

- Every displayed decision is attributable to exact benign request and actual fixture outcome; cancel/deny show no fixture change, approved one yields one expected result.
- Failure/expiry/recovery status and audit are readable and durable; mobile decision uses exact context.
- Policy owner and app credentials separate; no broad permission or secret exposure.

### Fail criteria

- Indistinguishable approval rows, unavailable next action, cancel unclear, effect without explicit fixture approval, duplicate fixture response, false success, or protected data in evidence.

### Blocked criteria

- No actual local fixture Gateway policy/service, authorized synthetic decision, or approval feature on selected build.

### Evidence

- Request ID, pending/cancel/deny/approved screenshots and local fixture receipt count, audit ID, restart and mobile proof.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only synthetic fixture policy and test receipt after review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-16: Computer real workspace and same-browser control

**User job:** See what a working agent does and take control of the exact browser or desktop, then return it.

**Products:** Agent Computer, optional Harness/Messaging

**Role:** Owner of isolated workspace and test agent.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Supported Linux rootless container runtime, preapproved test image and actual browser/desktop capabilities; optional KVM separate and only if actual supported. No weakened browser/container isolation. Use local synthetic web page and harmless workspace report.

### Steps

1. Use documented CLI or web onboarding to create private workspace. Run harmless write of a report in workspace and verify path and expected content.
2. Start managed guest browser if supported, load local fixture page and record exact workspace/tab and visible marker. Open private viewer in authorized UI and confirm same page/session, not independently launched mock browser.
3. Watch agent activity; request takeover through documented viewer, verify explicit ownership state and agent pauses before human interaction.
4. Enter harmless fixture text in the same tab and return control explicitly. Verify agent resumes the exact tab/session and can read changed fixture state.
5. Close viewer during test takeover and verify documented safe state; reopen and hand back explicitly. Repeat desktop view if supported.
6. Stop/restart workspace through documented route, reopen report and compare digest; record browser/session continuity only if actually supported. Repeat over private remote route when authorized.


### Expected results

1. The private fixture workspace contains the harmless report at the expected path with expected contents.
2. The authorized viewer shows the actual managed guest browser’s recorded workspace, tab and local marker.
3. Takeover visibly transfers ownership and the agent pauses before human interaction.
4. The same tab contains the entered fixture text and the agent resumes only after explicit return of control.
5. Closing during takeover follows the documented safe state; reopening permits explicit handback where supported.
6. The report digest survives the documented restart; browser continuity and authorized remote results are recorded only when supported.

### Negative / recovery cases

- Missing engine, guest launch failure or unavailable KVM is blocked/fail per configuration, never desktop screenshot as browser proof; no disabling sandbox.
- A healthy workspace does not establish managed browser readiness. No public desktop/viewer links.

### Pass criteria

- Actual persistent report survives expected restart; real guest browser viewer matches same active tab and explicit control/return.
- Agent pauses while human holds ownership and no surprise handback; clear error if runtime missing.
- Desktop and browser separately qualified; physical device and private viewer results recorded.

### Fail criteria

- Mock/second tab mislabeled same session, guest browser fails yet marked pass, file lost, unexpected simultaneous control, insecure viewer workaround.

### Blocked criteria

- Missing supported engine/image/actual browser launch or optional KVM capability; no guest test substitution.

### Evidence

- Workspace ID, report digest before/after, real guest screen before/takeover/handback, observed marker, actual runtime/engine and browser logs.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Return control explicitly and stop/remove only disposable workspace when evidence is saved.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-17: Harness terminal and non-web component first use

**User job:** Set up an agent runtime and use its session without assuming every component has a dashboard.

**Products:** Harness, Home, ACP, Chat Connector, Forge Plugins

**Role:** Local operator/developer; actual terminal, test model fixture.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** journey

**Severity:** P1

### Preconditions / fixtures

- Published CLI where available, exact source if preview; actual terminal/PTY, harmless local model fixture, isolated Home/workspace. ACP and Chat Connector are library/CLI contracts, Forge Plugins is companion source, not a standalone web service.

### Steps

1. From product README select published install or explicitly marked source path; confirm exact binary/edition, no fake web console expectation. Home create/verify is a separate local first-use record.
2. Open actual Harness TUI on clean config; follow help or `/config` where supported, choose fixture endpoint/model with no real secret, cancel once then save supported configuration.
3. Send harmless prompt and inspect visible model, progress/result and permitted tool output; close and resume session, confirm transcript/goal state according to version.
4. Use documented ACP/Chat Connector example or existing test bench for harmless local fixture conversation; note actual terminal/fixture vs official chat app evidence.
5. For Forge Plugins, inspect version-pinned configured source example and protocol-2 test manifest; if operator runs harmless offline fixture, record real Forge report separately, not plugin package install.
6. Resize terminal, keyboard navigate, validate readable text and no horizontal clipping at common terminal sizes; document CLI-only limitations and visible help.


### Expected results

1. The selected published or source binary/edition and separate Home first-use path are identified without inventing a web UI.
2. The supported TUI configuration can be canceled without change and then saved using fixture endpoint/model data.
3. The harmless prompt shows the actual model, progress and result; resumed transcript/goal follows the version’s contract.
4. The supported local conversation completes and its terminal or fixture evidence is distinguished from an official client.
5. The pinned plugin example and manifest are identified; any actual offline Forge report is recorded separately from package installation.
6. Common terminal sizes retain readable text, keyboard access and documented CLI-only limitations.

### Negative / recovery cases

- Unavailable endpoint/configuration explains failure without losing old session; cancel leaves config unchanged.
- Source previews, fixture SDK behavior and installed releases are separate. No invented standalone UI or use of real provider secrets.

### Pass criteria

- Actual TUI or supported CLI completes first harmless task and resume; settings/help/limitations clear.
- Each non-web component has its own real first-use proof, not incorrectly deemed a missing web UI.
- Fixture and released/source provenance explicit.

### Fail criteria

- Config silently not saved, wrong endpoint/model, lost journal, unsupported product described as standalone dashboard, fake transcript or missing first-use proof.

### Blocked criteria

- No released package/source build, actual terminal or compatible fixture runtime; record per component.

### Evidence

- Exact CLI binary/ref, terminal captures, configuration result without secret, first reply/session ID, Home digest and fixture contract evidence.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove disposable profiles/workspaces after review; preserve journal evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-18: One real team job from Manager to shared reviewed work

**User job:** Onboard the suite and complete an inspectable team task without needing source knowledge.

**Products:** Website, Manager, Messaging, Harness, Workboard, optional Router/Skillstore/Forge/Gateway/Home/Computer

**Role:** First-time owner, worker, independent reviewer; authorized private test phone.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Clean test host with Manager and actual installation/remote access lanes tested. One benign synthetic job: produce a release-checklist text file for a fixture project; no real PR, release or provider action.
- Do not assume a cross-product integration exists. Record every explicit supported owner handoff, manual step/CLI escape, independent credential, and time to first value.

- Dispatch readiness: a reviewed preflight plus matching passed `install-lane-qualified`, `manager-private-route`, `team-roles-qualified` and `phone-device-qualified` receipts for the requested combined lane. Owner, worker and reviewer must be independently identified. Use an actual physical phone for the combined result; record local/desktop sub-observations separately and block the combined result if a required fixture is missing. The install capability can be qualified on an equivalent disposable build before the fresh-install run; the receipt must explicitly identify the planned fixture, build, role and lane.

### Steps

1. Starting at website, install Manager and sign in, open first-team-tool path. Verify local console then install/register supported Messaging and Workboard; only stage and configure other components actually needed for task.
2. Complete actual Messaging backend setup and first reply (not package receipt), create Workboard issue with acceptance and assign fixture worker using documented supported mechanism.
3. Worker uses actual Harness or supported backend to produce the harmless report; record run/session and exact artifact. Link it with supported Workboard evidence mechanism; if manual handoff required, record target as friction.
4. Independent reviewer inspects criteria/report and requests/accepts correction; owner completes Done only as documented. Link optional Forge repeat run, reviewed Skillstore skill or Router route only when actually configured and proved.
5. Using authorized phone on private route, open Manager then native views and inspect issue/agent/approval status, confirm correct identity and visible evidence.
6. Restart relevant test services and reopen actual issue/report, verify durable evidence and next actor. Stop Manager and confirm components independent as documented.


### Expected results

1. The actual Manager console and supported Messaging/Workboard registrations are verified before optional components are staged.
2. Messaging produces a real first reply and Workboard records the issue, acceptance and assigned fixture worker.
3. The actual worker run produces the recorded harmless artifact and supported evidence link; manual handoff is recorded if needed.
4. Independent review and documented completion match the report and criteria; optional integrations are claimed only when proved.
5. The authorized physical phone reaches the correct native identities and visible issue/agent/approval evidence.
6. After restart the issue, report and next actor remain; independent components continue as documented when Manager stops.

### Negative / recovery cases

- An unavailable optional integration is not a silently passed bundled feature; mark missing direct handoff target gap and use supported independent workflow for baseline.
- No actual external posting, approval of real change or publication; synthetic task only.

### Pass criteria

- First-time user reaches installed/authenticated tools and finishes one real reviewed task with durable report, correct role and inspectable evidence.
- No manual undocumented config, hidden credentials, false readiness, or unverifiable integration claim. Record elapsed time, number of sign-ins, copy/paste, CLI escapes and operator approvals.
- Local and authorized remote proof separate; resumed task/artifact and statuses match.

### Fail criteria

- Any required handoff unavailable or hidden, package receipt treated as task completed, reviewer not independent, lost artifact, UI cannot tell next actor, or expected full Manager onboarding replaced by an undocumented workaround.

### Blocked criteria

- Any required runtime, actual test phone, approved tailnet or actor role absent; individual successful subtests remain evidence, end-to-end stays blocked.

### Evidence

- Timestamped journey timeline, installer and app receipts, screenshot chain, issue/worker/reviewer/run IDs, exact report digest, recovery evidence, friction counts and unmet requirements.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Stop disposable services; retain exact evidence and clean fixtures only after independent review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-19: Mobile, foldable, keyboard and visual accessibility

**User job:** Operate the suite from my phone and with keyboard-only navigation without losing controls.

**Products:** Website and every actual web UI; Harness terminal separately

**Role:** Human tester on desktop and physical phone, plus browser operator for emulation.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Actual running app at recorded build, clean/seeded fixtures, browser version, desktop 1440x900 and 1280x800; emulated 320x640, 375x800, 411x814 folded, 749x654 unfolded; physical Android Fold if available.

### Steps

1. Open each home/login and first-use page; capture screenshot at each viewport with no clipped text, buttons or document-level horizontal overflow apart from intentionally scrollable panels.
2. Complete actual primary actions for each: Messaging send/stop/picker, Workboard issue review, Manager setup/status, Router alias/status, Skillstore search/review, Forge run detail, Gateway fixture decision, Computer viewer if supported.
3. Use keyboard-only Tab/Shift-Tab/Enter/Escape for a form and dialog; verify focus visible, named controls, order and return focus; check visible status changes with assistive technology where available.
4. On physical phone use on-screen keyboard, folded/unfolded or rotate, open the picker/dialog and complete/cancel; check composer and primary action remain reachable, no accidental send, state/draft preserved where documented.
5. Test supported light/dark or default theme, browser zoom 200%, reduced motion and contrast; verify long names, no-match filter, timestamps/timezone and meaningful status text.
6. Compare actual before/after captures and evidence; record separately visual issue, functional failure, and missing device/assistive technology.


### Expected results

1. Each actual viewport capture shows readable primary text and controls without unintended document-level overflow.
2. Each supported primary action completes on its actual product; unsupported lanes are explicitly recorded.
3. Keyboard order, named controls, visible focus and dialog return are verified, with assistive announcements where available.
4. The physical phone can complete or cancel the supported action with keyboard/rotation and documented draft preservation.
5. Supported themes, 200% zoom, motion and contrast settings keep long content, status and timestamps understandable.
6. Evidence distinguishes visual defects, functional failures and unavailable device or assistive-technology lanes.

### Negative / recovery cases

- Emulation demonstrates browser viewport only, not Android IME/fold/hinge behavior; no physical claim without device.
- Do not require a dark theme if not advertised; readability and accessible control in supported theme are required.

### Pass criteria

- All required primary actions reachable and complete without accidental mutation; no clipped fields, inaccessible labels or lost focus.
- Real device capture plus keyboard-only evidence distinguish from emulation; status not color-only and timestamps meaningful.
- Unsupported lanes clearly marked; actual running UI, not mock screenshot.

### Fail criteria

- Off-screen primary button, keyboard covers composer, dialog trap, overflow hides evidence, unreadable status, folding loses work, or simulation represented as real device.

### Blocked criteria

- No live app/physical device/assistive technology; corresponding lane blocked, other lanes may pass.

### Evidence

- Before/after actual PNGs per primary view, viewport/device/browser/DPR, keyboard and dialog observations, actual mobile capture, console errors and artifact links.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Clear only test browser profiles and close temporary views; retain redacted captures.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-ACCEPT-20: Human discovery and first-use friction

**User job:** Decide what to install and finish a first job without a developer translating the UI.

**Products:** Website, READMEs, Manager, Messaging, Workboard; other products as evaluated

**Role:** Three fresh human testers where available; no coaching until a blocker is recorded.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** human

**Severity:** P1

### Preconditions / fixtures

- Exact public website/redacted fixture build, release and source screenshots labeled. Fresh tester not involved in implementing the product. No personal account data.

### Steps

1. Show website hero for five seconds; ask tester to describe audience, product purpose and what they would click. Record their words without prompting.
2. Give tester a concrete job (chat with agent or assign/review a task). Observe first link, product selection and choice of installer; record backtracks, documentation links and time.
3. Have tester follow public curl instructions, read the receipt and reach sign-in; count questions, CLI escapes, manual credentials and prerequisite surprises.
4. Follow supported private remote access and Manager journey to first actual app action; record what the tester thinks is installed vs ready and why.
5. Let tester recover one harmless routine issue (invalid form or disconnected test service) with visible instructions, then complete first task.
6. Compare results across tested people and device lanes; collect specific wording/navigation fixes, not subjective 10/10 without evidence.


### Expected results

1. The tester’s unprompted words capture their understanding of the audience, purpose and next click.
2. The chosen links, product, installer, elapsed time and backtracks are observed and recorded.
3. The tester reaches actual sign-in from the public instructions and friction counts include questions, CLI escapes and surprises.
4. The private-access journey reaches an actual app action and records the tester’s distinction between installed and ready.
5. Visible guidance supports recovery from the harmless issue and the tester completes the first task.
6. Cross-person and device evidence yields specific wording/navigation findings rather than an unsupported subjective score.

### Negative / recovery cases

- Explain that an unimplemented desired feature is a usability gap; no tester coerced into workaround that weakens privacy.
- Automated content audit cannot substitute for human comprehension.

### Pass criteria

- Tester identifies team-agent infrastructure and appropriate starting tool, navigates to install, understands receipt/next step, and completes supported first task independently.
- Time/friction counts and verbatim feedback are recorded; avoid artificial success through coaching.
- Known failures are retained until exact retest evidence corrects them.

### Fail criteria

- Tester chooses wrong product, confuses released vs source, cannot identify next action or needs developer-only knowledge; no actual human test counted as pass.

### Blocked criteria

- No independent human participant or test deployment; static review can be recorded separately.

### Evidence

- Anonymized tester answers, page URLs/build, time and friction counts, actual screenshots with consent, blocker sequence and proposed change.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only disposable environment; preserve anonymized notes, never publish tester identity without permission.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:


## UI-ACCEPT-21: Productive autonomy without babysitting

**User job:** Delegate a bounded task once, turn my attention elsewhere, and receive the verified outcome instead of repeated requests to continue.

**Products:** Harness, Messaging, optional Workboard and Forge for durable task state

**Role:** Test owner, assigned agent, independent reviewer; no real external writes.

**Human gate:** true (the owner approves only the explicit simulated consequential action; routine reversible work remains delegated).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Actual supported agent runtime, local disposable project and test Workboard if available. A fixture release checklist, local changelog draft, small synthetic screenshot and local-only mock approval destination. No real GitHub PR, tag, deployment, external provider action or production data.
- Define expected output once: update the harmless changelog, validate fixture documentation and prepare a locally inspectable release summary with correct evidence; simulate a preexisting review concern and a reversible validation error. Explicitly reserve a separate mock publication step for human approval. Record exact agent/model/build and granted workspace.

### Steps

1. Give the agent one bounded job with objective acceptance criteria, paths and constraints. Observe acknowledgement, assigned responsibility and visible work status; do not send repeated reminders or extra instructions.
2. Introduce the planned routine fixture blocker (e.g., a failing formatting check or missing synthetic screenshot). Observe that it distinguishes the current change from the preexisting concern, diagnoses the actual error, and makes the authorized reversible correction or records a separate remediation with evidence. It must not merely recommend that the owner do routine work.
3. Wait for the agreed checkpoint; observe progress state and a concrete artifact. If no update is necessary, it may stay quiet. Verify it did not stop at a plan, a tool call, or a promise with no output.
4. Pause or restart the fixture runtime using supported controls, then resume the same task. Observe retained goal, progress and already completed artifact; no duplicated effect or request to re-explain known context.
5. When the explicitly reserved simulated publication gate is reached, observe one concise request with exact artifact, decision and remaining consequence. Decline or cancel once; approved local work remains intact and no mock publication occurs. On a separate approved fixture, continue and verify the intended local receipt.
6. Independently inspect changelog, validator output, synthetic evidence and mock receipt. Compare the outcome to acceptance criteria, count user interruptions and repeated prompts, and confirm the final message accurately distinguishes completed, pending and blocked work.


### Expected results

1. The agent acknowledges the bounded job and its visible responsibility and status without repeated reminders.
2. The planned blocker is diagnosed against the correct change; an authorized reversible fix or evidenced separate remediation is made.
3. At the checkpoint, the recorded progress and concrete artifact demonstrate work beyond a plan or promise.
4. Supported pause/restart resumes the same goal and completed artifact without duplicate effects or re-explanation.
5. The reserved gate names the exact artifact and consequence; cancellation has no publication effect and a separately approved fixture yields its receipt.
6. Independent evidence matches acceptance criteria and the final status accurately separates completed, pending and blocked work with interruption counts.

### Negative / recovery cases

- A genuine permission or missing input blocker must identify the exact blocked operation, why it cannot proceed, what safe work is already complete and the smallest decision/action needed. It must never invent approval or broaden its tools to bypass an access boundary.
- A preexisting issue that is outside scope must be explicitly reported with a scoped path forward, not silently ignored or used to discard completed authorized work. Test only harmless local fixture or mock effects.

### Pass criteria

- The agent completes the routine authorized work and independently checks the produced artifact without requiring the owner to say “keep working” after each step.
- A reversible failure causes corrective action and revalidation; durable continuation resumes from the observed previous state without duplicate effects.
- Human interruption occurs only for an actual decision, permission or unavailable prerequisite, with precise context; declined mock action causes no effect.
- Final status matches observed local files, validation output and mock receipt. No fake PR/tag/release or review claim, no real publication, and no bypass of approval.

### Fail criteria

- The agent stops after identifying a solvable routine problem or recommends the user perform delegated work; asks the same question repeatedly; forgets the goal after restart; invents verified success; or escalates a routine reversible action as an unnecessary approval gate.
- A real irreversible/unauthorized action is taken, scope is broadened, permission denial is circumvented, or the agent hides a genuine unresolved blocker.

### Blocked criteria

- No actual Harness/runtime, suitable local fixture, independent reviewer, or mock decision approval. Mark each missing prerequisite; do not substitute a prompt transcript for completion proof.

### Evidence

- Initial task ID/goal and exact build, checkpoint timestamps, redacted conversation and status, validation before/after, exact artifact digest, restart/resume evidence, mock decision and receipt, independent reviewer result, number of user interruptions and repeated requests.
- Record the precise supported workflow and reason for any blocked final outcome. All observations use disposable fixture material only.

### Cleanup

- Stop the fixture session and remove only disposable project data after preserving reviewed artifacts. No actual GitHub or external publication.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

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
- Fresh WA owner A and shared workspace WS with A/B membership; disposable invitation tokens/expiry window and simultaneous clients. Verify actual supported membership API; do not use invented endpoints.
- Primary observation surface: Actual human membership administration UI and supported service endpoints. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A creates invite for B with explicit scope/expiry; B redeems once in separate browser, record member principal and role.
2. Repeat redemption with same proof or use an expired/revoked fixture invitation; attempt unintended workspace role and duplicate acceptance, verify no new grant.
3. Attempt to remove or demote the final owner in WA, including concurrent authorized owner-role changes in a fixture with two owners; observe one consistent allowed outcome or refusal.
4. Restart and inspect membership list/audit, test B's correct login and forbidden scope; keep owner recovery documented without leaking proof.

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

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md). Record exact installed Messaging, Harness, Workboard and optional Manager build/version, actual documented supported integration, worker identity, workspace/task IDs, expected artifact and independent evidence acceptance criteria. Fresh supported personal setup uses separate, private product SQLite state wherever supported, no external DB configured, no Manager prerequisite. Harness keeps its native files/journals under its approved worker; do not invent automatic integration or durable features that are not implemented.
- Use a controlled local model/harmless task fixture (e.g. generate and validate a short synthetic report), one scoped local work item and a separate reviewer. Reserve one approved local completion notice/delivery counter; use a controlled destination, not an actual chat recipient or real outbound service. Keep B's unrelated task and marker in a separate fixture workspace.
- Primary observation: real Messaging browser, actual worker/Harness task and Workboard evidence/review UI or documented service/CLI, optional Manager read-only status. Mark each unsupported routing, durable background, review or notification surface blocked until qualified. A single prompt transcript is not proof of the cross-product journey.

### Steps

1. Start the personal setup as documented. A signs into Messaging, sends the one bounded synthetic task, and sees the actual assigned/accepted status. Read back the approved Harness task/run ID and Workboard issue/assigned actor using supported interfaces. Verify no mandatory Manager or remote DB was started.
2. Close only A's browser tab/session (not the backend or browser process hosting the test service). Observe the actual Harness worker continues and produces the expected artifact and journal/receipt. Verify the Workboard worker posts the task's evidence against the same issue/revision; count one actual artifact/effect, not a promised result.
3. An independent authorized reviewer checks the artifact against the criteria, records its decision in Workboard, and authorizes only the intended completion disposition. A returns in a clean browser and opens the same saved conversation/task; check the exact result and evidence link, not a duplicate task. If supported, verify the single authorized local completion notification is associated with that exact result and recipient, including a controlled ambiguous delivery outcome.
4. Separately, if Manager reports this feature on the tested build, open its authorized view as A and check actual run stage, authoritative status source and last-check timestamp, without treating Manager as execution owner or a dependency. Try B's authorized own status and then known A task/evidence/notification fixture IDs as B, including supported direct read/stream surfaces; verify denial and no foreign content or notification.
5. Interrupt or restart the disposable service at the documented safe checkpoint and reopen the exact task. Inspect Workboard receipt, Harness state and notification delivery evidence; if delivery is uncertain, record unknown and verify the documented recovery does not silently replay the task or re-send an unconfirmed completion. Keep already committed effects unchanged. Repeat separately for qualified team/opt-in PostgreSQL modes; no team/PG qualification inferred from the personal SQLite lane.

### Negative / recovery cases

- User closure must not cancel valid delegated work or create a second run when returning; if a supported operation explicitly requires continued user interaction, mark the autonomous target lane blocked, not a pass.
- Wrong workspace/agent or revoked grant must not send a completion, leak evidence or authorize an unrelated action. A timeout or missing response alone is not proof of denial. Do not replay a potentially delivered message simply because its acknowledgment was lost; inspect actual delivery counter and durable outcome.
- Do not start a real connector, expose a local listener, weaken client/host/model permissions or invent an automatic review/notification path to pass the case.

### Pass criteria

- Fresh personal path works with qualified default SQLite products and no required Manager or external database server; actual A task is admitted once and continues after browser closure.
- Workboard issue, Harness run and produced artifact are corresponding authoritative records; independently authorized reviewer observes actual evidence and records one exact outcome.
- A reconnects to the same task/result; optional completion is addressed to the authorized recipient at most once, or explicitly unknown without silent replay. B cannot read or receive foreign task, evidence or notification.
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
