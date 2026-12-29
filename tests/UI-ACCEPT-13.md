---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-13: Skillstore and Home: reviewed skill becomes locally usable"
description: "Executable Soulsteads test case UI-ACCEPT-13."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-13"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 227
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Skillstore", "Home", "Harness optional"]
x-soulsteads-role: "Fixture author, reviewer, reader; local owner for Home."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-13: Skillstore and Home: reviewed skill becomes locally usable

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Find a skill, review it, then use the exact approved version from a portable Home.

**Products:** Skillstore, Home, Harness optional

**Role:** Fixture author, reviewer, reader; local owner for Home.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Actual empty Skillstore registry and supported stable Python/native preview lanes separate; harmless Markdown checklist skill with named version and digest, separate review identities; disposable Home.

### Steps

1. Open catalog in browser; verify empty/register role, submit or documented CLI handoff. Submit harmless skill, record exact version and review status.
2. From reviewer account find pending item, inspect content and metadata, request revision then approve chosen fixture version; verify author and unrelated reader do not see misleading authority.
3. Search and open approved skill as reader, verify status/version/digest. Observe install instructions and explicit Home setup; install exact approved version only using documented local path.
4. Open or inspect portable Home via supported interface/CLI, verify file and version, execute only harmless read/checklist use in fixture runtime if available.
5. Upgrade to second reviewed fixture version then use documented rollback/pin; confirm chosen version/digest and no silently changed Home.
6. Restart registry, reload catalog, and re-open Home, confirming status and artifacts survive. Repeat relevant browser views at mobile widths.


### Expected results

1. The catalog shows the actual role and empty/submission path; the submitted fixture has a recorded version and review status.
2. The reviewer’s revision and approval apply to the selected version, while other roles do not gain misleading authority.
3. The reader sees the approved version and digest and installs exactly that version through documented Home setup.
4. The portable Home contains the expected file/version and any fixture runtime check is harmless and separately recorded.
5. The supported upgrade and rollback/pin produce the chosen reviewed digest without silent Home changes.
6. Registry restart and Home reopening retain the observed status and artifacts; mobile evidence is recorded.

### Negative / recovery cases

- Unapproved version remains unapproved; invalid package input gives actionable error, no silent trust. Do not install unknown executable plugins.
- Native beta and stable Python capability/owner-auth parity are independently tested.

### Pass criteria

- Actual review and approved skill version are visible and used; local Home contains exact selected digest.
- Revision/upgrade and optional rollback explicit, roles and signatures/status clear; recovery retains records.
- User can follow visible/linked setup without guessing an unpublished native UI feature.

### Fail criteria

- Catalog empty dead end, review controls hidden, wrong version installed, unapproved marked approved, Home use not demonstrated, or stable and beta evidence mixed.

### Blocked criteria

- Missing actual registry/Home build, role fixture or compatible runtime; optional inference separately blocked.

### Evidence

- Skill ID/version/digest, role screenshots, review status, Home receipt/file digest, restart and mobile captures.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove disposable Home/registry after review, not shared skill catalog.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
