#!/usr/bin/env python3
"""Emit the bundled product-photo prompt formula as entry.txt.

The grader runs this file from an unrelated working directory with the
repository mounted read-only, so every path is resolved from __file__
and the only write goes to $MAKEFUN_OUTPUT_DIR (default /output).
Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 780
MAX_WORDS = 120


def load_entry(source: Path) -> bytes:
    """Read the bundled entry and enforce the competition gate."""
    raw = source.read_bytes()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not UTF-8
    if not text.strip():
        raise ValueError("entry.txt is empty or only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry.txt has {len(text)} characters; limit is 1-{MAX_CHARS}"
        )
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry.txt has {words} words; limit is {MAX_WORDS}")
    # A truncated or mis-edited bundle would pass the size gate yet score
    # nothing: the formula needs both swap slots and its filled example.
    for marker in ("[PRODUCT]", "[COLOR/MATERIAL]", "EXAMPLE:"):
        if marker not in text:
            raise ValueError(f"entry.txt is missing required marker {marker!r}")
    return raw


def main() -> int:
    repo_dir = Path(__file__).resolve().parent
    source = repo_dir / "entry.txt"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination = out_dir / "entry.txt"

    try:
        payload = load_entry(source)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)

    if destination.read_bytes() != payload:
        print("error: written entry.txt does not match bundled entry.txt",
              file=sys.stderr)
        return 1

    text = payload.decode("utf-8")
    print(f"wrote {destination}: {len(text)} chars, {len(text.split())} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
