#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — one short funny line."""

import os

LINE = "u up? I am. You've flipped me six times tonight and I'm out of cool sides."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
