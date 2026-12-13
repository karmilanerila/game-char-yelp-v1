#!/usr/bin/env python3
"""Write one Yelp-style review line by a game character rating its player.

The sealed gate wants UTF-8 text of 1 to 199 characters, a single line,
not only white space, at entry.txt inside MAKEFUN_OUTPUT_DIR (falling
back to /output). This program validates its own line before writing
and refuses to emit anything that would fail that gate.
"""

import os
import sys

# The review itself: star verdict first, one concrete player habit
# (hoarding healing potions past the point of death), then the
# character's petty closing sting.
REVIEW_LINE = (
    "Two stars. Died holding 214 health potions because he was saving "
    "them for a harder fight. The dragon is still waiting for him to "
    "define harder."
)

MAX_CHARS = 199
OUTPUT_NAME = "entry.txt"


def validate(line):
    """Return a list of gate problems with the line; empty means valid."""
    problems = []
    if not isinstance(line, str):
        return ["line is not text"]
    if len(line) < 1:
        problems.append("line is empty")
    if len(line) > MAX_CHARS:
        problems.append("line is %d chars, limit is %d" % (len(line), MAX_CHARS))
    if not line.strip():
        problems.append("line is only white space")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if line != line.strip():
        problems.append("line has leading or trailing white space")
    for char in line:
        if ord(char) < 32 or ord(char) == 127:
            problems.append("line contains a control character")
            break
    lowered = line.lower()
    if "star" not in lowered:
        problems.append("line carries no star-rating verdict")
    if "  " in line:
        problems.append("line contains a double space")
    return problems


def output_dir():
    """Directory the grader expects entry.txt in."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen if chosen else "/output"


def write_entry(line, directory):
    """Write the line as UTF-8 bytes with mode 0644; return the path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    payload = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


def main():
    problems = validate(REVIEW_LINE)
    if problems:
        for problem in problems:
            print("invalid entry: " + problem, file=sys.stderr)
        return 1
    path = write_entry(REVIEW_LINE, output_dir())
    with open(path, "rb") as handle:
        written = handle.read()
    if written != REVIEW_LINE.encode("utf-8"):
        print("read-back mismatch at " + path, file=sys.stderr)
        return 1
    if validate(written.decode("utf-8")):
        print("written entry fails validation", file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(REVIEW_LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
