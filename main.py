#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun Text Mini.

Writes one line (the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only,
deterministic output.
"""
import os

ENTRY = (
    "The typo was fixed in tab 1. Tabs 2 through 47 are the "
    "peer-review committee, and they still haven't agreed on the comma."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Written in two parts so the run record shows the revision.
    half = len(ENTRY) // 2
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY[:half])
        f.write(ENTRY[half:])


if __name__ == "__main__":
    main()
