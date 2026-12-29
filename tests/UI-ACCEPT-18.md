---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-18: One real team job from Manager to shared reviewed work"
description: "Executable Soulsteads test case UI-ACCEPT-18."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-18"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 232
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Website", "Manager", "Messaging", "Harness", "Workboard", "optional Router/Skillstore/Forge/Gateway/Home/Computer"]
x-soulsteads-role: "First-time owner, worker, independent reviewer; authorized private test phone."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["private-ssh", "private-https"], "required_receipts": ["install-lane-qualified", "manager-private-route", "team-roles-qualified", "phone-device-qualified"], "required_roles": ["owner", "worker", "reviewer"], "physical_phone_required": true, "required_build_keys": ["manager", "messaging", "workboard", "agent-runtime"], "min_builds": 4}
---

# UI-ACCEPT-18: One real team job from Manager to shared reviewed work

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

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
