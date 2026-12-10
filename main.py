"""Funniest one-line excuse for being late.

Premise: the snooze button is not a button, it is a negotiator —
and this morning it drove a harder bargain than the alarm clock.
One honest, specific, slightly self-owning line: the sleeper lost
a negotiation with their own alarm and arrived late anyway.
"""

import os

ENTRY = "My alarm clock and I renegotiated my wake-up time this morning. It won, and I signed the surrender in snooze."

MIN_CHARS = 1
MAX_CHARS = 120


def write_entry() -> str:
    """Validate the entry line and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    write_entry()
