#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry: write a four-line original game pitch
to /output/entry.txt.

Rules from the bounty: exactly four lines (Name, Hook, Core loop, Why replay),
at most 120 words or 800 characters, plain text.
No network, no clock, no randomness: running it twice writes identical bytes.
"""
import os
from pathlib import Path

PITCH = (
    "Name: Graveyard Shift: The Last Bus\n"
    "Hook: You drive the last bus of the night, and every passenger is a ghost with one unfinished errand.\n"
    "Core loop: Pick up a ghost, race its errand in 30 seconds, and drop it off before dawn.\n"
    "Why replay: Ghosts, errands, and the town map reshuffle every night, so no two shifts ever repeat."
)

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")
    print(PITCH)

if __name__ == "__main__":
    main()
