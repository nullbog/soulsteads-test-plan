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
- [Multiuser conformance fixtures and product acceptance](docs/24-multiuser-conformance.md)
- [Chat links, reply policy, ordinary settings and native Harness](journeys/30-chat-routing-and-settings.md)
- [Standalone images, bundled clients and the single-container suite](journeys/31-container-installation.md)
- [Web UI defaults, opt-outs and user actions](journeys/32-web-ui-controls.md)
- [Harness workflows on real local models](journeys/33-harness-workflows.md)
- [Native background work and reviewed goals](journeys/35-harness-background.md)
- [Connector package and reviewed private models](journeys/36-connector-package-private-model.md)
- [Scoped native chat controls and recoverable Harness work](journeys/37-scoped-chat-and-harness-work.md)
- [Harness route checks, named children and recoverable controls](journeys/38-harness-route-and-recoverable-controls.md)
- [Chat Connector release and crates.io qualification](journeys/39-connector-release.md)
- [Native package dependency notices](journeys/40-native-notices.md)
- [Check configuration before starting services](journeys/41-configuration-checks.md)
- [Record and review a test run](docs/24-recording-a-run.md)

## Pass criteria

- Bundle root declares OKF version and links primary concepts.
- Every non-reserved Markdown file has YAML frontmatter with non-empty `type`.

## Fail criteria

- Root index missing, reserved file misuse, or concept without `type`.
