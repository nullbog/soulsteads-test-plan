---
type: "Test Plan Concept"
title: "Contributing"
description: "Soulsteads test plan concept: Contributing."
tags: ["soulsteads", "test-plan", "root"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "CONTRIBUTING.md"
---

# Contributing

Use the [case template](templates/test-case.md) to describe a user job with one numbered expected result per numbered step, negative and recovery cases, pass, fail and blocked criteria, evidence and cleanup. Prefer one journey file and one product file per test. Update the coverage matrix and any fixture rules when adding IDs. The generator writes the linked test index. Do not include secrets in examples or evidence.

Edit the source in `journeys/` or `products/`. Regenerate the standalone pages with `python3 scripts/generate_okf_tests.py`. Review the diff and run these checks from the repository root.

```sh
python3 -B scripts/validate_okf.py
python3 -B scripts/validate_pass_fail.py
python3 -B scripts/validate_test_graph.py
python3 -B -m unittest discover -s scripts
```

## Pass criteria

- Repository structure, links, test index, and coverage matrix are complete and current.
- Every named test/checklist/doc/template/reference file contains pass and fail criteria.

## Fail criteria

- Any file lacks pass/fail criteria, links break, or index/coverage omits named tests.
- Known failures are presented as passes without retest evidence.
