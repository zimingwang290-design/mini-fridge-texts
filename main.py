#!/usr/bin/env python3
"""Entry generator: The Fridge Texts at 3AM.

What would a fridge text its owner in the small hours?
The entry inventories the saddest possible contents -- one
weeping cucumber, mustard from 2019 -- then invites the
owner to perform the universal 3 a.m. ritual: stare into
the light, take nothing, pretend it never happened.  The
dated mustard is the detail that makes it feel true.

The contest allows 160 characters; the entry uses 127.
The script keeps the line in a constant, validates it,
and writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 160

ENTRY_STRING = (
    "It's 3 a.m. I'm holding one weeping cucumber and mustard "
    "from 2019. Come stare into my light, then pretend you "
    "were never here."
)


def validate(entry: str) -> None:
    """Guard the 160-character budget and one-line shape."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
