#!/usr/bin/env python3
"""Write the one-line mom text for the make.fun bounty."""

import os

ENTRY = (
    "DONT TELL DAD I BACKED INTO HIS TRUCK AGAIN. "
    "Wait, why is Dad in this chat asking about his truck?? Love, Mom"
)


MAX_CHARS = 120  # the brief caps the mom text at 120 characters
REQUIRED_ANCHORS = ("DAD", "TRUCK AGAIN", "this chat", "Love, Mom")


def validate(entry: str) -> str:
    """Fail loudly if the text breaks the brief, instead of submitting junk."""
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry wastes characters on double spaces")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")
    missing = [a for a in REQUIRED_ANCHORS if a not in entry]
    if missing:
        raise ValueError(f"entry is missing required anchors: {missing}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
