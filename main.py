#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2.
"""

from pathlib import Path

LINE = (
    "I renamed every variable to data2 so there is one name to learn, "
    "one search that finds everything, and no naming debate left to have."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
