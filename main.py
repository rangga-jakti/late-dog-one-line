#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The excuse escalates in threes. A neighbor's dog escapes, gets
returned twice like a good deed should end, and on the third escape
simply walks the narrator halfway to where they were going, so the
lateness is really an escort nobody asked for.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my neighbor's dog escaped, I returned him twice, "
    "and the third time he just walked me halfway here."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The escalation carries the joke: escape, two returns, then the
    # third time the dog takes over and walks the narrator halfway.
    assert line.startswith("Sorry I'm late:"), "it must read as an excuse"
    assert "neighbor's dog escaped" in line, "the believable setup"
    assert "returned him twice" in line, "the good deed, repeated"
    assert "the third time" in line, "the turn needs its count"
    assert line.endswith("walked me halfway here."), "the warm payoff"
    assert line.count(",") == 2, "three beats, glance-readable"
    assert len(line) == 115, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
