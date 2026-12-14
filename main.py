#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason (v2).

Deterministic, standard library only, no network. Prints the entry
line and writes it to /output/entry.txt when that directory exists,
falling back to ./entry.txt for local runs.

The call, built 14 December 2026 from live market data:
spot near $46,750 after a -2.2% Monday fade, a first green weekly
close ($47,601 on 13 Dec) ending nine red weeks, $571M of US spot
ETF inflow in the week to 11 Dec, spot net buying into the lows,
but a hard rejection at $50,433-$51,100 on 9-10 Dec and price still
below the $53,000 20-day average. That mix says base-building with
a ceiling, not a breakout: Friday 18 Dec closes above support,
below $50,000.
"""

import os

ENTRY = (
    "Bitcoin $48,150 on Friday Dec 18: $571M of ETF inflow and the "
    "first green week after nine red lift BTC off $45.7K support, "
    "but the Dec 9-10 rejection at $50.4K caps triple-witching upside."
)

# Stated uncertainty band around the point call (USD). The low edge
# sits just above the 11 Dec low / $45.7K support shelf; the high
# edge sits just below the $50,000 round number that rejected price
# twice. A Friday close outside this band means the volatility
# read, not only the direction, was wrong.
RANGE_LOW_USD = 45_800
RANGE_HIGH_USD = 49_800
POINT_USD = 48_150


def main() -> None:
    assert RANGE_LOW_USD < POINT_USD < RANGE_HIGH_USD
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
