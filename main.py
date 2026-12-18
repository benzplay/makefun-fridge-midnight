#!/usr/bin/env python3
"""Write a one-line joke about opening the fridge at midnight."""

from pathlib import Path

ENTRY = (
    "At midnight I open the fridge for the cake saved for guests, "
    "so I arrive as one: barefoot, whispering, and already holding a fork."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be exactly one line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
