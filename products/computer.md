---
type: "Product Test Surface"
title: "Agent Computer"
description: "Soulsteads test plan concept: Agent Computer."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/computer.md"
---

# Agent Computer

Persistent Linux workspace and browser preview/control.



## PRODUCT-COMPUTER-COMP-01: Prerequisite guidance

**Related journey:** [COMP-01](../tests/COMP-01.md) (same user capability, independently scoped product check).

**User job:** Start persistent agent workspace.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Computer

**Role:** Linux operator qualifying prerequisites on a disposable host

**Severity:** P0

### Preconditions / fixtures

- Supported disposable host for Computer, separate fixture lacking documented engine, exact binary SHA; preapproved rootless engine and test image only. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read current release quickstart, identify CLI-only install versus host runtime prerequisites; compare with actual supported OS
2. Run documented doctor on fixture lacking Podman/Docker or supported engine; capture precise diagnosis and next step without changing permissions
3. Try a benign misspelled subcommand and documented help flags; verify usage and argument guidance rather than treating help as workspace name
4. On supported preapproved engine fixture load documented test image via owner-approved route; repeat doctor and verify requirement satisfied
5. Create disposable workspace using documented name and write/read harmless report; confirm actual workspace first use; viewer guest browser separately tested
6. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The released quickstart distinguishes installing the CLI from providing the supported OS, host engine and image prerequisites.
2. Doctor identifies the missing engine or image and gives a documented operator next step without changing host permissions.
3. The typo returns command usage and the help flags return help, with no workspace created for either input.
4. After loading the approved image on the supported fixture, doctor reports the engine and image requirements satisfied.
5. The disposable workspace successfully writes and reads the exact report bytes. Any guest viewer evidence is identified separately from the CLI check.
6. Reopening the same workspace returns its original report and workspace identity. The CLI result makes no claim about unaudited guest integrations.

### Negative / recovery cases

- Run doctor on the designated fixture with no supported engine. It identifies the missing runtime before workspace creation. After restoring the documented engine and preloading the approved image, require both a healthy doctor result and successful file readback.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Doctor gives concrete supported engine/image prerequisite and safe next step
- Invalid command and help show relevant usage without unexpected state creation
- Actual workspace operation corroborates positive doctor; missing runtime blocked honestly
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Missing runtime named without actionable recovery; help treated as workspace name
- Healthy doctor/package incorrectly claimed browser or workspace success; advice weakens host isolation
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact binary and host/engine, sanitized doctor/help and correction output, actual workspace/file proof. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-COMPUTER-COMP-02: Report survives chat

**Related journey:** [COMP-02](../tests/COMP-02.md) (same user capability, independently scoped product check).

**User job:** Agent creates report; human retrieves tomorrow.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Computer

**Role:** Workspace operator and viewer owner verifying handback

**Severity:** P0

### Preconditions / fixtures

- Supported actual Linux host/container engine with approved preloaded disposable image; actual guest browser/desktop separately supported, harmless CSV/report and dedicated workspace. No public viewer. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Init/start workspace.
2. Import CSV/input.
3. Agent creates report.
4. Stop workspace.
5. Restart and open report/viewer.
6. Take browser control and hand back.

### Expected results

1. The workspace initializes and starts with the expected name and running state.
2. The input file is visible in the workspace with the expected name and contents.
3. The report exists at the intended location and contains the result derived from the imported input.
4. Stopping changes the workspace lifecycle state and retains the persistent workspace data.
5. Restart and viewer access reopen the same report with identical contents through the documented private session scope.
6. The viewer shows the active controller when the human takes control and again after handback.

### Negative / recovery cases

- Close viewer during explicit human control and verify documented state remains safe; restore viewer and return control through supported UI. If guest browser unsupported, no new tab/mock substituted.

### Pass criteria

- Files persist after stop/session loss.
- Viewer key private/session-bound.
- Control owner explicit at all times.

### Fail criteria

- Closing viewer silently returns/changes control.
- Report location unknown after session ends.

### Blocked criteria

- Missing engine/image or actual managed guest launch, unavailable desktop/viewer or optional KVM; assess workspace persistence independently.

### Evidence

- Workspace ID, input/report checksum before/after restart, actual viewer screenshot, same session/tab identity and ownership before/after handback, engine/browser provenance.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Explicitly return control and stop/remove only disposable workspace once evidence retained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
