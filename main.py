#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes one original excuse line to /output/entry.txt.
Python standard library only, no network, no randomness:
the output is a fixed constant, so every run is byte-identical.

The joke: a parking-lot goose running a toll booth is specific and
absurd, and negotiating it down to half a sandwich implies the goose
opened much higher -- delivered deadpan, as if this were routine.
"""

import os

LINE = (
    "Sorry I'm late; a goose in the parking lot demanded a toll, "
    "and I negotiated it down to half my sandwich."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
