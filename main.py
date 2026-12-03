#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow -- make.fun entry (program/v1).

Writes one short Bitcoin price forecast to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: no network, no randomness, no
clock -- the same bytes on every run.

The forecast was researched at build time, 3 Dec 2026 (22:20 WIB):
- BTC fell 9.6% in 24h (CoinGecko) to an intraday low of $50,732 (Kraken),
  after opening the day at $58,866 and topping at $59,557.
- The flush was bought hard: price reclaimed $53,800 within the same day.
- The call, $55,100, is the 50% retrace of the $59,557 -> $50,732 drop
  (midpoint $55,144.5, rounded to the nearest hundred).
- Invalidation: a break of $50,732 opens $48,000; first support above is
  $53,000, the level dip buyers defended on the way back up.
- Target: the close of Sunday 6 Dec 2026, the day after entries close.

Gate: the text is 232 UTF-8 characters, inside the 1-280 range.
"""

import os

FORECAST = (
    "Bitcoin closes Dec 6 at $55,100. The 9.6% flush to $50,732 was bought "
    "hard, reclaiming $53,800, and half of the $59,557-$50,732 drop retraced "
    "points to $55,100. Dip buyers defend $53,000 first. Wrong if $50,732 "
    "breaks: then $48,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
