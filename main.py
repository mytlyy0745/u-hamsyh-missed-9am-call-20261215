#!/usr/bin/env python3
"""Write a one-line excuse for missing a 9 AM call to /output/entry.txt."""

import os

LINE = (
    "Sorry — I joined the wrong 9 AM call, introduced myself to six "
    "strangers, and leaving felt ruder than missing yours."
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
