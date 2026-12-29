---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-17: Harness terminal and non-web component first use"
description: "Executable Soulsteads test case UI-ACCEPT-17."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-17"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 231
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness", "Home", "ACP", "Chat Connector", "Forge Plugins"]
x-soulsteads-role: "Local operator/developer; actual terminal, test model fixture."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-17: Harness terminal and non-web component first use

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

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
