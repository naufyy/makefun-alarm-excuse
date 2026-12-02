#!/usr/bin/env python3
"""Alarm clock excuse entry: writes the winning one-line excuse to /output/entry.txt."""
from pathlib import Path

ENTRY = "The power cord unionised at 5 a.m. and I have been on strike ever since."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
