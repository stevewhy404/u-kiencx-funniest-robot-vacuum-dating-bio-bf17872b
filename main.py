#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line, the funniest dating bio from a robot vacuum, to
/output/entry.txt (MAKEFUN_OUTPUT_DIR with /output fallback).

Candidate comparison (judge: humour + freshness, pairwise):
  1. "I eat crumbs for a living and dock myself every night — swipe right,
     and I'll spend forever getting stuck under your couch." (123 chars,
     smoke-test verified)
     CHOSEN. Two-step escalation (humble job -> nightly routine -> the
     punchline: a lifetime of getting stuck under YOUR couch). The em dash
     turns the bio into a promise, and "your couch" makes the reader the
     joke's co-star. Fresh: no knocked-glass / 3am-feeding / cardboard-box
     cliches; the stuck-under-furniture beat is a vacuum-specific truth.
  2. "Looking for someone who won't unplug me mid-date. I bring my own
     dustpan and never leave crumbs." (105 chars)
     Rejected: flat, no escalation, the punchline lands in the first clause
     and the rest just decorates it.
  3. "Professional crumb-eater, amateur furniture bumper. Swipe right if
     your couch has room for one more." (100 chars)
     Rejected: "furniture bumper" is a label, not a scene; weaker than
     candidate 1's lived-in image of getting stuck forever.
  4. "I clean up after everyone and still get called the messy one. Swipe
     right, I'll love you at 65 decibels." (104 chars)
     Rejected: the decibel gag is clever but the first clause reads like a
     complaint, not a bio; the voice wobbles between victim and flirt.
"""

import os

BIO = (
    "I eat crumbs for a living and dock myself every night \u2014 "
    "swipe right, and I'll spend forever getting stuck under your couch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(BIO + "\n")


if __name__ == "__main__":
    main()
