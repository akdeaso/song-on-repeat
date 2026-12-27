#!/usr/bin/env python3
"""Write the one-line entry for the make.fun song-on-repeat bounty.

The bounty gate checks that /output/entry.txt is UTF-8 text of 1 to 200
characters, a single line, not only white space. This program validates
the line against that gate before writing it, so a bad edit fails loudly
here instead of silently at grading time.
"""

import os

ENTRY = (
    "Roxanne (The Police): 311 night-bus rides home, replaying the first "
    "two seconds for Sting's laugh after he sat on the piano; my left "
    "earcup foam split, so he laughs in my right ear only."
)


def validate(entry: str) -> None:
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, gate allows 200")
    # The same line is used as the submission title, capped at 198.
    if len(entry) > 198:
        raise ValueError(f"entry is {len(entry)} characters, title allows 198")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
