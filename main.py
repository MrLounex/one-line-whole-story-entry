"""One Line, One Whole Story entry: a complete tiny story.

Writes a single line to ``/output/entry.txt`` (or ``$OUTPUT_DIR``),
validated against the bounty gate before anything touches disk.
"""

import os
from pathlib import Path

# Character, turn and landing in one breath: loss -> ownership -> mercy.
STORY = (
    "She sold her wedding ring to buy the bakery that fired her, hired "
    "her ex as dishwasher, and on opening day handed him the first warm "
    "croissant with a note: 'Now we both rise.'"
)
LIMIT = 240  # gate: 1-240 UTF-8 characters, one line
__all__ = ["STORY", "LIMIT", "entry_text", "save"]


def entry_text() -> str:
    """Return the story after checking it fits the gate exactly."""
    text = STORY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    return text


def save(text: str) -> Path:
    """Write the entry where the grader looks for it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    save(entry_text())

# Design notes: the ring is the sacrifice, the bakery is the reversal,
# the ex washing dishes is the power shift, and the croissant note is
# the mercy that lands the ending. Every clause moves the story, so
# nothing can be cut without losing a beat the reader needs.
