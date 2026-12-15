#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The excuse escalates in threes. A neighbor's dog escapes, gets
returned twice like a good deed should end, and on the third trip
escorts the narrator to work like the narrator was the lost one.
The role reversal is the payoff, and it lands last.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: the neighbor's dog escaped, I returned him twice, "
    "and on the third trip he escorted me here like I was the lost one."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 140, "the gate allows 1 to 140 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The escalation carries the joke: escape, two returns, then the
    # third trip where the dog takes over and escorts the narrator.
    assert line.startswith("Sorry I'm late:"), "it must read as an excuse"
    assert "the neighbor's dog escaped" in line, "the believable setup"
    assert "I returned him twice" in line, "the good deed, repeated"
    assert "on the third trip he escorted me here" in line, "the turn"
    assert line.endswith("like I was the lost one."), "the reversal last"
    assert len(line) == 132, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
