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

# The excuse is built from its two beats so the timing stays obvious
# when editing: the absurd setup, then the deadpan punchline. The
# semicolon keeps it one breathless sentence -- an apology that
# immediately treats the goose's toll booth as an everyday obstacle.
SETUP = "Sorry I'm late; a goose in the parking lot demanded a toll, "
PUNCHLINE = "and I negotiated it down to half my sandwich."

LINE = SETUP + PUNCHLINE

OUTPUT_PATH = "/output/entry.txt"

# Gate from RULES.txt: UTF-8 text of 1 to 200 characters,
# not only white space, on a single line.
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(line: str) -> None:
    """Fail loudly rather than emit an entry the gate would refuse."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-200")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write `line` plus a trailing newline to `path`, creating dirs."""
    check_gate(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
