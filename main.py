#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note - one-liner for the make.fun bounty.

Polite sting: two drops confirm the coffee, not the colleagueship.
Final revision: polite opening, sharp close; verified twice.
"""
import os
from pathlib import Path

LINE = "Lovely of you to leave two drops: enough to confirm it was coffee, not enough to confirm we're colleagues."
LIMIT = 180


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
