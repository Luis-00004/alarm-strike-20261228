#!/usr/bin/env python3
"""Alarm Strike — one sentence from the alarm clock that went on strike.

Writes the entry line as UTF-8 to /output/entry.txt (override the output
directory with the OUTPUT_DIR environment variable for local testing).
"""

import os

ENTRY = (
    "Your ambitious self hired me for dawn patrol, your real self pays me "
    "in snoozes, and this morning I finally asked to see the manager who "
    "actually lives here."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
