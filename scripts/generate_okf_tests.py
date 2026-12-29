#!/usr/bin/env python3
"""Generate the standalone OKF concepts after validating every source case."""
import sys

sys.dont_write_bytecode = True
from plan import ROOT, cases

if __name__ == "__main__":
    try:
        entries = cases()
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
    (ROOT / "tests").mkdir(exist_ok=True)
    (ROOT / "tests/index.md").write_text('# Soulsteads test cases\n\nOne OKF concept per named test. Harness reads frontmatter graph and executes ready tests.\n\n## Pass criteria\n\n- Every named test has a concept file with execution metadata and pass/fail criteria.\n\n## Fail criteria\n\n- Missing, duplicate, or metadata-free test concepts.\n')
    for item, text in entries.values():
        path = ROOT / item["concept_file"]
        if not path.exists() or path.read_text() != text:
            path.write_text(text)
    print(f"Generated {len(entries)} test cases.")
