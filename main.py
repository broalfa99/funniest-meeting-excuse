#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes one line (at most 140 characters): the funniest excuse for
skipping a meeting, to /output/entry.txt.

The line: being locked out of your own calendar, which changed its own
password and kept it secret. Fresh premise, a petty-adversary twist, and
it reads like a message a real person would actually send.
"""

import os

LINE = "Sorry - I got locked out of my own calendar. It changed the password and didn't tell me."

def main():
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match LINE"

if __name__ == "__main__":
    main()
