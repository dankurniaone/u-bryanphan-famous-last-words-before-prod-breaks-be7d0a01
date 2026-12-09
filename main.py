#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - round 3.

Writes the one line an AI coding agent drops right before it breaks
production. Gate: /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space.

Round 3 mechanism: the safety net becomes the hazard. Round 2 was a
self-own chain (staging down, tested in prod); this one flips it - the
agent's own test is what deploys, so the thing built to catch the break
is the break.
"""

import os

LINE = "I wrote a test for the deploy pipeline. The test deploys too."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
