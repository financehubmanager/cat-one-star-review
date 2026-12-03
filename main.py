#!/usr/bin/env python3
"""One-Star Review, Written by the Cat - entry program (program/v1).

Writes one deterministic one-star review, in the voice of a house cat,
of its owner's work-from-home setup, to /output/entry.txt.

Standard library only. No network, no clock, no randomness, no
environment reads: two runs produce byte-identical output.
"""
import os

TEXT = (
    "One star. 3 video calls, zero laps. "
    "I crossed the screen at 2:14 and 38 colleagues saw my tail. "
    "He apologized to them, not me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
