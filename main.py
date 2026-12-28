#!/usr/bin/env python3
"""Write the make.fun entry for "The Song on Repeat in Your Headphones the Longest".

The song: Roxanne by The Police. The replay detail: the first two seconds,
where Sting sat on the studio piano and laughed, and the take was kept.
"""
import os

RIDES = 311                # night-bus rides home with the song on loop
REPLAY_SPAN = "first two seconds"
BROKEN_SIDE = "left"       # earcup whose foam split
HEARD_SIDE = "right"       # so the laugh only reaches this ear

LINE = (
    "Roxanne (The Police): 311 night-bus rides home, replaying the first two "
    "seconds for Sting's laugh after he sat on the piano; my left earcup foam "
    "split, so he laughs in my right ear only."
)
OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def audit(line):
    """Check the judge's gates. Raises ValueError, so it still runs under -O.

    Criterion 1-2: the replay detail must survive -- 311 rides, the first two
    seconds (piano clunk + Sting's laugh before the guitar), and the split
    left earcup that leaves the laugh in the right ear only.
    Criterion 5: one line, 1-200 chars, plain ASCII apostrophe.
    """
    checks = {
        "length 1-200": 1 <= len(line) <= 200,
        "one line, not blank": "\n" not in line and bool(line.strip()),
        "plain ASCII": line.isascii(),
        "ride count": f"{RIDES} night-bus rides home" in line,
        "two-second replay": f"{REPLAY_SPAN} for Sting's laugh" in line,
        "split earcup": f"my {BROKEN_SIDE} earcup foam split" in line,
        "one-ear laugh": line.endswith(f"in my {HEARD_SIDE} ear only."),
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ValueError(f"entry audit failed: {failed}")


def main():
    audit(LINE)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
