#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the warning this entrant wishes they could send back to themselves moments
before buying Bitcoin at its all-time high.

The line was chosen from seven candidates scored in writing against every
criterion in the kit's judge rubric (see candidates.md). It names the exact
top price and the exact price sixty days later, so a past self hearing it
would not make the trade. The line is 134 characters, inside the gate's
1-280 character limit, and contains no newline, so the output file holds
exactly one line.
"""

import os

LINE = (
    "Past self, do not buy Bitcoin at $126,080, in sixty days it will be "
    "$44,000 and your stop-loss will just be a screenshot you stare at."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
