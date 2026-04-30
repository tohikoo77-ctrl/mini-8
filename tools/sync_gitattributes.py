#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GITIGNORE = ROOT / ".gitignore"
GITATTR = ROOT / ".gitattributes"

HEADER = "# AUTO-GENERATED FROM .gitignore — DO NOT EDIT MANUALLY\n"

def normalize(pattern: str) -> str:
    p = pattern.strip()

    # skip comments/empties and .git itself
    if not p or p.startswith("#") or p == ".git":
        return ""

    # remove leading slash (repo-root anchor not needed for linguist)
    if p.startswith("/"):
        p = p[1:]

    # directories → match recursively
    if p.endswith("/"):
        p = p + "**"

    return p

def main():
    lines = GITIGNORE.read_text(encoding="utf-8").splitlines()

    patterns = []
    for ln in lines:
        p = normalize(ln)
        if p:
            patterns.append(p)

    # de-duplicate while preserving order
    seen = set()
    uniq = []
    for p in patterns:
        if p not in seen:
            seen.add(p)
            uniq.append(p)

    body = "\n".join(f"{p} linguist-generated=true" for p in uniq) + "\n"

    content = HEADER + body

    # write only if changed (clean git diff)
    if GITATTR.exists():
        old = GITATTR.read_text(encoding="utf-8")
        if old == content:
            print("No changes.")
            return

    GITATTR.write_text(content, encoding="utf-8")
    print(f"Updated {GITATTR}")

if __name__ == "__main__":
    main()
