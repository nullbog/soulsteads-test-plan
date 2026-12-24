---
type: "Test Plan Document"
title: "Manager-first onboarding journey"
description: "Soulsteads test plan concept: Manager-first onboarding journey."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/18-manager-first-onboarding-journey.md"
---

# Manager-first onboarding journey

This journey starts where a real user may start: the Soulsteads page or Agent Manager repo page, choosing **Install Agent Manager**, then trying to reach a useful private console and first team tool.

Manager is powerful, but it is not the easiest wedge. The onboarding must therefore set expectations early: Manager observes and manages enrolled agents/machines; it does not automatically discover every agent, install every product, or replace native app sign-ins.

## Ideal journey

### 1. Page decision

User sees:

- What Manager is: private web console for enrolled agents/machines/services.
- What it is not: not a personal assistant, not automatic discovery, not public dashboard.
- Maturity/version/date and platform fit: Linux/macOS, architecture, glibc, no Windows claim unless shipped.
- Service requirement: Linux systemd user session or macOS desktop session for persistent service; CLI-only/foreground evaluation path if unavailable.
- Screenshot/demo matching release UI.
- One primary install path and clearly labeled alternatives.

Pass: user can say whether they need service install, CLI-only, Homebrew, packaged archive, or source build.

Fail: website Bash installer, README service installer, Homebrew, and packaged guide appear interchangeable when outcomes differ.

### 2. Install choice

Paths to distinguish:

| Path | Outcome | User |
|---|---|---|
| Service installer | Private console service + state + enrollment | Most Manager users |
| CLI-only release installer | Binary in user bin, no service | Evaluation/automation |
| Homebrew | CLI package, service setup separate | macOS/Linux package users |
| Packaged archive/Debian | Release artifact install | Operators with package policy |
| Source checkout | Build from Rust | Contributors |

Pass: page names outcome before command, copy button works, checksum/trust model clear.

Fail: user installs CLI only and expects console service, or runs service installer as root/sudo/SSH-only and hits unexplained failure.

### 3. Preflight

Before writing files, installer/page checks:

- Own user, no sudo/root.
- OS/arch/glibc.
- Linux systemd user manager or macOS GUI session.
- Bash/curl/OpenSSL where required.
- Home path safety and state directory.
- Port availability, default `127.0.0.1:7810`.
- Existing state/service conflict.

Pass: failure says nothing installed or exactly what was written, plus fix.

Fail: generic service/session error, partial install ambiguity, or prerequisite discovered after download.

### 4. Service start and printed next step

Installer prints:

- Console URL.
- Enrollment command.
- State location.
- Service status/stop/restart commands.
- What success check proves and does not prove.

Pass: user opens printed address on same machine or SSH tunnel instructions for remote host.

Fail: user must hunt docs for URL/code/service commands.

### 5. Owner enrollment/sign-in

New install: one-time enrollment code → username/password → sign in. Older install: private setup/access key path labeled separately.

Pass:

- Code expiry/reissue clear.
- Generated password saved warning.
- Password reset limits honest.
- Wrong code/key error points to recovery.
- Session lifetime/refresh/tab behavior explained.

Fail: enrollment code, setup key, access key, vault passphrase, and native app keys blur together.

### 6. Empty console first value

After sign-in, user sees local machine and console resource. Ideal first-run card:

> Manager is running. Add your first team tool.
> Register Workboard, browse Software, add a machine, or enroll a Hermes/OpenClaw profile.

Pass: primary action leads to prefilled Setup or Software; filters do not dominate; “no agents enrolled yet” is expected, not broken.

Fail: empty inventory/filters only, hand-edit TOML as first success, or green state implying agents are ready.

### 7. Add first profile/tool/machine

Supported first expansions:

- Register Workboard on existing local machine.
- Enroll Hermes/OpenClaw profile.
- Browse/install staged Software where supported.
- Add another machine over SSH.
- Connect native app URL with sign-in expectation.
- Create Vault only when credential storage is needed.

Pass: Setup generates valid policy, validates before restart, explains observation vs control, and app handoff warns native sign-in remains.

Fail: Setup generates invalid policy, manual TOML without validation, health pages contradict, or app opens to unexplained second sign-in.

### 8. Verify team usefulness

User proves one job:

- See which agents share a gateway before restart.
- Open Workboard/Messaging native app.
- Find missing path/service and follow fix.
- Restart enrolled service only with permission and confirm in native app/chat.

Pass: Manager evidence plus native-app verification agree.

Fail: TCP/path presence treated as app readiness.

### 9. Operate safely

User can find:

- Service status/restart/stop/disable.
- Backup/restore and upgrade/rollback.
- Vault unlock/lock and passphrase loss warning.
- Remote access via SSH tunnel/private HTTPS, no public exposure.
- Uninstall/state preservation.

Pass: operator lifecycle is discoverable from console/docs.

Fail: upgrade/uninstall risks deleting key/state/history.

## Failure branches to test

- Root/sudo install attempt.
- Linux SSH/container/no systemd user session.
- macOS SSH-only/no desktop session.
- Unsupported OS/arch/glibc.
- Port already in use.
- Existing state/service/incomplete install.
- Expired/replaced enrollment code.
- Wrong access key/password.
- Browser refresh/new tab/session expiry.
- Remote host without tunnel.
- Invalid Setup component/path/port/URL.
- Native app down or sign-in expired.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
