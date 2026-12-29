---
type: "Soulsteads Test Case"
title: "PRODUCT-MESSAGING-MSG-03: Connector configuration"
description: "Executable Soulsteads test case PRODUCT-MESSAGING-MSG-03."
tags: ["soulsteads", "test-case", "messaging", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MESSAGING-MSG-03"
x-soulsteads-source: "products/messaging.md"
x-soulsteads-phase: "messaging"
x-soulsteads-order: 202
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-MESSAGING-MSG-02"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-products: ["Messaging"]
x-soulsteads-role: "Configuration operator choosing an agent backend and connector"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MESSAGING-MSG-03: Connector configuration

Source: [products/messaging.md](../products/messaging.md)

Depends on: [PRODUCT-MESSAGING-MSG-02](PRODUCT-MESSAGING-MSG-02.md)

**Related journey:** [MSG-03](../tests/MSG-03.md) (same user capability, independently scoped product check).

**User job:** Connect Telegram/Slack/Discord/Matrix/Mattermost/WhatsApp/web.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging

**Role:** Configuration operator choosing an agent backend and connector

**Severity:** P1

### Preconditions / fixtures

- Actual Messaging current build and disposable config, one dedicated approved provider test account only if real connector lane authorized; inspect all advertised connector states including limited ones. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open Configuration.
2. Inspect each connector state.
3. Start setup for one connector.
4. Change backend/model defaults and save.

### Expected results

1. Configuration opens on the actual agent or workspace settings and identifies which connector section is being edited.
2. Connector rows distinguish built-in, disabled and setup-required states with understandable actions.
3. The selected connector opens its own setup flow and labels the fields and prerequisites for that connector.
4. Saving a valid change confirms the chosen active backend and model on the settings or associated chat surface.

### Negative / recovery cases

- Use harmless missing/invalid required field and verify actionable refusal/no false connected status; correct fixture privately, verify actual first local or approved official-client reply after save. Distinguish restart vs live apply.

### Pass criteria

- Needs setup/off/built-in states are clear.
- Configure buttons have contextual accessible names.
- Save result and active backend are visible.

### Fail criteria

- Duplicate Configure/Save labels with no context.
- Saved backend differs from chat header without explanation.

### Blocked criteria

- Dedicated provider approval/account, supported connector or test backend unavailable; configuration/simulator does not prove official delivery.

### Evidence

- Actual config state/screens with credential fields blank/redacted, chosen backend and save receipt, visible active chat identity and actual official-client round trip if authorized.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Disconnect/remove only test configuration with owner consent; never revoke real credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
