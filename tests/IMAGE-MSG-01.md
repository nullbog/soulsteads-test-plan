---
type: "Soulsteads Test Case"
title: "IMAGE-MSG-01: Qualify each packaged Messaging client and preserve a usable Workspace"
description: "Executable Soulsteads test case IMAGE-MSG-01."
tags: ["soulsteads", "test-case", "31-container-installation", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "IMAGE-MSG-01"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 256
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness", "Chat Connector"]
x-soulsteads-role: "Local fixture owner and independent reviewer using a disposable engine and an isolated browser."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "private-terminal", "packaged-client-inventory", "fixture-model", "isolated-product-state"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging"], "variant_lane_prefix": true, "lane_build": true}
x-soulsteads-variants: ["docker-runtime", "docker-harnesses", "docker-harnesses-current", "docker-harnesses-with-soulsteads", "podman-runtime", "podman-harnesses", "podman-harnesses-current", "podman-harnesses-with-soulsteads"]
---

# IMAGE-MSG-01: Qualify each packaged Messaging client and preserve a usable Workspace

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Choose an image with the desired backend, recover an interrupted enrollment and keep conversations on replacement.

**Products:** Agent Messaging, Harness, Chat Connector

**Role:** Local fixture owner and independent reviewer using a disposable engine and an isolated browser.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** docker-runtime, docker-harnesses, docker-harnesses-current, docker-harnesses-with-soulsteads, podman-runtime, podman-harnesses, podman-harnesses-current, podman-harnesses-with-soulsteads

### Preconditions / fixtures

- Use the engine prefix and build target suffix exactly. Run from the Messaging checkout on native Linux. Reserve a unique project, volume and loopback port. Record expected client versions and native notices.
- Use real Chromium, the documented Playwright module and a local synthetic model provider. Run enrollment only through a private terminal with logging disabled.

### Steps

1. Build with `"$engine" build --target "$target" -t "$image" .`. Inspect the installed client list as the image user.
2. Run `sh scripts/smoke-container.sh "$engine" "$image"`. For each bundled image also run `sh scripts/smoke-harness-container.sh "$engine" "$image"`.
3. For bundled clients run `tests/fixtures/browser-container-workspace.mjs` with Node, engine and image, first with `--quickstart`, then with `--recovery`. On minimal runtime verify the setup-only preflight and no missing client is advertised as installed.
4. On current run `node tests/fixtures/browser-container-native-harness.mjs "$engine" "$image" --current`, then `--setup`. On the stable native image omit the option. On the original bundle run `browser-container-workspace.mjs` without an option. On runtime record the refusal of an uninstalled client.
5. Recreate the container, check the saved settings and original transcript or minimal configuration, and inspect request counts.

### Expected results

1. Runtime contains Messaging alone. The bundled image adds Pi, OpenCode and Codex. The current and stable variants additionally contain their selected native Harness revision and distribution notices.
2. CLI configuration checks, saved-directory recovery and headless refusals work offline. Bundled clients initialize as the documented UIDs and Pi settles the fixture tool turn.
3. Enrollment survives interruption, reissuing an unused code invalidates it and the owner can sign in. Repeated quickstart never resets an existing project. Runtime preflight makes no unsupported client claim.
4. The packaged backend completes an actual fixture request. Current exposes reviewed modes and configured effort. Stable reports unsupported mode safely. A minimal image gives a clear unavailable-client result.
5. A new container reuses the original volume, credentials, conversation and profile. No previous prompt is replayed on startup.

### Negative / recovery cases

- Check non-interactive enrollment refusal, an occupied port and a headless empty Workspace. None may report a usable listener or rotate an existing credential.

### Pass criteria

- The selected target supplies exactly its promised runtime and provides a reliable install, restart and recovery path.

### Fail criteria

- A client is missing, an offline check initiates remote traffic, a code is copied to logs, or replacement loses state or dispatches another prompt.

### Blocked criteria

- An architecture-specific client archive, compatible browser, native engine or required build input is unavailable.

### Evidence

- Exact build stage and versions, owner and client checks, sanitized browser observations, request count and original/replacement IDs.

### Cleanup

- Stop only the unique project and remove its disposable volume. Confirm no helper or test process still holds the port.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
