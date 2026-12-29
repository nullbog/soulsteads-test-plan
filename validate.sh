#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

git diff --check
git diff --cached --check
bash -n validate.sh
python3 -B scripts/validate_okf.py
python3 -B scripts/validate_pass_fail.py
python3 -B scripts/validate_test_graph.py
python3 -B -m unittest discover -s scripts
