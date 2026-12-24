---
type: "Test Journey"
title: "Operate the suite"
description: "Soulsteads test plan concept: Operate the suite."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/08-operate-the-suite.md"
---

# Operate the suite

Manager registration, health truth, native app handoff, Software/MCP/Vault.



## MGR-01: Empty first run

**User job:** Add first team tool.

### Steps

1. Start Manager with only itself registered.
2. Sign in with wrong/correct key.
3. Read Overview.
4. Click Register Workboard.

### Pass criteria

- First-run card says Manager is running and offers Workboard/Software/
  Add machine.
- Setup defaults existing/local/workboard/team-board/7878/app URL.
- Legacy key help says where key file lives.

### Fail criteria

- Empty inventory/filters only.
- Setup defaults east/atlas/generic policy in configured suite.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-02: Setup generates valid policy

**User job:** Register components without hand-editing invalid TOML.

### Steps

1. For every Setup component kind, generate instructions.
2. Run check-policy on generated resource.
3. Test app URL with and without trailing slash.

### Pass criteria

- Every offered kind generates valid policy or is not offered.
- Loopback URL normalized or error explains exact format.

### Fail criteria

- ACP/Computer/Chat Connector/Skillstore Rust generate rejected policy.
- Generic invalid node policy with no resource/field.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-03: Health truth

**User job:** Know what is reachable, observed, controlled, needs setup.

### Steps

1. Register Workboard, Messaging, Forge, Gateway, Skillstore, Router,
   Homes, Harness.
2. Stop one service, break one path, misconfigure one app URL.
3. Compare Overview, Agents, Machines, Services, Applications.
4. Follow finding fix links.

### Pass criteria

- Health consistent across pages.
- Finding explains missing/unreadable/unconfigured path.
- Services distinguishes reachable from systemd-controlled.

### Fail criteria

- Overview Need attention while Applications green with no explanation.
- Path unavailable with TCP open and no reason/fix.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-04: Native app handoff

**User job:** Open team tools from Manager.

### Steps

1. Open Workboard, Messaging, Forge, Gateway, Skillstore, Router.
2. Record sign-in, identity, project context.
3. Return to Manager.

### Pass criteria

- Link target correct; sign-in expectation stated before click.
- Identity/project context preserved where integration exists.

### Fail criteria

- Click starts second sign-in with no hint.
- App link opens wrong resource/origin.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-05: Software, MCP, Vault

**User job:** Install/check tools and store secrets safely.

### Steps

1. Open Software with one local machine.
2. Check local installs.
3. Open MCP Registry empty state.
4. Create Vault passphrase.

### Pass criteria

- Catalog snapshot vs installed version labeled.
- One-machine check prerequisite defaulted/explicit.
- MCP empty state gives enrollment next step.
- Vault has confirm passphrase and loss warning.

### Fail criteria

- Check buttons disabled with unclear prerequisite.
- MCP observation implies protocol verification.
- Vault passphrase typo can lock credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
