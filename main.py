"""Dying Laptop Last Words.

Writes a single one-liner (65 characters, under the 120 limit)
to /output/entry.txt, falling back to ./entry.txt when the
output directory cannot be created or written.
"""

import os

LINE = "Tell my 47 open tabs I died as I lived: pretending I'd read them."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
