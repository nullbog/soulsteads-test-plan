---
type: "Test Plan Concept"
title: "Contributing"
description: "Soulsteads test plan concept: Contributing."
tags: ["soulsteads", "test-plan", "root"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "CONTRIBUTING.md"
---

# Contributing

Add tests as user jobs with steps, pass criteria, fail criteria, evidence, and result checkboxes. Prefer one journey file and one product file per test. Update `reference/test-index.md` and `reference/coverage-matrix.md` when adding IDs. Do not include secrets in examples or evidence.

## Pass criteria

- Repository structure, links, test index, and coverage matrix are complete and current.
- Every named test/checklist/doc/template/reference file contains pass and fail criteria.

## Fail criteria

- Any file lacks pass/fail criteria, links break, or index/coverage omits named tests.
- Known failures are presented as passes without retest evidence.
