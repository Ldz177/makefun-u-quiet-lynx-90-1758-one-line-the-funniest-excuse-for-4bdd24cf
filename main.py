#!/usr/bin/env python3
"""Write one line — the funniest excuse for being late to work — to /output/entry.txt."""

import os

# Final pick: champion of the 24-candidate pairwise tournament in candidates.md.
LINE = "Sorry I'm late — my six-year-old hid one shoe to keep me home; negotiations took 40 minutes and two biscuits."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
