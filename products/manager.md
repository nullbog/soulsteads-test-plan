---
type: "Product Test Surface"
title: "Agent Manager"
description: "Soulsteads test plan concept: Agent Manager."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/manager.md"
---

# Agent Manager

Inventory, health, setup, app links, Software/MCP/Vault.



## PRODUCT-MANAGER-MGR-01: Empty first run

**Related journey:** [MGR-01](../tests/MGR-01.md) (same user capability, independently scoped product check).

**User job:** Add first team tool.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager

**Role:** First-time local Manager owner setting up a team service

**Severity:** P0

### Preconditions / fixtures

- Actual Manager fresh disposable state and supported local install, only local console enrolled; distinguish published v0.2.0 Access key vs newer source enrollment. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start Manager with only itself registered.
2. Sign in with wrong/correct key.
3. Read Overview.
4. Click Register Workboard.

### Expected results

1. The fresh Overview identifies Manager as running and lists only the registered Manager entry.
2. The wrong key receives a usable refusal with documented key-location guidance. The correct key opens the owner view.
3. Overview offers the visible starting actions for Workboard, Software or adding a machine as applicable to the current build.
4. Register Workboard opens Setup for the existing local machine, with the Workboard kind, name, port and app URL shown for review.

### Negative / recovery cases

- Use documented wrong disposable credential, verify useful help and no state disclosure; correct sign-in; cancel Workboard preview and confirm no inventory change.

### Pass criteria

- First-run card says Manager is running and offers Workboard/Software/
  Add machine.
- Setup defaults existing/local/workboard/team-board/7878/app URL.
- Legacy key help says where key file lives.

### Fail criteria

- Empty inventory/filters only.
- Setup defaults east/atlas/generic policy in configured suite.

### Blocked criteria

- Actual running service, documented owner proof or supported Setup UI unavailable; released vs source gap recorded.

### Evidence

- Exact asset digest/source SHA, blank form and error/redacted sign-in, first run Overview/Machines and first-action preview/cancel.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out and stop only disposable Manager after evidence; no real account changes.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MANAGER-MGR-02: Setup generates valid policy

**Related journey:** [MGR-02](../tests/MGR-02.md) (same user capability, independently scoped product check).

**User job:** Register components without hand-editing invalid TOML.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager

**Role:** Owner generating and checking a fixture resource policy

**Severity:** P0

### Preconditions / fixtures

- Actual Manager source/release (distinguish legacy Setup vs newer Software), owned disposable local host, component kind test matrix, no real service mutation. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Setup and enumerate each offered component kind; capture supported choices and exact version
2. Choose fixture machine and each kind in turn; inspect required fields, generated preview and expected operator handoff
3. Run documented check-policy on generated fixture resource; record exact validation outcome and resource identity
4. Repeat supported app URL inputs with/without trailing slash; observe correct normalized target or useful field-specific error
5. Cancel invalid or unwanted preview and confirm existing inventory unchanged
6. For one approved valid fixture preview apply through documented workflow, reload resource and independently verify actual native service rather than merely valid config
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The offered component kinds and Manager build are captured directly from the actual Setup screen.
2. For each offered kind the preview ties the entered fields to the selected machine and names the expected operator handoff.
3. The policy checker accepts the valid fixtures or identifies the exact unsupported kind or invalid resource and field.
4. A supported app address resolves to the intended origin with either slash form, or reports a specific validation problem for that input.
5. Cancel exits the preview and the baseline inventory still matches the saved snapshot.
6. The approved record survives reload with the previewed identity. The native service test supplies separate evidence of actual readiness.
7. The reopened resource still targets the intended machine, and its service identity matches the independent native response. Unsupported handoffs are identified by component.

### Negative / recovery cases

- Supply a documented invalid app URL in the preview, record the named field error and cancel. The Machines inventory still shows the same resource IDs as the pre-preview baseline.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every offered kind produces accepted policy or explicit unsupported explanation
- URL handling and validation identify exact resource/field; no hidden config guessing
- Preview, cancel and resulting approved resource have consistent identity; readiness separate
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- ACP/Computer/Chat Connector/Skillstore Rust or other offered kind generates rejected config
- Generic invalid policy, incorrect target or mutation on cancel
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-kind matrix, redacted preview/check-policy outputs, URL test results, before/after approved fixture resource. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MANAGER-MGR-03: Health truth

**Related journey:** [MGR-03](../tests/MGR-03.md) (same user capability, independently scoped product check).

**User job:** Know what is reachable, observed, controlled, needs setup.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager

**Role:** Operator observing health across the enrolled fixture services

**Severity:** P0

### Preconditions / fixtures

- Actual Manager and owned disposable native fixture services with known registered resource IDs; local profiles and one known unavailable resource; source/release recorded. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Register Workboard, Messaging, Forge, Gateway, Skillstore, Router,
   Homes, Harness.
2. Stop one service, break one path, misconfigure one app URL.
3. Compare Overview, Agents, Machines, Services, Applications.
4. Follow finding fix links.

### Expected results

1. Each fixture component appears under its exact inventory identity and associated machine or app link.
2. The stopped service, unreadable path and invalid URL each show their own detectable condition.
3. All applicable views agree on the affected resource and distinguish native reachability from systemd control or an observation.
4. Each finding leads to guidance for the actual failed resource or configuration field with a concrete next action.

### Negative / recovery cases

- Stop only approved fixture service or change benign fixture path through documented workflow; verify status difference, restore original state and native first operation.

### Pass criteria

- Health consistent across pages.
- Finding explains missing/unreadable/unconfigured path.
- Services distinguishes reachable from systemd-controlled.

### Fail criteria

- Overview Need attention while Applications green with no explanation.
- Path unavailable with TCP open and no reason/fix.

### Blocked criteria

- Required native test service/host/role unavailable; observe supported lanes only, no real remote operations.

### Evidence

- Known service/resource IDs and actual native state, Overview/Agents/Machines/Services/Applications comparisons before/outage/recovery, timestamps and findings.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Restore fixture configuration/service and remove only disposable enrollments if needed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MANAGER-MGR-04: Native app handoff

**Related journey:** [MGR-04](../tests/MGR-04.md) (same user capability, independently scoped product check).

**User job:** Open team tools from Manager.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Model Router

**Role:** Manager owner opening a registered native app with its documented account

**Severity:** P1

### Preconditions / fixtures

- Local and authorized optional remote test Manager, real supported native apps registered with known host/product URLs and disposable independent accounts. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. In Manager Applications inspect Workboard, Messaging, Forge, Gateway, Skillstore and Router entries where actual fixture services are ready; record exact registered identity
2. Select each entry and inspect expected target, host, scope and sign-in requirement before opening
3. Follow launch link, verify actual native app origin and role/project/object where applicable; complete only documented native login or supported explicit app binding
4. Refresh and sign out of native app; reopen through Manager and compare native versus Manager session state
5. On approved remote device repeat launch using documented private route; confirm it reaches server rather than client-local localhost
6. Stop one test native service, observe accurate status, restore and return to Manager without losing inventory
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. Each ready fixture application's list entry identifies the exact registered object and native product in the tested build.
2. The launch action exposes the intended host or origin and the documented app-specific access or sign-in requirement.
3. The link reaches the actual native origin and intended supported role, workspace or object after the documented native login.
4. Refresh and native sign-out follow the native session rules. Returning through Manager reflects the observed Manager and app identities independently.
5. From the approved remote device the documented private route reaches the server's native service and produces the expected fixture response.
6. The stopped service is shown as unavailable or stale. After restoring it, Manager retains the same inventory item and the native app is reachable again.
7. A fresh launch starts from the same inventory object and resolves to the recorded native service. Manager availability and native sign-in have separate observations.

### Negative / recovery cases

- Stop one disposable native service and try its documented launch. Record the unavailable result for that app, then restore it and confirm the same registered entry reaches its native sign-in screen.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Correct native app and origin; separate sign-in and documented integrations clear
- Role/project context preserved only where designed; no assumed universal SSO
- Unavailable app and remote target behavior reflect real native state; recovery returns same resource
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Wrong app/host or client-local localhost link; hidden secondary sign-in
- False healthy status or unexpected credential reuse
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Registered app/target matrix, actual native identity and sign-in/out screenshots, remote lane and outage/recovery. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MANAGER-MGR-05: Software, MCP, Vault

**Related journey:** [MGR-05](../tests/MGR-05.md) (same user capability, independently scoped product check).

**User job:** Install/check tools and store secrets safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager

**Role:** Local owner inspecting software, MCP enrollment and Vault setup

**Severity:** P1

### Preconditions / fixtures

- Actual Manager with one owned test host, exact source Software or released Setup lane, approved local staged fixture asset/receipt where supported, empty MCP Registry and disposable Vault with dummy credential. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open Software with one local machine.
2. Check local installs.
3. Open MCP Registry empty state.
4. Create Vault passphrase.

### Expected results

1. Software displays the single local machine as the applicable target and distinguishes catalog versions from installed state.
2. The installed check reports actual local versions or missing product status for that target.
3. An empty MCP Registry explains that no entries are enrolled and offers the documented next action.
4. Vault setup confirms both passphrase fields, shows the consequence of losing it and completes fixture initialization when valid.

### Negative / recovery cases

- Cancel staged install/credential preview, inspect unchanged state; verify ordinary mismatched passphrase feedback without storing real secret, correct then lock/unlock. Unsupported MCP capability not assumed from observed port.

### Pass criteria

- Catalog snapshot vs installed version labeled.
- One-machine check prerequisite defaulted/explicit.
- MCP empty state gives enrollment next step.
- Vault has confirm passphrase and loss warning.

### Fail criteria

- Check buttons disabled with unclear prerequisite.
- MCP observation implies protocol verification.
- Vault passphrase typo can lock credentials.

### Blocked criteria

- Supported staged archive/service, local Vault fixture or MCP test server unavailable; no production credentials or claimed released feature based on source.

### Evidence

- Catalog vs actual installed version/path/checksum, MCP observation vs verification, Vault blank/locked/unlocked UI, dummy label only and cancel receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Lock test Vault, remove only dummy entries with fixture owner authorization, stop test services.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
