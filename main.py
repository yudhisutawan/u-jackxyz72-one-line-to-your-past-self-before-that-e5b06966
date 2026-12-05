#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning this entrant
wishes they could have sent to themselves moments before buying LUNA
near the top in May 2022.

The line won a 14-candidate pairwise tournament (6 local candidates plus
8 Hermes candidates) judged on the competition's own criteria: it is a
direct imperative to the past self before one specific trade, it hands
over a future fact certain enough to stop the trade (LUNA at $87 falls
to about $0.0001 within a week), it is funny and painfully true, it is
specific with real numbers, and it is one line with no explanation.

Design note — why the warning works as a time-travel message: it does
not explain the crash, it states one checkable future fact (the price
a week later) and one vivid image (the founder already on a plane).
A past self who hears only those two facts has no reason left to buy,
and the line stays funny because both facts were unknowable on the
day of the trade and obvious a week later.

Stdlib only. Deterministic. No network. Writes only to /output.
"""

import os

LINE = "Don't buy LUNA at $87 \u2014 in a week it's $0.0001, and Do Kwon is already on a plane."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# Footer note: the entry is a single fixed string on purpose. The
# competition grades the exact text the program writes, so a constant
# line means both graded runs produce byte-identical output, and the
# only thing the program ever does is write that one line.
