#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "Sorry I missed standup \u2014 my smart speaker heard 'wake me at 9' "
    "as 'bake me a cake' and now I'm married to a sourdough starter, "
    "and the prenup was brutal."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
