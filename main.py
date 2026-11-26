#!/usr/bin/env python3
"""One Star, Five Stars for the Food.

Writes a single-sentence alien tourist review of Earth to /output/entry.txt.
Fully deterministic: fixed text, no randomness, no clock, no model calls.
Standard library only.
"""

import os

ENTRY = (
    "One star: Earth's gravity kept stealing my luggage, the locals worship "
    "glowing rectangles, yet the fried chicken alone almost justifies the "
    "40-light-year trip."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
