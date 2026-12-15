#!/usr/bin/env python3
"""Write a one-line excuse for missing a 9 AM call to /output/entry.txt."""

import os

LINE = (
    "Sorry — wrong 9 AM call. I introduced myself to six strangers, "
    "took notes, and now owe Dave from Finance a Q3 update."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)
    print(f"{len(LINE)} characters (limit: 120) -> {path}")


if __name__ == "__main__":
    main()
