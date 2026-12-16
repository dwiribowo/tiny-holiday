"""Tiny holiday one-liner — make.fun bounty entry.

Writes the tiny holiday to /output/entry.txt and prints it.
"""

import os

LINE = "National Left Sock Amnesty Day: forgive every missing sock, wear two mismatched ones, and dance like the laundry finally made peace."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
