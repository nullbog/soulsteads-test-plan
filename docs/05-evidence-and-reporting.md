---
type: "Test Plan Document"
title: "Evidence and reporting"
description: "Soulsteads test plan concept: Evidence and reporting."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/05-evidence-and-reporting.md"
---

# Evidence and reporting

Use [one run record per case and named variant](24-recording-a-run.md). Capture the exact observed value beside each expected value. Link evidence for the negative control, recovery, each pass and failure condition, and cleanup. Check for unresolved blockers and unreported variants before writing a review decision.

For browser tests capture redacted screenshots before and after, URL, role, viewport, exact success/error copy, console errors, reload result, completion time, sign-ins, keys copied, and CLI escapes.

Suggested evidence names:

```text
workboard-01-login-empty.png
workboard-02-wrong-key.png
gateway-07-approval-queue.png
manager-12-path-finding.png
```

Never include secrets in screenshots, logs, URLs, or reports. Use the [defect template](../templates/defect.md) and [result summary template](../templates/result-summary.md).

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
