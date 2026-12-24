# Overview

Soulsteads is team agent infrastructure made of composable parts. This plan tests jobs, not pages: discover the right wedge, talk to an agent, coordinate shared work, adopt reviewed skills, schedule readiness, approve sensitive actions, operate the suite, recover from failure, and prove release truth.

## Principles

- A page loading is not success; each test ends in a team-visible artifact.
- Test published release, cloned `main`, and website/catalog copy separately.
- Judge first run from fresh state, not a populated developer workspace.
- Test unhappy paths before happy paths: empty, wrong, expired, revoked, reload, sign-out, deep link.
- Capture evidence at every decision point.
- Count sign-ins, keys copied, CLI escapes, and moments the tester asked “what next?”
