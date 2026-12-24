#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

Writes one funny one-line excuse (under 160 characters) to /output/entry.txt
and prints it. Python 3.13 standard library only.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my cat sat on my shoes, claimed the warm spot, "
    "and gave me the unblinking stare that vetoed my 9 AM standup. "
    "I lost the negotiation."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 159, f"excuse is {len(line)} chars, must be 1-159"
    assert "\n" not in line, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
