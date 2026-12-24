---
type: "Test Journey"
title: "Manager-first onboarding"
description: "Soulsteads test plan concept: Manager-first onboarding."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/21-manager-first-onboarding.md"
---

# Manager-first onboarding

## MGR-ONBOARD-01: Manager page decision

**User job:** Decide if Manager is right first install

### Steps

1. Open Soulsteads page and Manager repo page
2. Read hero/card/quickstart
3. State outcome, limits, platform, service need

### Pass criteria

- Manager purpose/limits/version/platform clear
- Primary install path obvious

### Fail criteria

- Manager implied automatic discovery or interchangeable install paths

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-02: Install path outcomes

**User job:** Choose service, CLI-only, Homebrew, package, or source

### Steps

1. Compare page/README/guides
2. Pick service console path
3. Verify command outcome before running

### Pass criteria

- Outcome named before command
- Checksum/trust clear

### Fail criteria

- CLI-only mistaken for service console

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-03: Preflight fit

**User job:** Fail early with fix

### Steps

1. Test root/sudo, no systemd, macOS SSH-only, unsupported glibc/arch, busy port
2. Record installer output

### Pass criteria

- Nothing/partial state explicit
- Fix/foreground alternative given

### Fail criteria

- Generic failure or partial ambiguity

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-04: Service install success

**User job:** Install and start private console

### Steps

1. Run service installer as own user
2. Open printed URL
3. Check service status/state location

### Pass criteria

- Console reachable loopback
- Next enrollment step printed

### Fail criteria

- Hunt docs for URL/code/status

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-05: Owner enrollment

**User job:** Create owner login safely

### Steps

1. Issue enrollment code
2. Create username/password
3. Test expired/wrong code and sign-in

### Pass criteria

- Expiry/reissue/password-save/session clear

### Fail criteria

- Code/key/vault vocabulary blurred

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-06: Legacy access-key sign-in

**User job:** Sign in to older install

### Steps

1. Open access-key install
2. Find key help
3. Wrong key then correct key
4. Opt into owner account if offered

### Pass criteria

- Key location/recovery clear
- Session behavior clear

### Fail criteria

- Wrong-key dead end

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-07: Empty console first action

**User job:** Add first team tool from empty state

### Steps

1. Sign in fresh
2. Inspect Overview/Machines/Agents
3. Follow primary CTA

### Pass criteria

- Local/console expected
- Register Workboard/Software/Add machine prefilled

### Fail criteria

- Empty inventory/filters only

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-08: Register Workboard

**User job:** Connect first shared board

### Steps

1. Use Setup existing local machine
2. Generate/apply/validate Workboard policy
3. Restart/refresh and open app

### Pass criteria

- Valid policy
- Native sign-in expectation clear

### Fail criteria

- Invalid TOML or unexplained second sign-in

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-09: Enroll profile or machine

**User job:** Expand beyond local console

### Steps

1. Enroll Hermes/OpenClaw profile or SSH machine
2. Verify Agents/Machines/Services

### Pass criteria

- Observation vs control clear
- Health consistent

### Fail criteria

- False green or manual policy trap

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-10: Software and Vault setup

**User job:** Install/browse software and store credentials safely

### Steps

1. Open Software with one machine
2. Check/install staged package where supported
3. Create/unlock/lock Vault

### Pass criteria

- Prereqs/default machine clear
- Passphrase confirm/loss warning

### Fail criteria

- Disabled checks unexplained or vault trap

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-11: Remote access

**User job:** Reach console from another computer safely

### Steps

1. Use SSH tunnel/private HTTPS guidance
2. Sign in remotely
3. Verify no public exposure claim

### Pass criteria

- Loopback/tunnel model clear

### Fail criteria

- Public exposure implied

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-ONBOARD-12: Upgrade backup uninstall

**User job:** Operate Manager lifecycle

### Steps

1. Backup state
2. Upgrade/rollback
3. Stop/disable/uninstall preserving state

### Pass criteria

- Key/state/history preserved
- Verify sign-in/inventory

### Fail criteria

- State deletion risk

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
