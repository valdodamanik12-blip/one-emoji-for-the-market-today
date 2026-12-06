#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji -- and nothing else -- to /output/entry.txt,
per the make.fun program/v1 harness.

The pick: a single drop of blood.

    🩸

Why this glyph, for this market, on this day (Sunday 6 December 2026):
Bitcoin has bled out all week -- down about 27% in seven days to roughly
$43,000, after a record $4 billion capitulation day on 3 December and
$3.7 billion of liquidations in 24 hours, almost all of them longs. The
Fear & Greed Index reads 8: extreme fear. The market did not dip today;
it bled. One drop of blood is the whole story, legible at a glance, and
it could only be the pick for a capitulation day like this one.
"""

import os
import unicodedata

# U+1FA78 BLOOD -- a single emoji code point, emoji presentation by
# default, so it renders as an emoji with no variation selector needed.
ENTRY = "\U0001fa78"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) == 1, "entry must be exactly one character"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    # The one character must be a symbol, not a letter, digit or
    # punctuation mark: a glyph, not a word in disguise.
    assert unicodedata.category(text) == "So", (
        f"entry {text!r} is not a symbol (category "
        f"{unicodedata.category(text)})"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify what actually landed on disk matches the entry exactly:
    # one emoji, no trailing newline, no encoding surprise.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written file differs from the entry"
    assert len(written) == 1, "written file is not a single emoji"
    print(f"Wrote {len(written)} char ({len(written.encode('utf-8'))} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
