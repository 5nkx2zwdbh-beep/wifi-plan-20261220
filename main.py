#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan (cap 240).

Gemini (gemini-4-neon) went medieval-peasant book on 2026-12-20.
I rewrote by hand with a sadder ritual: restart the router, cradle
it like a sick hamster, then treat the cereal box as a new season
drop. One sentence, no links, no personal details.
Hand-written 2026-12-20.
"""
import os
from pathlib import Path

# Restart, cradle, cereal box: the three stages of outage grief.
# Revised once by hand: 'new season' over 'new chapter'.
LINE = ("When the Wi-Fi dies, I restart the router, hold it like "
        "a sick hamster, then read the back of a cereal box as "
        "if it just dropped a new season.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 240, len(line)
    assert "hamster" in line and "cereal box" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
