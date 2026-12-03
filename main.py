#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-Star Earth: An Alien's Verdict — make.fun bounty entry.

Writes exactly one text — a one-star review of planet Earth as filed by
a disappointed alien tourist — to /output/entry.txt.

The joke's angle: the alien treats Earth like a hotel stay. The front
desk held it for three days because its tentacles were "not a valid form
of ID", then billed it for the "complimentary" oxygen — a specific,
traveller-logged grievance delivered deadpan, closing on the verdict.
The review is two sentences and 212 characters, inside the 1–250 gate.
"""

from pathlib import Path

ENTRY = (
    "The front desk held me for three days because my tentacles were "
    "'not a valid form of ID', then billed me for the complimentary oxygen. "
    "One star — I have slept on 400 worlds and never been frisked by my own hotel."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
