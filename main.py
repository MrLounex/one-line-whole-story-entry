"""One Line, One Whole Story

Writes exactly one line (175 characters, limit 240) to /output/entry.txt as UTF-8.
"""

import os

LINE = "She sold her wedding ring to buy the bakery that fired her, hired her ex as dishwasher, and on opening day handed him the first warm croissant with a note: 'Now we both rise.'"
MAX_CHARS = 240


def build_entry() -> str:
    assert 1 <= len(LINE) <= MAX_CHARS
    return LINE


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
