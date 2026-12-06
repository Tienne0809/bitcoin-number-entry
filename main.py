#!/usr/bin/env python3
"""Call the Bitcoin number -- u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one price call (a definite Bitcoin price number for 00:00 UTC on
8 December 2026, plus one sentence of reasoning) to /output/entry.txt.

Pure stdlib, no network, no secrets, no input files: the entry text is a
constant, so every run writes byte-identical output.
"""

import os

ENTRY = (
    "Bitcoin $41,800 at 00:00 UTC on 8 December 2026. "
    "After a 28% slide in a week to $43,100, desks de-risk into the "
    "Dec 9 FOMC decision, a 25bp hike at ~90% odds, so bids thin and "
    "price gives back another leg."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
