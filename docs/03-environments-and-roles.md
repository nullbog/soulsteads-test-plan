---
type: "Test Plan Document"
title: "Environments and roles"
description: "Soulsteads test plan concept: Environments and roles."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/03-environments-and-roles.md"
---

# Environments and roles

## Environments

| Pass | What it proves |
|---|---|
| Published release | What a new user gets today |
| Cloned `main` | What is about to ship |
| Website/catalog | Whether the promise matches either one |

Record version, commit, install method, OS, browser, viewport, model type, and state path.

## Baseline

- Linux x86-64, ordinary non-root user.
- Desktop 1440×1000; mobile 390×844; keyboard-only pass.
- Deterministic mock OpenAI-compatible model for repeatable tests; one real-model pass before release.
- PostgreSQL for Forge; rootless Podman/Docker plus preloaded image for Computer.
- Public DNS/direct egress or controlled public HTTPS fixture for Gateway upstream success.

## Roles

| Role | Purpose |
|---|---|
| Owner | Creates team/project/policy; final decisions |
| Worker | Claims and performs work |
| Reviewer | Independently approves or requests changes |
| Observer | Read-only teammate |
| Outsider | No access; privacy boundary |
| Operator | Services, keys, routes, schedules, machines |

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
