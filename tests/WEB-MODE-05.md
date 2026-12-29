---
type: "Soulsteads Test Case"
title: "WEB-MODE-05: Real action in Workspace, Manager and local viewers"
description: "Executable Soulsteads test case WEB-MODE-05."
tags: ["soulsteads", "test-case", "32-web-ui-controls", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "WEB-MODE-05"
x-soulsteads-source: "journeys/32-web-ui-controls.md"
x-soulsteads-phase: "32-web-ui-controls"
x-soulsteads-order: 262
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Messaging", "Chat Connector", "Agent Manager", "Agent Computer"]
x-soulsteads-role: "Workspace owner, fixture chat sender, Manager owner and authorized Computer viewer, selected independently per variant."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "docker", "podman"], "required_receipts": ["native-auth", "browser-controls", "first-real-operation", "private-product-state"], "required_roles": ["owner", "reviewer"], "required_build_keys": [], "variant_build": true}
x-soulsteads-variants: ["messaging", "chat-connector", "manager", "computer"]
---

# WEB-MODE-05: Real action in Workspace, Manager and local viewers

Source: [journeys/32-web-ui-controls.md](../journeys/32-web-ui-controls.md)

**User job:** Exercise each exceptional UI through a real, bounded fixture action without assuming a shared login or a production web server.

**Products:** Messaging, Chat Connector, Agent Manager, Agent Computer

**Role:** Workspace owner, fixture chat sender, Manager owner and authorized Computer viewer, selected independently per variant.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** messaging, chat-connector, manager, computer

### Preconditions / fixtures

- Messaging: disposable signed-in Workspace and deterministic local mock agent. Chat Connector: its documented local WebChat developer fixture with synthetic room/actor. Manager: private local state, native owner sign-in and a benign test resource eligible for the supported registration flow. Computer: disposable workspace, managed browser with local fixture page, private viewer key and an authorized synthetic agent session.
- Selected action: Messaging sends a unique harmless prompt and receives a fixture reply; Chat Connector submits a local fixture message and sees its response; Manager registers a harmless local fixture resource through a supported review/apply flow; Computer takes control of the actual managed browser, edits harmless fixture text and explicitly returns control. No external chat provider, real machine or third-party destination is used.

### Steps

1. Start the selected variant by its documented explicit or default path and open the real browser interface; sign in or provide private viewer proof where required. Identify the actual role, selected workspace or fixture and relevant listener.
2. Open the supported action and inspect its target and authority. Cancel or back out once where the product provides a confirmation, then verify that no fixture mutation occurred.
3. Complete the variant's selected action once: send the local prompt, submit a WebChat fixture message, approve the local Manager registration, or take over and edit the managed Computer tab before explicitly returning control.
4. Inspect the actual resulting reply/transcript, registered resource, or same-tab changed content and agent control state. Compare the visible result to the fixture's source rather than assuming a click succeeded.
5. Refresh, reopen or restart only as documented for that variant; verify durable state when supported and label the Chat Connector in-memory fixture and any viewer session continuity accurately.
6. Sign out or close the authorized viewer and restore the test fixture. Record each variant independently and treat unsupported UI actions or missing dependencies honestly.

### Expected results

1. The browser shows the intended product, native identity and actual selected fixture; Computer's viewer is opened only after its explicit opt-in and proof.
2. The selected action identifies its scope and target, and cancellation or backing out has no unintended effect.
3. The bounded action produces one real local submission, approved registration or explicit same-browser takeover/edit/handback, as appropriate to the variant.
4. Messaging and WebChat show the expected synthetic reply; Manager shows the exact registered resource; Computer shows the changed content in the same managed tab and restored agent control.
5. Supported durable state remains after restart, while in-memory fixture or browser-session behavior is reported only according to the documented lifecycle.
6. Native sign-out/viewer closure enforces its own boundary, and each variant's real evidence or specific gap is recorded separately.

### Negative / recovery cases

- Use a harmless invalid field or canceled preview when available, and verify no extra submission or registration. Closing the Computer viewer during takeover must follow its documented safe state before explicit handback.
- Do not transmit prompts to real providers, grant real machine access, or substitute an unrelated browser tab for the managed session.

### Pass criteria

- The selected exceptional product completes its actual fixture action in its native UI with correct identity, scope and observable result.

### Fail criteria

- A click without a result is counted as success, an external message or unintended registration occurs, or Computer control silently returns to the agent.

### Blocked criteria

- The documented local UI action, fixture backend, owner role, managed browser or supported runtime is unavailable. Record a missing advertised browser action as a target gap.

### Evidence

- Redacted browser captures, build/variant, fixture action and source result, role, session/control state and persistence observations; no credentials or private content.

### Cleanup

- Stop and dispose of only the test services, fixture messages, workspace and local registrations after retaining sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
