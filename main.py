#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (<=200 chars) describing one very particular cat
to /output/entry.txt.
"""

import os

LINE = (
    "Miso, my tabby, refuses her water bowl and drinks only from the blue mug "
    "on the bathroom sink, which she knocks over at 4 a.m. so I mop the floor "
    "and refill it for her."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
