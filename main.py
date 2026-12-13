#!/usr/bin/env python3
"""Human in the Loop — AI Coworker One-Liner Sprint entry.

Writes a single one-liner (1-120 characters, one line, UTF-8) to
``entry.txt`` inside the output directory. The output directory is taken
from the ``MAKEFUN_OUTPUT_DIR`` environment variable when set, and falls
back to ``/output`` otherwise, matching the competition gate.
"""

import os
import sys
from pathlib import Path

TITLE = "Human in the Loop"

LINE = (
    "I promoted my AI coworker; now it delegates to me "
    "and calls it 'human in the loop.'"
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate(line: str) -> None:
    """Raise ValueError unless *line* satisfies the one-liner gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"line must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line (no newline characters)")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")


def output_path() -> Path:
    """Return the path of entry.txt inside the chosen output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def write_entry(line: str = LINE) -> Path:
    """Validate *line* and write it as UTF-8 to the output path."""
    validate(line)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    return path


def main(argv: list[str]) -> int:
    if "--verify" in argv:
        validate(LINE)
        # Round-trip through UTF-8 so an unencodable character would fail
        # here rather than at judging time.
        assert LINE.encode("utf-8").decode("utf-8") == LINE
        print(f"PASS: {TITLE!r} line is {len(LINE)} chars, single line")
        print(LINE)
        return 0
    path = write_entry()
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
