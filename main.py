"""Printer excuse entry.

Writes a single excuse line (<=160 characters) to /output/entry.txt.
"""

import os

LINE = (
    "The printer didn't die; it read the deadline, chose violence, "
    "and is now blinking PC LOAD LETTER like it's a ransom note."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
