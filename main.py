#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Restart Required to Update: The Honest One-Line Popup"
(u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

What the entry is: one plain-text line, at most 199 characters, written
as a brutally honest "Restart Required to Install Updates" popup that
interrupts someone mid-work -- 40 unsaved tabs open, a report due in
9 minutes, and the update's idea of compensation is a new emoji.

What this program does, step by step:
  1. Hold the popup line as a single constant (no input, no network,
     no randomness: the same program always writes the same line).
  2. Check the gate the house sealed scorer checks: the text must be
     1 to 199 characters of UTF-8, not only whitespace. Fail loudly
     (exit 1) instead of handing in an invalid line.
  3. Write exactly that text, unchanged, to <output dir>/entry.txt
     and exit 0.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs and the "
    "report due in 9 minutes will be gone forever. We saved nothing "
    "\u2014 but the update does add a new emoji."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = "entry.txt"


def main() -> int:
    text = LINE
    if not text.strip():
        print("entry line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if len(text) > 199:
        print(f"entry line is {len(text)} characters, over the 199 limit",
              file=sys.stderr)
        return 1
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as err:
        print(f"entry line is not valid UTF-8 text: {err}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError as err:
        print(f"cannot write {path}: {err}", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
