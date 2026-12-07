#!/usr/bin/env python3
"""Write one quantum one-liner to /output/entry.txt."""

import os

LINE = "I ran your code in superposition: it worked, it crashed, and somehow both versions are now in production."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
