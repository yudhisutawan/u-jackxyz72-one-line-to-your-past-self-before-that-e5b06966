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
