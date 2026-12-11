#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Deterministic entry: writes one fixed Yelp-style review, from the dog's
point of view, to /output/entry.txt. No input, no randomness, no network.
"""

import os

ENTRY = (
    "\u2605\u2605\u2605\u2605\u2606 The couch is five stars, the roommate is not: "
    "he eats my biscuits 'to test freshness,' snores through my 3 a.m. "
    "patrol, but the 6 p.m. belly rubs keep me renewing the lease."
)
# 179 characters, 189 bytes UTF-8: inside the 1-199 gate, no trailing newline
# so the file is byte-identical on every run (reproduces 100%).


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 199) or not text.strip():
        raise SystemExit("entry fails the 1-199 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
