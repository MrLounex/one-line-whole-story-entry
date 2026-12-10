"""One Line, One Whole Story entry program.

Saves a complete tiny story as a single line of text
in the output folder the grader provides.
"""

import os
from pathlib import Path

STORY = (
    "She sold her wedding ring to buy the bakery that fired her, hired "
    "her ex as dishwasher, and on opening day handed him the first warm "
    "croissant with a note: 'Now we both rise.'"
)
LIMIT = 240  # gate: at most 240 characters


def entry_text() -> str:
    """Validate the story, then hand it back unchanged."""
    text = STORY.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    return text


def save(text: str) -> None:
    """Write the entry where the harness looks for it."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    save(entry_text())
