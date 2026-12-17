#!/usr/bin/env python3
"""Write one funny line: the excuse an umbrella gave for vanishing in the rain.

Entry: a single line (<= 280 chars), in the umbrella's own voice, written to
/output/entry.txt. No network, no dependencies, stdlib only.
"""

import os

EXCUSE = (
    "I didn't vanish — I ran off with the wind. "
    "He holds me properly, never forgets me in a taxi, "
    "and unlike you, he never flips me inside out and blames me for the rain."
)


def main() -> None:
    line = EXCUSE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 280, f"entry too long: {len(line)} chars"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back and verify the file holds exactly the intended line.
    with open(out_path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == line, "round-trip mismatch"
    assert written.encode("utf-8"), "entry must be valid UTF-8"
    print(f"Wrote {len(line)} chars to {out_path}")
    print(line)


if __name__ == "__main__":
    main()
