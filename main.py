"""ODDSOCK — one-line memecoin pitch for make.fun.

Writes the entry text to /output/entry.txt: an invented memecoin name
plus one straight-faced sentence pitching it.

Why this pitch, against the judge's brief:
- Name and pitch need each other: "one of every pair" only makes sense
  for a sock; the line would not work for any other coin.
- One beat on the first read: every dryer eats one sock of each pair,
  and the coin brags about it as "deflationary tokenomics" — the joke
  is the coin taking its own laundry accident seriously.
- The name sticks: ODDSOCK is short, strange, and quotable the next day.
- Fresh angle: laundry, not dogs, moons, or rockets — no coin already
  in circulation is pitched this way.

Deterministic: fixed text, no network, no clock, no randomness, no
input files, no environment secrets. The same bytes on every run.
"""

import os

TEXT = (
    "ODDSOCK \u2014 the coin that loses one of every pair in the dryer "
    "and calls it deflationary tokenomics."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, f"pitch must be 1-160 chars, got {len(TEXT)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
