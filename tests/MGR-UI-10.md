---
type: "Soulsteads Test Case"
title: "MGR-UI-10: Software catalog/install"
description: "Executable Soulsteads test case MGR-UI-10."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-10"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 134
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner staging a disposable package"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-10: Software catalog/install

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Install/configure/verify products

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner staging a disposable package

**Severity:** P0

### Preconditions / fixtures

- Exact released vs source Manager; owner-staged supported Linux artifact with manifest and checksum, another missing/unsupported product.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Software catalog (or legacy Setup), note local/selected machine, product status and release/source maturity.
2. Select supported staged release, inspect version/platform/path, preview exact package, cancel and verify no installation receipt.
3. After explicit fixture consent apply package install; compare actual installed executable/digest and record receipt.
4. Open installed product; follow real configure/start/sign-in and first-use steps; record manual setup vs Manager action separately.
5. Select unsupported platform/missing artifact and verify actionable refusal; repeat check on existing install without duplicate mutation.


### Expected results

1. The catalog identifies the selected host, product state and release/source maturity.
2. The preview names the supported package, version, platform and path; cancel creates no receipt.
3. The approved fixture install receipt matches the actual executable and digest.
4. Configuration, startup, sign-in and first use are verified independently of package installation.
5. Unsupported or missing artifacts produce a useful refusal without duplicating an existing install.

### Negative / recovery cases

- Choose a missing artifact or cancel its preview; no receipt or replacement binary appears and the existing install remains intact.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Catalog, staged, installed, configured, running and first use separately observable.
- Receipt version/digest/target matches actual artifact, user sees prerequisites and next step.
- Unsupported or missing package explicit; cancel no-op, existing install not overwritten silently.

### Fail criteria

- Installed falsely ready, wrong host/asset/version, no prerequisite, unexplained disable or unauthorized acquisition.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Software catalog, preview/cancel, verified receipt, actual app first result, unsupported reason.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
