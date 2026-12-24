---
type: "Test Plan Document"
title: "Risk and security model"
description: "Soulsteads test plan concept: Risk and security model."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/10-risk-and-security-model.md"
---

# Risk and security model

Soulsteads should be tested as team infrastructure, not as a toy chat app.

## Assets

- Provider credentials, Gateway workload keys, Workboard keys, Skillstore tokens, Manager vault, Home files, model keys, chat transcripts, board evidence, workflow receipts.

## Threats

- Agent inherits broad personal credentials.
- Prompt injection causes external action.
- Approval is vague, duplicate, expired, or replayed.
- Skill update changes behavior without review/rollback.
- Removed teammate/agent retains access.
- Evidence leaks secrets through URLs, logs, screenshots, audit export.
- Manager health gives false confidence.
- Release/docs claim safety properties the build does not have.

## Required properties

- Least privilege by job/operation.
- Exact approval for sensitive actions.
- Revocation per human/agent/key.
- Audit export with actor, decision, destination, time, result.
- Secret redaction in UI/logs/evidence.
- Clear single-operator vs team-ready labels.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
