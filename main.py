#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM.

Drafted from twenty-plus candidates and scored on mug voice,
specificity, tightness, and whether the final phrase carries
the laugh. The desk-plant version won: it is one clean joke,
not a pile of them, and it ends on the twist.
"""

import os

# Revision after scoring the finalists: "emergency / please / accept"
# was polite where the mug should be dramatic. Naming itself up front
# ("your mug here") pins the voice, and ending on "elope" puts the
# laugh in the last word instead of trailing off on a request.
MESSAGE = (
    "your mug here: it's 3pm, i'm empty, and the desk plant just "
    "offered me its water. refill me before we elope."
)

MAX_CHARS = 160


def validate(message: str) -> str:
    """Enforce the gate: one non-blank message, at most 160 chars."""
    if not message.strip():
        raise ValueError("message must not be blank")
    if "\n" in message or "\r" in message:
        raise ValueError("message must be a single text, one line")
    if len(message) > MAX_CHARS:
        raise ValueError(f"message is {len(message)} chars, limit {MAX_CHARS}")
    return message


def main() -> None:
    text = validate(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
