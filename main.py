#!/usr/bin/env python3
"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes one funny single-line excuse (at most 200 characters) for skipping
a pointless work meeting or Zoom call to /output/entry.txt, where the
competition's gate scorer reads it.

Deterministic by design: the same bytes on every run. No network, no clock,
no randomness, no input files. The excuse is a constant baked into this file.
"""

import os

EXCUSE = "The invite said 'optional but mandatory', so I took the third option and stayed home."


def main() -> None:
    # Gate self-check: the scorer accepts UTF-8 text of 1 to 200 characters,
    # not only white space. Fail loudly here rather than shipping an entry
    # the gate would refuse.
    text = EXCUSE
    assert isinstance(text, str) and text == text.strip(), "excuse must be one tight line"
    assert "\n" not in text and "\r" not in text, "excuse must be a single line"
    assert 1 <= len(text) <= 200, "excuse must be 1 to 200 characters"
    assert text.strip(), "excuse must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
