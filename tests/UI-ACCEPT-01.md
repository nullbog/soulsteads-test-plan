---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-01: Public entrypoint and correct curl install"
description: "Executable Soulsteads test case UI-ACCEPT-01."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-01"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 215
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Website", "Manager"]
x-soulsteads-role: "First-time owner on fresh supported Linux; repeat macOS desktop and ARM64 where released."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-01: Public entrypoint and correct curl install

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Get from a search result or GitHub README to a working local Manager console without a checkout.

**Products:** Website, Manager

**Role:** First-time owner on fresh supported Linux; repeat macOS desktop and ARM64 where released.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Clean disposable account, normal login session, supported architecture, recorded glibc/platform, curl/Bash/OpenSSL, no preexisting binaries or state.
- Use the live website and product README, recording URL, displayed release and the exact command. For the target simple interactive path, use `curl -fsSL https://raw.githubusercontent.com/soulsteads/soulsteads-agent-manager/main/install.sh | bash` only after the operator approves the script; distinguish current documented wrapper from target presentation.

### Steps

1. Open website then Manager README; identify the service installer rather than CLI-only, Homebrew or source build. Record the platform and prerequisites before copying.
2. Run the displayed command as the test user; time download/install and record sanitized terminal output. A blank or interrupted pipeline is not a success even when its exit status is zero.
3. Check the explicit installation receipt and printed local URL; compare the actual running service executable and installed binary digest with the published asset manifest. The CLI version alone cannot distinguish same-version source from release.
4. Open the printed URL in a new clean browser; observe a usable sign-in or enrollment screen appropriate to the installed build. Verify the reported service is live under the test user, not a previously running process.
5. Sign in through the documented private credential route, open Machines, verify local/console. Record first-console time; zero enrolled agents is not a setup failure.
6. Repeat the same supported installer path on an occupied test home only as documented; verify no silent replacement or duplicate service, and original state remains.


### Expected results

1. The selected service installer, platform and prerequisites are identifiable before execution.
2. The sanitized output and elapsed time show the actual installation result; missing receipt remains unverified.
3. The receipt, URL, running executable and asset digest identify the selected published release.
4. A clean browser reaches that test user’s live service and its build-appropriate sign-in screen.
5. Documented private sign-in reaches Machines with the local console; zero agents is reported honestly.
6. The documented rerun preserves the original home and avoids silent replacement or duplicate service.

### Negative / recovery cases

- Run the published CLI-only curl path in a separate fresh fixture; it must not claim to start a service. Compare with the service installer.
- Model an empty/failed download using a disposable fixture; confirm no success receipt or new installed state. Never infer success from pipeline exit status alone.

### Pass criteria

- User can identify and copy the correct published installer before running it; no clone, compiler or sudo required for the advertised binary path.
- Observed running binary matches the exact release asset; first launch and account screen match documented version.
- One local console is visible, receipt and next step are clear, state remains intact on documented retry.

### Fail criteria

- Wrong installer linked, unsupported platform disclosed only after mutation, partial transfer counted as success, stale binary mistaken for new install, secret printed into evidence, or setup claims automatic agent discovery.

### Blocked criteria

- No supported clean machine, user service session, released artifact or operator installation consent; classify each missing platform separately.

### Evidence

- Source URL, literal command, architecture/OS, asset SHA256 and binary path/digest, redacted output, timestamps, blank sign-in and signed-in local console screenshot.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Stop and uninstall only the disposable fixture using documented procedure; preserve results and clean test home separately.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
