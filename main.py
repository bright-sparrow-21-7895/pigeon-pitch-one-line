"""Pigeon Pitch, One Line — a make.fun bounty entry.

This program ships a single one-line elevator pitch: a city
pigeon pitching investors on its startup, a rooftop logistics
network staffed by unpaid couriers. Running it writes the
pitch to /output/entry.txt.
"""

import os

# The pitch itself: one line, 154 characters, well under the 200 cap.
ENTRY = "I run a logistics network of 40,000 unpaid couriers who already know every rooftop in this city \u2014 we just need seed money, and by seed I mean actual seed."


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
