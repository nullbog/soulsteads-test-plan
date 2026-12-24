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
