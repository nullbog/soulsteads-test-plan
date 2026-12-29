---
type: "Soulsteads Test Case"
title: "MSG-SETTINGS-04: Review native provider and directory boundaries after first use"
description: "Executable Soulsteads test case MSG-SETTINGS-04."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-SETTINGS-04"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 253
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness"]
x-soulsteads-role: "Enrolled owner, host fixture operator and independent reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["owner-session", "approved-provider-presets", "approved-directory-choices", "two-browser-sessions"], "required_roles": ["owner", "operator", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime"]}
x-soulsteads-variants: ["generated", "host-managed"]
---

# MSG-SETTINGS-04: Review native provider and directory boundaries after first use

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Change an eligible native provider choice or agent directory from ordinary settings without silently rebinding an existing conversation.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner, host fixture operator and independent reviewer.

**Human gate:** true (review the exact host-approved endpoint and directory before applying).

**Automation class:** browser

**Severity:** P1

**Variants:** generated, host-managed

### Preconditions / fixtures

- Prepare separate generated and host-managed native profiles, an existing completed chat and distinct host-approved local model destinations and directory choices where supported. Record identities, original bindings, request counters, an unavailable directory and a second browser with an older revision. No arbitrary host path or external provider is needed.
- For `generated`, use the reviewed replacement flow pinned to its approved endpoint. For `host-managed`, enroll distinct reviewed presets and directory labels through the documented host configuration. Where the generated profile has a host-managed directory, use a separate eligible directory fixture for steps 3–5 and identify it separately; do not assume both forms expose the same editor.

### Steps

1. Sign in after onboarding, open **Configuration → Model and endpoint** and inspect the selected model, destination, available choice and existing chat binding.
2. For the selected profile variant, cancel a model/preset edit, then choose a different eligible reviewed model or host-approved preset and save through its native flow. Inspect the original chat and provider request counters before restart.
3. Open **Agent directory**, select a different approved label and review its detected type and confirmation when required. Cancel once, then save the supported choice.
4. Attempt an arbitrary or unavailable directory, stale revision, changed host approval and integration-key model-credential action as independent negative controls.
5. Restart and explicitly open a new chat. Send one synthetic prompt and inspect the actual endpoint/model and working directory using independent fixture markers.
6. Reopen the original chat and inspect its recorded binding and transcript. Restore the original reviewed selection if a new conversation cannot resume the prior binding.

### Expected results

1. Normal settings distinguish the generated pinned profile from a host-managed preset list and expose only the eligible choices.
2. Cancel causes no change. Save stages only an approved choice and does not contact a provider. An existing conversation remains attached to its original profile or endpoint; generated profiles cannot silently select an unreviewed endpoint.
3. The chosen directory must be host-approved; an unconfirmed detected type needs explicit confirmation. Saving reports restart requirements without browsing arbitrary filesystem paths or relocating old transcripts.
4. Invalid, unavailable, stale or no-longer-approved choices and unauthorized credential actions do not mutate the saved configuration or broaden authority.
5. The new chat uses the reviewed endpoint/model and directory only when the selected build supports that combination; an actual response and backend working-directory marker, not the saved badge, establish it.
6. Original history remains intact and bound to its prior configuration; a mismatch is surfaced with recovery or a new chat rather than silently rebinding the old session.

### Negative / recovery cases

- Remove an approved fixture directory after staging and verify the documented refusal or recovery rather than granting a replacement path. Restore only the disposable original configuration.
- For a generated profile whose directory is host-managed, record that restriction and test a separate eligible directory choice rather than assuming a browser can change it.

### Pass criteria

- The actual variant's permitted provider and directory controls preserve approval, revision and existing-session boundaries across restart.

### Fail criteria

- The browser writes an unapproved destination or arbitrary path, stale state overwrites a newer save, a private credential is returned, or an old chat is silently rebound.

### Blocked criteria

- A variant lacks the supported editor, approved presets or directory choices, compatible model, owner session or independent fixture marker. An advertised missing control is a target failure.

### Evidence

- Profile/build identities, sanitized configuration and revision outcomes, masked UI captures, request counts and old/new binding digests; no keys, real addresses or private paths.

### Cleanup

- Restore only the disposable baseline, stop fixture services and remove temporary sessions, credentials and directories.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
