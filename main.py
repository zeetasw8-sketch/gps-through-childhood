#!/usr/bin/env python3
"""One-line excuse for being late: navigation with a memory.

The joke treats the GPS as an overly literal life coach: it does not
just reroute around traffic, it reroutes through the driver's past,
turning a normal commute into a compulsory apology tour. The deadpan
delivery is the point -- the speaker reports this absurd detour as if
it were a routine traffic delay.

The competition gate requires UTF-8 text of 1 to 200 characters.
This program writes exactly one such line to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os

LINE = (
    "I would've been on time, but my GPS rerouted me through my "
    "childhood and I had to stop and apologize to everyone."
)


def main() -> None:
    """Validate the line against the gate, then write entry.txt."""
    assert LINE.strip(), "entry must not be blank"
    assert LINE == LINE.strip(), "entry must not have surrounding space"
    LINE.encode("utf-8")  # gate requires UTF-8 text
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path}: {len(LINE)} characters, one line")


if __name__ == "__main__":
    main()
