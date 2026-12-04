#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case — make.fun entry.

Running this script writes the entry sentence to entry.txt.
"""

from pathlib import Path

ENTRY = """$92,400 at 14:00 UTC on Dec 5 — Bitcoin will do exactly what it did yesterday: whatever makes the loudest guy on your timeline wrong, after one last shakeout wick."""


def main() -> None:
    path = Path(__file__).resolve().parent / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
