---
type: "Test Plan Document"
title: "Overview"
description: "Soulsteads test plan concept: Overview."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/00-overview.md"
---

# Overview

Soulsteads is team agent infrastructure made of composable parts. This plan tests jobs, not pages: discover the right wedge, talk to an agent, coordinate shared work, adopt reviewed skills, schedule readiness, approve sensitive actions, operate the suite, recover from failure, and prove release truth.

## Principles

- A page loading is not success; each test ends in a team-visible artifact.
- Test published release, cloned `main`, and website/catalog copy separately.
- Judge first run from fresh state, not a populated developer workspace.
- Test unhappy paths before happy paths: empty, wrong, expired, revoked, reload, sign-out, deep link.
- Capture evidence at every decision point.
- Count sign-ins, keys copied, CLI escapes, and moments the tester asked “what next?”

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
