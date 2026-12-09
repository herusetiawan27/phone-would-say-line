# SPDX-License-Identifier: MIT
"""Emit the phone's one line for the judge."""
import os

PHONE_LINE = (
    "You unlocked me 143 times today, then asked where your keys "
    "were while holding me—so no, I'm not the one who's lost."
)


ENTRY_PATH = "/output/entry.txt"


def emit_phone_line() -> None:
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as handle:
        handle.write(PHONE_LINE + "\n")
    print(PHONE_LINE)


if __name__ == "__main__":
    emit_phone_line()
