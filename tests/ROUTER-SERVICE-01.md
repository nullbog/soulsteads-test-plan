---
type: "Soulsteads Test Case"
title: "ROUTER-SERVICE-01: Stage a private user service with a long temporary path"
description: "Executable Soulsteads test case ROUTER-SERVICE-01."
tags: ["soulsteads", "test-case", "41-configuration-checks", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "ROUTER-SERVICE-01"
x-soulsteads-source: "journeys/41-configuration-checks.md"
x-soulsteads-phase: "41-configuration-checks"
x-soulsteads-order: 312
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Model Router"]
x-soulsteads-role: "Local operator and independent reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["native-runner-and-service-baseline", "isolated-short-and-long-paths", "loopback-fixture-ports"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["router"]}
x-soulsteads-variants: ["linux", "macos"]
---

# ROUTER-SERVICE-01: Stage a private user service with a long temporary path

Source: [journeys/41-configuration-checks.md](../journeys/41-configuration-checks.md)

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
