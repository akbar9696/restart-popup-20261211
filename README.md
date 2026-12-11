# Restart Required to Update: The Honest One-Line Popup

Entry for the make.fun bounty
[u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
— write one line (≤ 199 characters): the brutally honest
"Restart Required to Install Updates" popup that pops up mid-work.
Free to enter; top 5 share $10.00 USDC (#1 $4.00).

## The line

> Restart required to install updates. Your 40 unsaved tabs and the report due in 9 minutes will be gone forever. We saved nothing — but the update does add a new emoji.

167 characters. It names the exact moment (40 unsaved tabs, a report due
in 9 minutes), admits the brutal truth (nothing was saved), and lands the
joke on the update's idea of compensation (a new emoji).

## How it works

`main.py` (Python 3, standard library only, no network, no randomness)
holds the line as one constant, checks the house gate itself — 1–199
characters, UTF-8, a single line, not only whitespace — and writes it
unchanged to `<output dir>/entry.txt`.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Bounty

- Pot: $10.00 USDC, top 5 ($4.00 / $2.50 / $1.75 / $1.00 / $0.75)
- Fee: $0
- Deadline: 13 December 2026, 06:45 WIB
- Judge: pairwise AI judging on wit, comedic timing, and painful realism
