#!/usr/bin/env bash
# Clone every repository in the organization that is not archived, and check each README.
# Usage: readme/audit.sh [organization]   (default: raaqimorg)
set -euo pipefail

org="${1:-raaqimorg}"
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

gh repo list "$org" --no-archived --limit 1000 --json name --jq '.[].name | select(startswith(".") | not)' |
  while read -r name; do
    gh repo clone "$org/$name" "$work/$name" -- --depth 1 --quiet
  done

python3 "$here/check.py" "$work"/*
