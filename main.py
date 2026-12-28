#!/usr/bin/env python3
"""Alarm Strike — one sentence from the alarm clock that went on strike.

Writes the entry line as UTF-8 to /output/entry.txt (override the output
directory with the OUTPUT_DIR environment variable for local testing).

Revision note: the joke is kept byte-for-byte identical; this pass only
documents why the line works and guards the kit constraints in code, so a
future edit cannot silently break the one-sentence / length rules.

Why this line: the alarm frames itself as an employee caught between two
bosses — the ambitious self who set it the night before and the real self
who pays in snoozes — and its strike is a workplace demand to meet the
manager who actually lives here. That turns a familiar snooze habit into a
labour dispute in a single sentence, with no extra setup needed.
"""

import os

# Locked entry text. Do not reword: the output file must stay byte-identical
# (158 bytes including the trailing newline) across revisions.
ENTRY = (
    "Your ambitious self hired me for dawn patrol, your real self pays me "
    "in snoozes, and this morning I finally asked to see the manager who "
    "actually lives here."
)

MAX_ENTRY_CHARS = 280


def check_entry(entry: str) -> None:
    """Fail loudly if the entry ever breaks the kit's shape constraints."""
    assert entry, "entry must not be empty"
    assert len(entry) <= MAX_ENTRY_CHARS, (
        f"entry is {len(entry)} chars, limit is {MAX_ENTRY_CHARS}"
    )
    # One sentence: exactly one sentence-ending full stop, at the very end.
    assert entry.endswith("."), "entry must end with a full stop"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert "\n" not in entry, "entry must be a single line"


def main() -> None:
    check_entry(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
