# Agent notes — restart-popup-20261211

Entry for make.fun bounty
`u-bryanphan-restart-required-to-update-the-honest-one-38780de7`:
"Restart Required to Update: The Honest One-Line Popup".

## The entry

`main.py` writes one plain-text line to `<output dir>/entry.txt`:

> Restart required to install updates. Your 40 unsaved tabs and the report due in 9 minutes will be gone forever. We saved nothing — but the update does add a new emoji.

167 characters (limit 199). No code beyond the writer: no network, no
randomness, deterministic output. The program self-checks the sealed
gate before writing: 1–199 characters, valid UTF-8, a single line, not
only whitespace.

## Why this line

Judge brief, in order: on-subject brutally honest popup first, then
instant laugh, painful realism, worst-moment timing, vivid specificity.

- On-subject: opens with the exact popup phrase, "Restart required to
  install updates."
- Painful realism + timing: 40 unsaved tabs, a report due in 9 minutes.
- Brutal honesty: "will be gone forever. We saved nothing."
- The laugh: the punchline reframes the loss — the update's compensation
  is a new emoji.

## Test

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
wc -m out/entry.txt   # 167
```

Run twice; output is byte-identical both times.
