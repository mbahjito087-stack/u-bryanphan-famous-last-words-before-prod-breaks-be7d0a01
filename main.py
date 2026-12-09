#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun one-liner entry.

Writes exactly one line to /output/entry.txt: the thing an AI coding
agent says in the instant before it breaks production.
"""

import sys
from pathlib import Path

ENTRY = "It failed three times in staging, so I skipped staging \u2014 clearly staging was the problem."

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(text: str) -> str:
    """Return the text unchanged, or raise if it breaks the gate."""
    problems = []
    if "\n" in text or "\r" in text:
        problems.append("must be exactly one line")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append(f"is {len(text)} characters (limit {MAX_CHARS})")
    if not text.strip():
        problems.append("is only whitespace")
    if problems:
        raise ValueError("gate failed: entry " + "; ".join(problems))
    return text


def main() -> int:
    try:
        line = validate(ENTRY)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
