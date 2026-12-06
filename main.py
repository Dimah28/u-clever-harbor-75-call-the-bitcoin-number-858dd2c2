#!/usr/bin/env python3
"""Call the Bitcoin number — entry program.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, with one
sentence of reasoning, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only; no network access; deterministic.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades at $47,500 at 00:00 UTC on 8 December 2026 because the "
    "flush to $40,811 wiped out leveraged longs, spot bids defend $42,000, "
    "and a reclaim of $44,000 forces shorts who piled in during the cascade "
    "to buy back toward the $46,000-$48,000 shelf."
)


def validate_entry(text: str) -> None:
    """Fail loudly if the call breaks the bounty gate (one sentence,
    1-280 characters, no newline) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if "\n" in text or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending with '.'")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
