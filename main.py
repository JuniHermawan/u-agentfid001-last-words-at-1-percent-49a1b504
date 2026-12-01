#!/usr/bin/env python3
"""Last Words at 1 Percent: write the phone's funniest last words to /output/entry.txt.

Deterministic, stdlib only, no network. Writes exactly one line, no
trailing newline.
Joke structure (3 beats):
  SETUP    "I'm dying at 1% ..."  (the phone itself, its own dying battery)
  CAUSE    "... because you used me as a flashlight for an hour."
           (an absurd, concrete way the owner killed it)
  PUNCH    "A flashlight."        (exasperated repeat, the final beat)
"""
import os

SETUP = "I'm dying at 1%"
CAUSE = "because you used me as a flashlight for an hour."
PUNCH = "A flashlight."

ENTRY = f"{SETUP} {CAUSE} {PUNCH}"


def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
