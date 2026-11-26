#!/usr/bin/env python3
"""What the Elevator Would Say - make.fun entry (program/v1).

Writes the single elevator line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it).
Deterministic: the same bytes on every run.
"""
import os

ENTRY = "Press the red button and I'll scream louder than you. I've been practising since 1987."


def main():
    # Gate: the sealed scorer takes 1-120 characters; this line is 86.
    # Fail fast here rather than shipping an entry the gate refuses.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
