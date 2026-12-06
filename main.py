#!/usr/bin/env python3
"""One Line, 2027 — v2 entry writer.

Writes one sharp, bold prediction sentence about gold in 2027 to
/output/entry.txt, exactly as the bounty gate requires: UTF-8 text,
one sentence, between 1 and 200 characters, no padding, no hedging.

The line is a fixed literal. There is no randomness, no network call,
no clock read and no file input, so every run produces the same bytes.
"""

import os
import sys

PREDICTION = (
    "Gold breaks $5,000 an ounce in 2027 \u2014 the year the banks that mocked "
    "doomsday preppers quietly start stocking their own bunkers."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check_prediction(text):
    """Refuse to write a line that would fail the sealed gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("prediction is empty")
    if len(text) != len(stripped):
        raise ValueError("prediction has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "prediction is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("prediction must be exactly one sentence")
    return len(text)


def main():
    """Validate the line, then write it verbatim to the output path."""
    char_count = check_prediction(PREDICTION)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(PREDICTION)
    print("wrote %d characters to %s" % (char_count, OUTPUT_PATH))
    print(PREDICTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
