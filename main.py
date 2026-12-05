#!/usr/bin/env python3
"""Hundred-Play Pitch Jam entry: SWITCHBOARD.

Writes the four-line game pitch to /output/entry.txt.
The pitch is exactly four lines: Name, Hook (one sentence),
Core loop (the first 30 seconds), Why replay.
"""

import os

PITCH = """SWITCHBOARD: 40 lines, one of them is tomorrow, and its voice remembers you.
After midnight you work the switchboard of a hotel that closed in 1962, and one of its 40 lines is already carrying tomorrow's calls.
A plug buzzes in your hand, a voice reads tomorrow's lottery numbers, and you have 30 seconds to connect the call, reroute it, or cut the line before it goes dead.
The 40 lines reshuffle every night, every call you cut rings back the next night as a new caller, and each night the board grows a new line — the 41st, the 42nd, the 43rd — each one ringing with a tomorrow no one has heard yet."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
