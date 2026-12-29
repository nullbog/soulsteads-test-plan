---
type: "Soulsteads Test Case"
title: "WEB-MODE-04: Real browser action in each service"
description: "Executable Soulsteads test case WEB-MODE-04."
tags: ["soulsteads", "test-case", "32-web-ui-controls", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "WEB-MODE-04"
x-soulsteads-source: "journeys/32-web-ui-controls.md"
x-soulsteads-phase: "32-web-ui-controls"
x-soulsteads-order: 257
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Workboard", "Skillstore", "Forge", "Gateway", "Model Router"]
x-soulsteads-role: "Product owner/operator plus an independent reviewer or scoped client where the selected product requires one."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "docker", "podman"], "required_receipts": ["native-auth", "browser-controls", "first-real-operation", "private-product-state"], "required_roles": ["owner", "reviewer"], "required_build_keys": [], "variant_build": true}
x-soulsteads-variants: ["workboard", "skillstore", "skillstore-python", "forge", "gateway", "router"]
---

# WEB-MODE-04: Real browser action in each service

Source: [journeys/32-web-ui-controls.md](../journeys/32-web-ui-controls.md)

**User job:** Complete a harmless core task in the native browser UI after re-enabling it, and verify the actual result.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router

**Role:** Product owner/operator plus an independent reviewer or scoped client where the selected product requires one.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** workboard, skillstore, skillstore-python, forge, gateway, router

### Preconditions / fixtures

- Use fresh disposable state and the exact variant's native browser interface, with UI enabled and an authorized fixture identity. Record source or image digest. All actions are local, benign and limited to synthetic resources; never use real accounts or external destinations.
- Workboard: owner and worker/reviewer fixture identities with an empty test project. Skillstore Rust and Python: separate registries, harmless test skill package and distinct submitter/reviewer credentials. Forge: private home, dedicated PostgreSQL and documented no-model example. Gateway: test workload, operator and a controlled pending decision with no external effect. Router: supported authenticated operator console, disposable policy and deterministic local backend; do not infer inference from a health badge.
- The action for each variant is explicit: Workboard creates an issue; each Skillstore server submits and independently reviews a fixture skill; Forge runs a no-model workflow; Gateway denies a benign pending fixture request; Router applies an approved fixture-only alias or policy change and verifies a harmless request. If the exact build has no supported browser action, record the target gap rather than substituting an API-only success.

### Steps

1. Open the actual enabled UI and complete its native sign-in. Identify the account or role, selected fixture and available primary action from the browser.
2. Open the selected variant's core action and inspect its target and required fields. Cancel once before submission and check the fixture's existing source state.
3. Perform the variant-specific action listed in the fixtures exactly once: create the issue, submit and review the skill, run the workflow, deny the pending request, or apply the reviewed Router fixture change and send the harmless request.
4. Read the actual result in the owning native view: exact issue ID; skill version/review; run and report; decision/receipt; or alias/policy and deterministic response marker, respectively.
5. Refresh or reopen the native view, then restart the relevant test service with the same state where the product documents persistence. Compare the result with its owning API or durable source, and distinguish transient execution from durable state.
6. Sign out and verify the normal login boundary. Repeat independently for both Skillstore implementations and each other variant, recording unsupported target functionality separately.

### Expected results

1. The correct product, fixture and authorized native role are visible after normal sign-in.
2. The UI identifies the intended target and inputs; cancel leaves its source state unchanged.
3. Exactly one supported fixture action completes with the appropriate separate reviewer or operator decision; a missing browser capability is reported as a gap.
4. The native UI and actual result identify the same issue, reviewed skill version, Forge report, Gateway denial or Router marker for the selected variant.
5. The durable record survives a supported restart and matches its source; a process status, scheduler entry or health indicator alone is not treated as the action's result.
6. Sign-out returns to the product's documented access boundary and each implementation has separate, redacted evidence.

### Negative / recovery cases

- Trigger one ordinary missing or invalid required field where supported; verify useful feedback and no duplicate or partial effect, then correct it. Gateway denial must not cause the synthetic downstream effect.
- No real model provider, external message, third-party account or uncontrolled write is used. A browser feature not offered by the build is a recorded target gap, not an invitation to invent a control.

### Pass criteria

- The chosen variant's real state-changing browser action, its actual result and the documented persistence or session boundary are independently observed.
- Cancel and invalid input do not mutate the fixture; roles and credentials stay scoped.

### Fail criteria

- A mock screenshot, API call alone, health badge or imported definition is presented as a completed native action; wrong role, duplicate effect, lost state or unauthorized action occurs.

### Blocked criteria

- The selected build, supported browser action, role, fixture backend, isolated database or required reviewer is unavailable. Separately mark an advertised but missing browser control as a target failure.

### Evidence

- Exact product/build and variant, role, sanitized browser captures, before/after source IDs and actual result or receipt. Never include credentials, real skill content or private data.

### Cleanup

- Stop the test services, revoke fixture credentials where supported and dispose only of their isolated records, databases and volumes after evidence is retained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
