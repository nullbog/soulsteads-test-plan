---
type: "Test Journey"
title: "Check configuration before starting services"
description: "Exercise private Router service installation and Messaging configuration diagnostics with disposable settings."
tags: ["soulsteads", "test-plan", "journeys", "configuration"]
timestamp: "2026-12-29T19:54:00Z"
x-soulsteads-path: "journeys/41-configuration-checks.md"
---

# Check configuration before starting services

Run the commands in the corresponding product checkout. Use a clean test account and synthetic settings. Record each operating system or feature set separately. Neither case needs a live chat account or a registered service.

## ROUTER-SERVICE-01: Stage a private user service with a long temporary path

**User job:** Confirm that Router stages the correct service file with private permissions on the operator’s platform.

**Products:** Model Router

**Role:** Local operator and independent reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** linux, macos

### Preconditions / fixtures

- Use a native non-root host for the selected variant, Python 3.9 or later, a locked Router build and a short private directory under the canonical system temporary directory. Keep the real home and desktop service manager out of the test.
- Prepare a second private temporary directory with a resolved path 58 to 60 ASCII bytes long. Supply a harmless unused configuration path through `SOULSTEADS_ROUTER_CONFIG` to the CLI fixture only. Record the initial service inventory and the absence of that configuration file.

### Steps

1. Run `cargo build --locked` and `python3 -B tests/service_install_validation.py --binary target/debug/soulsteads-router` with a short temporary root.
2. Run `python3 -B tests/service_app_cli.py target/debug/soulsteads-router` once with the short root and again with the long root as `TMPDIR`. Check the invalid arguments, setup and installation results.
3. Inspect the CLI fixture’s checks of the generated unit and every created parent inside the disposable home under umask 0002. Compare the dashboard port with the port reserved for inference.
4. In a separate disposable private home, use `setup init` with an absolute configuration directory whose resulting control socket path exceeds the native limit. Repeat with a short configuration directory and a free loopback port.
5. With the ordinary host temporary directory, run `python3 -B tests/operator_key_onboarding.py target/debug/soulsteads-router` and `python3 -B tests/audio_http.py`. Compare the service inventory and the unused configuration path with their initial state.

### Expected results

1. The locked build and installer validation pass. Preview leaves the fixture empty. A second installation and a symlink at the destination are refused without replacing the existing file or modifying the symlink target.
2. Both runs reject zero and duplicate ports, a relative setup path, unknown options and incomplete service commands. Setup and installation succeed under a short, resolved private home regardless of the caller’s temporary path.
3. Linux stages `.config/systemd/user/soulsteads-router.service`. macOS stages `Library/LaunchAgents/org.soulsteads.router.plist` with label `org.soulsteads.router`. The file declares the requested dashboard port, distinct from inference. Neither the unit nor its created parents are symlinks or writable by group or others.
4. The excessively long socket path is refused with guidance to shorten the configuration or key store path. The short path succeeds. No relaxation of the runtime path check is needed.
5. Operator onboarding and audio pass with local peers. No real service is enabled, started or replaced. The unused configuration file remains absent.

### Negative / recovery cases

- Distinguish the caller’s long temporary path from a deliberately invalid socket path. A test that passes only by accepting an invalid socket path fails the case.

### Pass criteria

- All five observations hold on the recorded native host, including the correct unit and the negative control.

### Fail criteria

- A valid fixture fails during setup, an invalid path is accepted, the wrong unit is checked, permissions are too broad, or a real service or home changes.

### Blocked criteria

- Record the variant as blocked when the native runner, local loopback sockets or isolated account is unavailable. A Linux run with a long path gives no macOS result.

### Evidence

- Native OS and architecture, Router build, test revision, resolved path lengths, exit codes, file kind, mode checks, port comparison and redacted before/after observations. Exclude operator keys and enrollment codes.

### Cleanup

- Stop only fixture processes and delete the temporary homes, paths and policies. Confirm the initial service inventory is intact.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-CONFIG-01: Check chat settings and diagnose invalid configuration privately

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
