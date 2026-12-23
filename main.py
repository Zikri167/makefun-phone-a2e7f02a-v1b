#!/usr/bin/env python3
"""Write one desperate phone-at-1% excuse line to the entry file."""

import os

LINE = (
    "I'm at 1%: charger in ten seconds or I die holding your unsent "
    "'sorry, I was wrong' text and tomorrow's alarm hostage, coward."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")

    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(os.getcwd(), "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
