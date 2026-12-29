---
type: "Soulsteads Test Case"
title: "MSG-CONFIG-01: Check chat settings and diagnose invalid configuration privately"
description: "Executable Soulsteads test case MSG-CONFIG-01."
tags: ["soulsteads", "test-case", "41-configuration-checks", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-CONFIG-01"
x-soulsteads-source: "journeys/41-configuration-checks.md"
x-soulsteads-phase: "41-configuration-checks"
x-soulsteads-order: 313
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Local operator and independent reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["locked-feature-build", "disposable-chat-settings", "local-request-counters"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector"]}
x-soulsteads-variants: ["default", "reduced"]
---

# MSG-CONFIG-01: Check chat settings and diagnose invalid configuration privately

Source: [journeys/41-configuration-checks.md](../journeys/41-configuration-checks.md)

**User job:** Validate saved chat and approval settings before starting Messaging, then correct a bad setting without exposing private values.

**Products:** Agent Messaging, Chat Connector

**Role:** Local operator and independent reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** default, reduced

### Preconditions / fixtures

- Use a locked Messaging checkout with the reviewed Chat Connector version and checksum. Use separate Cargo output directories per variant. Add `--no-default-features` to the reduced build and test commands.
- Use a private empty home and project, no inherited provider settings, synthetic markers for file contents and environment references, and local request counters. Keep all providers disconnected.

### Steps

1. Run `cargo test --locked --test explicit_config` for the chosen feature set. From the private empty directory run the matching binary with `--check-config`, then repeat with `--config` pointing to a missing file.
2. Exercise the malformed JSON, duplicate key, invalid field type and invalid backend fixtures through `--check-config`, `--check-startup` and `--serve`. Compare explicitly selected and automatically discovered files and their before/after bytes.
3. Check the six disabled provider blocks from `config_check_recognizes_chat_controls_and_keeps_connector_references_private`. Include interactive permissions and Harness file approvals on each provider, Matrix questions, Matrix and WhatsApp native approvals, and Discord command IDs.
4. Enable Discord with an unset environment reference for the native command guild. Check it, then exercise a Discord configuration with only a file token, a blank environment token and finally a valid synthetic environment token. Run only the configuration check for the valid input.
5. Exercise the missing Telegram, Slack and Mattermost credentials and invalid Mattermost URL controls. Repeat with a valid loopback Mattermost fixture, then add an unknown extension setting and inspect the warning. Compare the local request counters.

### Expected results

1. The integration suite passes on the selected build. Implicit absence permits defaults. An explicitly missing file returns failure without a success message.
2. Each malformed file is refused before startup. Startup diagnostics identify the configuration phase and load or resolution error. Standard output stays empty and neither the private marker nor private filename appears. The original bytes are unchanged.
3. The check succeeds without an additional-settings warning. All six provider blocks are recognized even on the reduced build. No chat connection is required.
4. An unset reference fails with an actionable diagnostic and no private variable name. The file-only and blank token inputs fail with guidance to set the effective Discord token. A valid synthetic environment token passes without exposing its value.
5. Each incomplete configuration identifies the missing prerequisite or URL format privately. Valid Mattermost settings pass. The unknown extension produces a generic warning and remains accepted. No provider request or backend invocation occurs.

### Negative / recovery cases

- Compare the known native settings with an intentionally unknown field. Suppressing all warnings would hide the unknown field. Repeat the check after replacing an invalid input with an empty JSON object.

### Pass criteria

- Each failure is actionable and private. The corrected inputs pass and the selected build performs no provider or agent work during preflight.

### Fail criteria

- An invalid file starts work, a known setting is misclassified, an unknown field is silently ignored, a private value is disclosed, or a configuration check changes its input.

### Blocked criteria

- Record a missing locked dependency, wrong feature build or unavailable isolated fixture as blocked. A passing default build cannot establish reduced-build behavior.

### Evidence

- Messaging and Connector revisions, registry digest, Cargo flags, test and exit counts, marker-presence booleans, unchanged-file checks, warning categories and before/after request counters. Exclude raw fixture contents.

### Cleanup

- Remove the disposable project, home, fixture environment and counters. Leave installed profiles and provider accounts unchanged.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
