---
type: "Test Plan Document"
title: "Test method"
description: "Soulsteads test plan concept: Test method."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/02-test-method.md"
---

# Test method

## Standard scenario

> Prepare the release checklist. The worker reviews the checklist, attaches evidence, requests approval for one external read, runs the scheduled readiness workflow, uses the reviewed release-checklist skill, and the reviewer approves or requests changes before the issue is marked Done.

## Order

1. Website discovery.
2. Messaging first reply.
3. Workboard first team job.
4. Home + Skillstore reviewed skill.
5. Router + Harness model path.
6. Forge workflow/schedule.
7. Gateway approval.
8. Manager registration/health/control plane.
9. Computer, ACP, Chat Connector boundaries.
10. Cross-product journeys.
11. Accessibility/mobile/security UX.
12. Recovery and release gate.

## Fresh-state rule

Each first-run pass starts with empty state, no saved browser session, and no pre-created users/keys/projects/skills/workflows/routes/policies unless documented setup creates them. Screenshot before clicking anything and time setup to first useful artifact.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
