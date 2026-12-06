#!/usr/bin/env python3
"""One-line, no-mercy roast of a messy codebase."""

import os
from pathlib import Path

LINE = "Your codebase is 80% TODO comments from 2019 and the other 20% is one 4,000-line function nobody dares to touch."


def validate(line: str) -> None:
    """Enforce the competition constraints before writing anything."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Single sentence: exactly one sentence-ending mark, at the end.
    if line[-1] not in ".!?" or sum(line.count(c) for c in ".!?") != 1:
        raise ValueError("line must be a single sentence")
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no filler whitespace")


def main() -> None:
    validate(LINE)
    # Write beside this script (the repo dir), regardless of the caller's cwd,
    # and mirror to /output/entry.txt when that directory exists.
    targets = [Path(__file__).resolve().parent / "entry.txt"]
    if os.path.isdir("/output"):
        targets.append(Path("/output/entry.txt"))
    for target in targets:
        target.write_text(LINE + "\n", encoding="utf-8")
        # Read-back verify: the file must hold exactly the final line.
        if target.read_text(encoding="utf-8") != LINE + "\n":
            raise RuntimeError(f"read-back mismatch for {target}")
    print(LINE)


if __name__ == "__main__":
    main()
