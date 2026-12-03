#!/usr/bin/env bash
# Builds one download ZIP per skill into dist/, ready for Claude.ai upload.
#
# Each ZIP holds the skill folder at its top level (skill-name/SKILL.md),
# which is the shape Claude.ai expects. Claude.ai caps a skill description
# at 200 characters, so the ZIP copy of SKILL.md gets the short description
# from scripts/short-descriptions.json. The full SKILL.md in the repo keeps
# its longer description for Claude Code, which allows up to 1,024.
# The folder's README.md is for GitHub visitors, so it stays out of the ZIP.
set -euo pipefail
cd "$(dirname "$0")/.."
repo="$(pwd)"
rm -rf dist && mkdir -p dist
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

for dir in skills/*/; do
  name="$(basename "$dir")"
  [ -f "skills/$name/SKILL.md" ] || { echo "skip $name (no SKILL.md)"; continue; }
  rsync -a --exclude README.md --exclude .DS_Store --exclude __pycache__ --exclude '*.pyc' \
    "skills/$name/" "$work/$name/"
  python3 - "$work/$name/SKILL.md" "$name" "$repo/scripts/short-descriptions.json" <<'PY'
import json, pathlib, sys
path, name, table = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])
short = json.loads(table.read_text())[name]
assert len(short) <= 200, f"{name}: short description is {len(short)} chars"
text = path.read_text()
end = text.index("\n---", 4)
body = text[end + 4:]
path.write_text(f"---\nname: {name}\ndescription: {json.dumps(short)}\nlicense: MIT\n---{body}")
PY
  (cd "$work" && zip -qr "$repo/dist/$name.zip" "$name")
  echo "built dist/$name.zip ($(du -k "dist/$name.zip" | cut -f1) KB)"
done
