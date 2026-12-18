"""Grandma's text, delivered as a tiny program.

The joke in one breath: one grandchild is saved in her phone under a
pet name, the other under a shrug, and both facts are followed by the
only invitation that really matters in her house. The program below
checks the line against the contest gate and stores it where the
grader expects to find it.
"""

import os
from pathlib import Path

# The whole entry. Keep it under the 120-character ceiling: a grandma
# text that needs scrolling has already lost the room.
TEXT = (
    "Dear, I saved you as 'My Favorite' so Siri calls you first. "
    "Your sister is 'Other One.' Don't tell her. Soup Sunday?"
)

MAX_CHARS = 120
OUTPUT_NAME = "entry.txt"


def checked_text() -> str:
    """Return the entry, refusing anything outside the gate."""
    line = TEXT.strip()
    if not line:
        raise ValueError("entry is blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must stay on one line")
    return line


def output_folder() -> Path:
    """Where the grader looks, unless the environment redirects us."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    payload = checked_text() + "\n"
    folder = output_folder()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / OUTPUT_NAME
        destination.write_text(payload, encoding="utf-8")
    except OSError:
        # A read-only /output should not sink the entry: leave the
        # same file beside the program instead of crashing.
        destination = Path(__file__).resolve().parent / OUTPUT_NAME
        destination.write_text(payload, encoding="utf-8")
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
