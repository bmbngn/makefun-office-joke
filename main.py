#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off (make.fun entry).

The program writes exactly one sentence to /output/entry.txt: an
original office-life joke, under 200 characters.

How the line was chosen
-----------------------
Drafts considered and set aside:
  * A meeting about having too many meetings -- the stock office joke;
    every third entry in the field will be some version of it.
  * "The company is a family, so I show up at my boss's house for
    dinner" -- good shape, but it circulates already.
  * A quiet room that gains a waiting list and loud calls about the
    booking system -- funny escalation, slightly long in the setup.
  * The team-building retreat -- chosen. The setup borrows the earnest
    language of corporate retreats ("trust falls, conflict resolution")
    and builds a list the reader expects to end with a third soft skill.
    Instead the third item is a concrete, slightly-too-personal fact
    about Dave, and the punchline converts it into an HR outcome:
    remote work as a noise-abatement measure. The laugh comes from the
    collision between the retreat's stated purpose (bringing the team
    together) and its actual result (exiling Dave), and it lands on the
    final words with nothing after them to explain it.
"""

import os

ENTRY = (
    "Our team-building retreat taught us trust falls, conflict "
    "resolution, and that Dave snores through hotel walls \u2014 which is "
    "why Dave now works from home."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): one sentence, under the cap,
# and the joke is in the consequence (Dave works from home) rather than the
# setup. Kept Dave named; a generic "a colleague" tested flatter.
