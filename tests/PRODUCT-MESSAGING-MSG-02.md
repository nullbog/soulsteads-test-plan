---
type: "Soulsteads Test Case"
title: "PRODUCT-MESSAGING-MSG-02: Stop, approval, and attention"
description: "Executable Soulsteads test case PRODUCT-MESSAGING-MSG-02."
tags: ["soulsteads", "test-case", "messaging", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MESSAGING-MSG-02"
x-soulsteads-source: "products/messaging.md"
x-soulsteads-phase: "messaging"
x-soulsteads-order: 201
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-MESSAGING-MSG-01"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MESSAGING-MSG-02: Stop, approval, and attention

Source: [products/messaging.md](../products/messaging.md)

Depends on: [PRODUCT-MESSAGING-MSG-01](PRODUCT-MESSAGING-MSG-01.md)

**Related journey:** [MSG-02](../tests/MSG-02.md) (same user capability, independently scoped product check).

**User job:** Interrupt or approve agent action safely.

### Steps

1. Start long turn.
2. Stop/cancel.
3. Trigger approval-required action if supported.
4. Deny once; repeat and approve once.

### Pass criteria

- Stop state is explicit; partial output preserved/labeled.
- Approval shows exact action and result.
- Needs attention absence is explained if no approval surface exists.

### Fail criteria

- Cancel looks like completion.
- Approval target ambiguous.
- User cannot tell whether approvals are disabled or elsewhere.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
