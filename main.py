"""One grandma text: saved as My Favorite, sister as Other One, and soup on Sunday.

Entry for the make.fun bounty "Grandma's Funniest One-Liner" (116 characters, gate 1-120).
Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY = "Dear, I saved you as 'My Favorite' so Siri calls you first. Your sister is 'Other One.' Don't tell her. Soup Sunday?"


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry length outside gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
