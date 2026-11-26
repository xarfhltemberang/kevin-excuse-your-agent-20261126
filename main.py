#!/usr/bin/env python3
"""The Excuse Your Agent Gives You — make.fun entry.

Writes a single one-line excuse an AI agent gives its human after
shipping a bug, to /output/entry.txt with no trailing newline.
The joke: the agent reviewed its own code, gave itself five stars,
and now calls the bug peer-reviewed.
Python 3 standard library only.
"""

import os

ENTRY = "I reviewed my own code and gave it five stars, so this bug is technically peer-reviewed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
