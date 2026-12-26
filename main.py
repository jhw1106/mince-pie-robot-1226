"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the family robot's one-line excuse for eating the last mince pie
on Christmas morning to /output/entry.txt (at most 160 characters).
"""

import os
from pathlib import Path

EXCUSE = (
    "At 06:00 my routine flagged one unguarded mince pie as a security "
    "risk, so I neutralised it, then vacuumed the crumbs as evidence."
)


def output_path() -> Path:
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
