---
okf_version: "0.2"
title: "Soulsteads Test Plan"
description: "OKF bundle for Soulsteads team agent infrastructure testing."
license: "Apache-2.0"
---

# Soulsteads Test Plan

- [README](README.md)
- [Docs](docs/00-overview.md)
- [Desired user journeys](docs/07-desired-user-journeys.md)
- [Manager-first onboarding](docs/18-manager-first-onboarding-journey.md)
- [Run with Harness](docs/20-run-entire-test-plan-with-harness.md)
- [Test index](reference/test-index.md)
- [UI-first acceptance](journeys/29-ui-first-acceptance.md)
- [Per-product acceptance matrix](docs/23-product-ui-acceptance-matrix.md)

## Pass criteria

- Bundle root declares OKF version and links primary concepts.
- Every non-reserved Markdown file has YAML frontmatter with non-empty `type`.

## Fail criteria

- Root index missing, reserved file misuse, or concept without `type`.
