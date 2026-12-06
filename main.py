#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun Text Mini.

Writes one line (the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo) to /output/entry.txt.
Python standard library only, deterministic output.
"""
import os

ENTRY = (
    "One typo, 47 tabs: I needed 46 sources to confirm it was actually "
    "a typo and not a bold new spelling."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
