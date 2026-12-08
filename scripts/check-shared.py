#!/usr/bin/env python3
"""Fail when the nav or footer blocks differ across the public pages."""

import difflib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1] / "site"
PAGES = ("index.html", "advisory.html", "score.html", "sponsor.html")
BLOCKS = ("nav", "footer")


def extract(html, tag):
    match = re.search(r"<{tag}\b[^>]*>.*?</{tag}>".format(tag=tag), html, re.DOTALL)
    return match.group(0) if match else None


def main():
    found = {}
    missing = False
    for name in PAGES:
        path = ROOT / name
        if not path.is_file():
            print(f"missing page: {name}", file=sys.stderr)
            missing = True
            continue
        html = path.read_text(encoding="utf-8")
        found[name] = {}
        for tag in BLOCKS:
            block = extract(html, tag)
            if block is None:
                print(f"{name}: missing <{tag}>", file=sys.stderr)
                missing = True
            else:
                found[name][tag] = block
    if missing:
        return 1

    failed = False
    base = PAGES[0]
    for tag in BLOCKS:
        reference = found[base][tag]
        for name in PAGES[1:]:
            current = found[name][tag]
            if current == reference:
                continue
            failed = True
            print(f"{tag} differs: {base} vs {name}", file=sys.stderr)
            diff = difflib.unified_diff(
                reference.splitlines(),
                current.splitlines(),
                fromfile=f"{base} <{tag}>",
                tofile=f"{name} <{tag}>",
                lineterm="",
            )
            print("\n".join(diff), file=sys.stderr)
    if failed:
        return 1
    print("nav and footer match on " + ", ".join(PAGES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
