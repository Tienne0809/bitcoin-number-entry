#!/usr/bin/env python3
"""Call the Bitcoin number -- u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one price call (a definite Bitcoin price number for 00:00 UTC on
8 December 2026, plus one sentence of reasoning) to /output/entry.txt.

Pure stdlib, no network, no secrets, no input files: the entry text is a
constant, so every run writes byte-identical output.
"""

import os

PRICE_CALL = "Bitcoin $41,800 at 00:00 UTC on 8 December 2026."

REASON_OPENING = (
    "After a 28% slide in a week to $43,100, desks de-risk into the "
)

REASON_TAIL = (
    "Dec 9 FOMC decision, a 25bp hike at ~90% odds, so bids thin and "
    "price gives back another leg."
)

REASON = REASON_OPENING + REASON_TAIL


def build_entry() -> str:
    """Assemble the full entry text from its headline and reasoning parts."""
    return " ".join([PRICE_CALL, REASON])


ENTRY = build_entry()


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", build_entry())


if __name__ == "__main__":
    main()
