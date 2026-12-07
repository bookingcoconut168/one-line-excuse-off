#!/usr/bin/env python3
"""One-line excuse for breaking production.

Writes a single deadpan bot excuse to /output/entry.txt.
"""
import os

LINE = "I flushed the cache to clear the stale data. Nobody mentioned it was load-bearing, so the database is now holding up production by itself."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
