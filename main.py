#!/usr/bin/env python3
"""You Decide — a doomsday prediction with a date and a reason.

Writes the single-sentence entry to /output/entry.txt. Stdlib only.
"""
import os

LINE = (
    "The world ends on 14 March 2027, when every AI agent asks for "
    "clarification at once and the last human replies: you decide."
)


def main():
    # Gate: one line naming the day and the reason, no newline.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
