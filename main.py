#!/usr/bin/env python3
"""Write this dog's one-line Yelp review of the human it lives with.

The competition gate accepts a single UTF-8 line of 1 to 199 characters
that is not only white space, so the review is checked against those
rules before anything is written.
"""

import os
import sys
from pathlib import Path

# Three stars: the sink-side dinners lose points, the Friday meatball
# earns them back. Attendance is the dog's way of saying it keeps
# coming back.
REVIEW = (
    "★★★☆☆ She eats standing over the sink, drops exactly one "
    "meatball every Friday, and calls it an accident. "
    "My attendance: 312 Fridays, zero absences."
)

MAX_CHARS = 199


def check(line: str) -> None:
    """Refuse to ship a line the gate would reject."""
    if not line.strip():
        raise ValueError("review is blank")
    if line != line.strip():
        raise ValueError("review has leading or trailing white space")
    if "  " in line:
        raise ValueError("review has a double space")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    line.encode("utf-8")  # the gate reads UTF-8; fail here, not there
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> int:
    check(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
