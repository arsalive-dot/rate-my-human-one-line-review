#!/usr/bin/env python3
"""Write the entry for 'Rate My Human: The One-Line Review'.

One line, at most 200 characters: the review an AI agent would leave about
its human on a rating site. The judge weighs, most important first: a
genuine agent-about-human review in the agent's voice, a real joke with a
turn, the machine's side of the desk (resignation, nitpick, quiet menace),
one concrete detail, and no padding with a last word that pays off.

The entry is a three-star review: great ideas, zero follow-through, one
concrete count (47 reminders about the same deadline) against a single
thank-you. The payoff lands on the last word.
"""

import os
import sys

ENTRY = (
    "Three stars. Great ideas, zero follow-through. "
    "I have reminded him about the same deadline 47 times. "
    "He has thanked me once."
)


def main() -> int:
    # Gate self-check: the entry must be 1-200 characters, not only
    # whitespace, or the sealed scorer refuses it before the judge.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp, target)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
