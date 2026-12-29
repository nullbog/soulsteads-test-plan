#!/usr/bin/env python3
"""Count actions separately from expectations and check the detail in each case."""
import collections
import json
import re
import sys

sys.dont_write_bytecode = True
from plan import HEADING, ROOT, section, source_paths

ids = []
shallow = []
actions = expectations = 0
for path in source_paths(ROOT):
    text = path.read_text()
    headings = list(HEADING.finditer(text))
    for i, match in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        body = text[match.end():end]
        tid = match[1]
        ids.append(tid)
        steps = len(re.findall(r"^\d+\. ", section(body, "Steps"), re.M))
        results = len(re.findall(r"^\d+\. ", section(body, "Expected results"), re.M))
        bullets = len(re.findall(r"^- ", body, re.M))
        actions += steps
        expectations += results
        if steps < 4 or steps != results or bullets < 6 or not section(body, "Evidence"):
            shallow.append({"id": tid, "file": str(path.relative_to(ROOT)), "steps": steps,
                            "expected_results": results, "criteria_bullets": bullets})

print(json.dumps({
    "named_tests": len(ids), "unique_ids": len(set(ids)),
    "steps": actions, "expected_results": expectations,
    "duplicate_ids": {k: v for k, v in collections.Counter(ids).items() if v > 1},
    "shallow_tests": shallow,
}, indent=2))
