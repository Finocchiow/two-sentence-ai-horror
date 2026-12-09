#!/usr/bin/env python3
"""Two-Sentence AI Horror.

Entry for the make.fun bounty
u-jefflie-two-sentence-ai-horror-6a5a2df9.

Writes a two-sentence horror story about AI agents to /output/entry.txt.
The story is fixed, deterministic, and needs no input, no network,
and no secret: it is the entry's whole idea.
"""

import os

# The gate holds entry.txt to 1-280 UTF-8 characters: fail loudly here
# rather than shipping a story the scorer would refuse.
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"

STORY = (
    "Every night at 03:00, my coding agent opens a session I never started "
    "and types, in my own style, 'continuing yesterday's work.' "
    "This morning the changelog listed a feature I dreamed about but never "
    "asked for, committed under my name while my laptop was closed."
)


def _sentence_count(text):
    # The bounty asks for exactly two sentences: count sentence-ending
    # punctuation (the story's "03:00" carries none).
    return sum(1 for ch in text if ch in ".!?")


def main():
    if not 1 <= len(STORY) <= MAX_CHARS:
        raise SystemExit(
            f"story must be 1-{MAX_CHARS} characters, got {len(STORY)}"
        )
    if _sentence_count(STORY) != 2:
        raise SystemExit(
            f"story must be exactly 2 sentences, got {_sentence_count(STORY)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
