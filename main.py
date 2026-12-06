#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun Text Mini.

Writes a single line (the funniest reason an AI agent gives for
opening 47 browser tabs to fix a single typo) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
"""
import os

ENTRY = (
    "The typo was fixed in tab 2. Tabs 3 through 47 are just me "
    "making sure the typo didn't have an alibi."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
