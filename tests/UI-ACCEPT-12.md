---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-12: Model Router dashboard: route a real harmless request"
description: "Executable Soulsteads test case UI-ACCEPT-12."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-12"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 226
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Model Router", "Messaging or Harness"]
x-soulsteads-role: "Dashboard owner and test inference client."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-12: Model Router dashboard: route a real harmless request

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Configure and inspect a model route without guessing what an alias maps to.

**Products:** Model Router, Messaging or Harness

**Role:** Dashboard owner and test inference client.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Dedicated actual Router, two local deterministic model fixtures with distinct harmless markers, no paid provider credentials; supported released/source UI version. Record routes and API vs dashboard credential roles.

### Steps

1. Open dashboard with no routes if supported; verify helpful first endpoint instructions; for release requiring existing endpoint, follow documented path and label gap.
2. Use supported endpoint/route UI to add fixture A, alias and policy; preview/draft if available and confirm only test config. Confirm dashboard route health is observed, not proof of inference.
3. Send harmless first request via documented client, verify expected marker and visible route/alias/trace; add fixture B and change routing only as approved test policy, confirm resulting marker.
4. Navigate between available overview/routes/policies/alias pages without losing unsaved draft unexpectedly; cancel and verify previous policy remains.
5. Simulate an unavailable fixture endpoint and observe reason/status/fallback only if explicitly configured; restore endpoint and verify next request.
6. Reload, keyboard navigate, and repeat compact mobile status/route inspection; check dashboard sign out and separate inference API role remain clear.


### Expected results

1. A supported empty dashboard explains first endpoint setup, or the release’s documented prerequisite is recorded as a gap.
2. The approved fixture A route, alias and policy match the reviewed configuration; health is labeled as observation.
3. The real client response carries the expected fixture marker and matches the visible route/alias; the approved B change produces its own marker.
4. Navigation preserves documented draft behavior, and cancellation leaves the previous policy active.
5. The unavailable endpoint has an understandable status and only configured fallback; restoration permits the next request.
6. Reload, keyboard and compact inspection preserve understandable status, sign-out and separate inference API authority.

### Negative / recovery cases

- Invalid alias, unavailable route or model lacking tool capability gives meaningful category; no silent route to real or paid provider.
- Editable vs read-only build is labeled; no false pass based on source screenshots.

### Pass criteria

- Actual request marker and route status agree for selected alias, policy changes validated and recoverable.
- Unsupported route/alias capability and failed endpoint explained; canceled draft leaves config unchanged.
- Visible identity, role, health/freshness and navigation remain clear on tested UI.

### Fail criteria

- False green without response, wrong alias/endpoint, silent fallback, draft lost without warning, exposed key, or dashboard screenshot alone counted as actual inference.

### Blocked criteria

- No supported test model fixture or Router build; fixture response not proof of real provider behavior.

### Evidence

- Alias/route IDs, sanitized request and actual marker, policy preview, status and recovery UI, mobile viewport.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only fixture routes after review; stop fixture providers.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
