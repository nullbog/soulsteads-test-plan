---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-15: Gateway UI: inspect and decide a harmless pending action"
description: "Executable Soulsteads test case UI-ACCEPT-15."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-15"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 229
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Gateway", "optional Messaging status handoff"]
x-soulsteads-role: "Fixture owner/approver and scoped test client."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-15: Gateway UI: inspect and decide a harmless pending action

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Review a precise authorization request and understand its recorded outcome.

**Products:** Gateway, optional Messaging status handoff

**Role:** Fixture owner/approver and scoped test client.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual Gateway service and supported fixture policy. All operations target an isolated benign local test service; no real external write or third-party target. Explicit owner permission for synthetic approval and denial.

### Steps

1. Sign in, open policy/routes and confirm selected test service identity, scope and status. Use documented setup rather than inventing UI policy editing.
2. Create one benign simulated request from test client under existing fixture policy and open actual pending approval list; verify exact request ID, action, fixture destination and expected consequence.
3. Cancel review dialog and confirm pending remains/no fixture effect. Deny a separate test request and confirm status/receipt reflect denial.
4. Approve the specifically authorized benign fixture request, observe actual single expected fixture response and resulting recorded decision. Compare request ID to approval and audit receipt.
5. Observe expired/pending test fixture state or stopped local fixture service, verify clear status/error and next action. Restore fixture and check state without broadening policy.
6. Reload/restart dashboard and check approved/denied status and audit records remain; repeat mobile review and keyboard focus.


### Expected results

1. The selected Gateway service, policy scope and route status are identified through documented setup.
2. The actual pending item matches the benign request ID, action, destination and consequence.
3. Cancel leaves the first request pending with no effect; the separate denial has a matching status and receipt.
4. The approved fixture request produces one expected response and matching approval and audit IDs.
5. Expiry or service failure shows its actual status and next action; restoration does not broaden policy.
6. Reload/restart retains the decisions and audit evidence; mobile and keyboard review retain context.

### Negative / recovery cases

- Only benign fixture operations; no live third-party actions or permission expansion. Unsupported approval surface is target fail rather than substitute API-only proof.
- Ordinary read-only role sees supported status but no unauthorized controls; record UI behavior, not technical bypass attempt.

### Pass criteria

- Every displayed decision is attributable to exact benign request and actual fixture outcome; cancel/deny show no fixture change, approved one yields one expected result.
- Failure/expiry/recovery status and audit are readable and durable; mobile decision uses exact context.
- Policy owner and app credentials separate; no broad permission or secret exposure.

### Fail criteria

- Indistinguishable approval rows, unavailable next action, cancel unclear, effect without explicit fixture approval, duplicate fixture response, false success, or protected data in evidence.

### Blocked criteria

- No actual local fixture Gateway policy/service, authorized synthetic decision, or approval feature on selected build.

### Evidence

- Request ID, pending/cancel/deny/approved screenshots and local fixture receipt count, audit ID, restart and mobile proof.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only synthetic fixture policy and test receipt after review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
