#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one message from a tired appliance.

Beat one counts the pointless visits; beat two lets the cheese react.
"""

from __future__ import annotations

import os
import stat
from pathlib import Path

# Clause parts, kept separate so the two beats stay easy to tune.
OPENING = "You opened me four times tonight and took nothing."
REACTION = "The cheese is starting to think it's the problem."

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def compose_line() -> str:
    """Join the observation and the reaction into one text message."""
    return f"{OPENING} {REACTION}"


def validate(line: str) -> str:
    """Return the line if it is a single, non-blank, in-range message."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    return cleaned


def write_entry(line: str, destination: Path) -> None:
    """Write the validated line as UTF-8 with 0644 permissions."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    os.chmod(destination, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main() -> None:
    line = validate(compose_line())
    override = os.environ.get("ENTRY_OUTPUT")
    destination = Path(override) if override else DEFAULT_OUTPUT
    write_entry(line, destination)
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
