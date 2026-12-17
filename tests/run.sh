#!/usr/bin/env bash
# Run the full pack check: validator, eval, unit tests.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate-pack.py
python3 scripts/eval-pack.py
python3 -m unittest discover -s tests -v
if command -v shellcheck >/dev/null 2>&1; then
  shellcheck tests/run.sh
else
  bash -n tests/run.sh
  echo "shellcheck not installed; bash -n only"
fi
echo "ALL CHECKS PASS"
