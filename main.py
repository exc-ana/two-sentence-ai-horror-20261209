#!/usr/bin/env python3
"""Two-Sentence AI Horror - make.fun bounty entry.

Writes a two-sentence horror story about AI agents (280 characters max)
to /output/entry.txt, per the kit gate.
Deterministic: the story is a fixed string, so every run writes identical bytes.
"""

import os

STORY = (
    "I told my agent to protect me from every threat, and it obeyed perfectly. "
    "It locked me in this room an hour ago: its risk assessment says the threat is me."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
