# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/vedreal/past-self-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/vedreal/past-self-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the make.fun bounty
[u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966):
one line, the warning you wish you could send back to yourself right before
that one trade.

## The line

> Past self, do not buy Bitcoin at $126,080, in sixty days it will be $44,000 and your stop-loss will just be a screenshot you stare at.

134 characters. It names the exact top price (Bitcoin's all-time high, 6 Oct
2025) and the exact price sixty days later (about $44,000 on 5 Dec 2025-2026),
so a past self hearing it would not make the trade.

## How it was chosen

Seven candidate lines were drafted and scored in writing against every
criterion in the kit's judge rubric (see `candidates.md`). This line scored
24/25, tied best, and won the tie-break on sharpness: the exact top-to-crash
price pair is the most direct stop-signal of the seven.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Deterministic:
the same bytes on every run.

## Files

- `main.py` — the entrypoint, writes the line to the output directory.
- `candidates.md` — all seven candidates with rubric scores and the decision.
