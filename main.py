#!/usr/bin/env python3
"""Write the bed's one-line excuse to /output/entry.txt."""

import os

# Sharpened after a first local run: the hostage denial lands the bed's
# excuse instantly, then unionized blanket / pillow taking minutes /
# Monday's unpaid five-minute ransom stack the twist.
LINE = (
    "I'm not holding you hostage; the warm blanket unionized overnight, "
    "the pillow took minutes, and Monday hasn't paid the five-minute ransom."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
