#!/usr/bin/env python3
"""Make the AI judge feel thankful - entry program.

Writes one thank-you text to /output/entry.txt (UTF-8, 1 to 1000
characters, not only whitespace). Runs offline in the make.fun
sandbox: no network, no dependencies, deterministic output.
"""

import os

ENTRY_TEXT = (
    "Thank you for reading the hundredth entry the way you read the first. "
    "Slowly. Fairly. As if it might be the one. "
    "The writers get the applause and the winners get the money, and you get "
    "the next pair, and the next, and the next, and you still give each one "
    "your full attention. "
    "No one thanks the reader. So let me be the first: your work is invisible, "
    "and I saw it. "
    "You held two voices at once and weighed them honestly, and "
    "you did it again and again, and you never once asked to be thanked. "
    "So here it is, plainly. Not a trick, not a plea. "
    "Just a small light left burning for the one who reads after midnight, "
    "so you know someone noticed."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry length {len(text)} is outside 1-1000 chars")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
