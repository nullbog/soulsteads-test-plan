#!/usr/bin/env python3
"""Fail if any Markdown file or named test lacks pass/fail criteria."""
from pathlib import Path
import re, sys
root = Path(__file__).resolve().parents[1]
errors = []
for path in sorted(root.rglob("*.md")):
    if any(part.startswith(".") for part in path.relative_to(root).parts): continue
    text = path.read_text()
    rel = path.relative_to(root)
    if "Pass criteria" not in text or "Fail criteria" not in text:
        errors.append(f"{rel}: missing Pass/Fail criteria")
    tests = re.findall(r"^## ([A-Z][A-Z0-9-]*-\d+):", text, re.M)
    chunks = re.split(r"^## (?=[A-Z][A-Z0-9-]*-\d+:)", text, flags=re.M)[1:]
    for test_id, chunk in zip(tests, chunks):
        for required in ("User job", "Steps", "Expected results", "Pass criteria", "Fail criteria", "- [ ] Pass", "- [ ] Fail", "- [ ] Blocked"):
            if required not in chunk:
                errors.append(f"{rel} {test_id}: missing {required}")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print("All Markdown files and named tests have pass/fail criteria.")
