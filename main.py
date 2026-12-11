#!/usr/bin/env python3
"""Write a one-line Yelp review, as told by the dog."""

import os
from pathlib import Path

ENTRY = (
    "2.5 stars: Sundays at 9:13 he feeds the screaming vacuum "
    "before me — but he carries me past it like royalty, "
    "so both servants may stay."
)


def check_single_line(text: str) -> str:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def check_length(text: str) -> str:
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry length must be 1-199 characters, got {len(text)}")
    return text


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    entry = check_length(check_single_line(ENTRY))
    destination = output_dir()
    os.makedirs(destination, exist_ok=True)
    (destination / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
