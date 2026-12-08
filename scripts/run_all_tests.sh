#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export PYTHONPATH="$ROOT/shared:$ROOT/capstone:${PYTHONPATH:-}"
python -m pytest -q
echo "All project and shared unit tests have been run by the root pytest configuration."
