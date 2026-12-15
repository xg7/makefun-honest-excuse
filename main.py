#!/usr/bin/env python3
"""Entry for make.fun bounty: The Honest Excuse.

Repo: xg7/makefun-honest-excuse
One line: the excuse you give your boss for missing a deadline, honest
enough that it might actually work. Funny first, then honest, then a
recognisable working week.
"""

from pathlib import Path

ENTRY = (
    "My deadline slipped because I spent Thursday in a 'quick sync' that ate "
    "the whole afternoon, and by Friday I was too honest with myself to fake "
    "the progress report."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert "deadline" in ENTRY.lower(), "entry must name the missed deadline"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"
assert ENTRY.endswith("."), "entry must end with a period: one sentence"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
