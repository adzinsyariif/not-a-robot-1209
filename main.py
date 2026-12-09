#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes a single sentence (at most 25 words) proving its writer is a human
to /output/entry.txt. No input files; the sentence lives in this script, so
nothing depends on the working directory.
"""

from pathlib import Path

SENTENCE = (
    "I still cringe hearing my own voicemail greeting from 2019, which "
    "proves no machine would keep a recording it can't stand."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
