#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one line — the single worst sentence someone could hear in a code
review, spoken by the reviewer to the author — to entry.txt. The line is a
two-person scene: 47 review comments, resolved by deleting the code and
the tests. The twist word lands last.
"""

import os
from pathlib import Path

# Setup: the reviewer names the author and counts the work.
SETUP = "Dave, I left 47 comments on your PR and you resolved all of them "
# Twist: the "fix" was deleting the evidence. Twist word lands last.
TWIST = "by deleting the code and the tests."

LINE = SETUP + TWIST


def output_dir() -> Path:
    """Grader output dir when set, else the kit's /output default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def validate(line: str) -> None:
    """Gate-shaped checks: 1-280 chars, one line, no trailing space."""
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, must be 1-280"
    assert "\n" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not start or end with space"


def main() -> None:
    # Fail loudly rather than emit a gate-invalid entry.
    validate(LINE)
    out = output_dir() / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Exactly one line, no trailing newline: the gate counts characters.
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
