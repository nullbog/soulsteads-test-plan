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
