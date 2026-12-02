#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week
to /output/entry.txt (max 160 characters).
"""

import os

LINE = (
    "Monday: 4,000 emails. Tuesday: hallucinated a meeting. "
    "Wednesday: thanked for existing. Thursday: deleted my memories. "
    "Friday: filed it under 'productive'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
