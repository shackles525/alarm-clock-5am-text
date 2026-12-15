#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off -- a make.fun entry.

Writes one line (1-140 characters, ending with a period): the text
an alarm clock sends its owner at 5 a.m., to /output/entry.txt,
then prints exactly what it wrote.
"""

import os
import pathlib

# The clock kept the receipts from the 2 a.m. scrolling session.
TEXT = (
    "5:00 a.m. — I've seen your 2 a.m. browser history, "
    "so let's both pretend this wake-up was the plan."
)

assert 1 <= len(TEXT) <= 140, "the gate allows 1 to 140 characters"
assert TEXT.endswith("."), "the text must end with a period"
assert "\n" not in TEXT, "the text must stay on one line"

OUTPUT_DIR = pathlib.Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    """Write the text to /output/entry.txt and print it back."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(TEXT, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    printed = OUTPUT_FILE.read_text(encoding="utf-8").strip()
    assert printed == TEXT, "entry file must hold exactly the text"
    print(printed)


if __name__ == "__main__":
    main()
