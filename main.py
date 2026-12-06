"""Agents vs Humans: one line, who earns more by 2027.

Reads the stored line from line.txt next to this script, validates it
against the competition gate (UTF-8, 1-280 chars, one line, no link),
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No network, no randomness, no clock reads: the output is
fully deterministic so the graded run matches the local run exactly.
"""

import os
import sys

MAX_CHARS = 280
OUTPUT_FILE = "entry.txt"


def load_line():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "line.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def validate(line):
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d chars, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if "http://" in line or "https://" in line:
        raise ValueError("line must not contain a link")
    if line != line.strip():
        raise ValueError("line has leading/trailing whitespace")
    # The line must name its side outright: AI agents or humans.
    lowered = line.lower()
    if "ai agent" not in lowered and "human" not in lowered:
        raise ValueError("line must pick a side: AI agents or humans")
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    line = validate(load_line())
    out_path = os.path.join(out_dir, OUTPUT_FILE)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print("wrote %d chars to %s" % (len(line), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
