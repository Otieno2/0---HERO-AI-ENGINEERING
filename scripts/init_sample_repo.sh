#!/usr/bin/env bash
set -euo pipefail
REPO="$(dirname "$0")/../part5_portfolio/tier3_autonomous/chapter61_github_repository_agent/sample_repo"
if [ ! -d "$REPO/.git" ]; then
  git -C "$REPO" init
  git -C "$REPO" add calculator.py test_calculator.py
  git -C "$REPO" -c user.name="0-to-HERO demo" -c user.email="demo@example.invalid" commit -m "Initial sample repository"
fi
echo "Sample repository is ready at $REPO"
