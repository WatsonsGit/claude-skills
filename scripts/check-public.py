#!/usr/bin/env python3
"""Pre-publish check for the public skills repo.

Fails (exit 1) if any file:
  - mentions a private name, path or system from the owner's Mac,
  - contains an em dash,
  - has a SKILL.md whose frontmatter breaks the upload rules.

Run from anywhere:  python3 scripts/check-public.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Generic checks that apply to anyone's repo. Matched case-insensitively.
GENERIC = [
    r"/Users/", r"/home/(?!node\b)[a-z]", r"C:\\Users\\", r"Library/Application Support",
    r"gh[opsu]_[A-Za-z0-9]{20,}", r"github_pat_", r"sk-[A-Za-z0-9]{16,}", r"AKIA[0-9A-Z]{12,}",
    r"AIza[0-9A-Za-z_-]{30,}", r"xox[abpr]-", r"-----BEGIN [A-Z ]*PRIVATE KEY",
    r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Za-z0-9.-]+\.[a-z]{2,}",
    r"\(?\b[2-9][0-9]{2}\)?[-. ][0-9]{3}[-. ][0-9]{4}\b",
]
# Private words live in scripts/private-words.txt, which is gitignored and never
# leaves the owner's computer. Publishing the list would leak the very names it
# protects. One regular expression per line.
WORDS_FILE = pathlib.Path(__file__).resolve().parent / "private-words.txt"
PRIVATE = list(GENERIC)
if WORDS_FILE.exists():
    PRIVATE += [l.strip() for l in WORDS_FILE.read_text().splitlines()
                if l.strip() and not l.lstrip().startswith("#")]
else:
    print("WARNING: scripts/private-words.txt not found, so only generic checks ran.")
# The owner's name and links are allowed only in these places.
CREDIT_OK = {"README.md", "LICENSE", "INSTALL.md", "marketplace.json"}
OWNER = re.compile(r"Watson|Saintsulne|Edenville|imwatson", re.I)
PRIVATE_RE = re.compile("|".join(
    (r"\b" if p[0].isalnum() else "") + p + (r"\b" if p[-1].isalnum() else "")
    for p in PRIVATE), re.I)
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

problems = []

# Saves in a public repo must be signed with GitHub's private stand-in address,
# never a personal inbox, because every save's author email is public.
import subprocess
try:
    email = subprocess.run(["git", "-C", str(ROOT), "config", "user.email"],
                           capture_output=True, text=True).stdout.strip()
    if email and not email.endswith("@users.noreply.github.com"):
        problems.append("git user.email for this repo is a real inbox. Run: "
                        "git config user.email <id>+<username>@users.noreply.github.com")
except FileNotFoundError:
    pass


def check_frontmatter(path: pathlib.Path, text: str):
    if not text.startswith("---\n"):
        problems.append(f"{path}: SKILL.md must start with --- frontmatter")
        return
    end = text.find("\n---", 4)
    fm = text[4:end]
    keys = re.findall(r"^([a-zA-Z_-]+):", fm, re.M)
    allowed = {"name", "description", "license", "metadata", "allowed-tools", "compatibility"}
    for k in keys:
        if k not in allowed:
            problems.append(f"{path}: frontmatter key '{k}' is not allowed")
    m = re.search(r"^name:\s*(.+)$", fm, re.M)
    name = m.group(1).strip().strip('"') if m else ""
    if not NAME_RE.match(name) or len(name) > 64:
        problems.append(f"{path}: bad name '{name}'")
    if re.search(r"claude|anthropic", name):
        problems.append(f"{path}: name may not contain 'claude' or 'anthropic'")
    if name != path.parent.name:
        problems.append(f"{path}: name '{name}' must match folder '{path.parent.name}'")
    d = re.search(r"^description:\s*(.*?)(?=^\S|\Z)", fm, re.M | re.S)
    desc = " ".join(d.group(1).replace(">", " ").replace("|", " ").split()) if d else ""
    if not desc:
        problems.append(f"{path}: missing description")
    if len(desc) > 1024:
        problems.append(f"{path}: description is {len(desc)} chars (max 1024)")
    if "<" in desc:
        problems.append(f"{path}: description contains an angle bracket")
    lines = text.count("\n")
    if lines > 500:
        problems.append(f"{path}: SKILL.md is {lines} lines (keep under 500)")


# Check exactly what would ship: tracked files plus new files git does not ignore.
_listed = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--cached", "--others", "--exclude-standard"],
                         capture_output=True, text=True).stdout.split("\n")
SHIP = [ROOT / l for l in _listed if l.strip()] or sorted(ROOT.rglob("*"))
for f in sorted(SHIP):
    if not f.is_file() or ".git" in f.parts or "dist" in f.parts or f.suffix in {".zip", ".png", ".jpg"}:
        continue
    if f.name in ("check-public.py", "private-words.txt"):
        continue
    try:
        text = f.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        problems.append(f"{f}: binary file (binaries do not ship)")
        continue
    rel = f.relative_to(ROOT)
    for i, line in enumerate(text.splitlines(), 1):
        hit = PRIVATE_RE.search(line)
        if hit:
            problems.append(f"{rel}:{i}: private word '{hit.group(0)}'")
        if "—" in line:
            problems.append(f"{rel}:{i}: em dash")
        if OWNER.search(line) and f.name not in CREDIT_OK and f.name != "SKILL.md":
            problems.append(f"{rel}:{i}: owner name outside a credit file")
        if f.name == "SKILL.md":
            body_owner = OWNER.search(line)
            if body_owner and not line.strip().startswith("author:"):
                problems.append(f"{rel}:{i}: owner name inside SKILL.md body")
    if f.name == "SKILL.md":
        check_frontmatter(rel, text)

if problems:
    print(f"FAIL: {len(problems)} problem(s)")
    for p in problems:
        print("  " + p)
    sys.exit(1)
print("PASS: no private words, no em dashes, every SKILL.md frontmatter valid")
