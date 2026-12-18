#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting -- entry.

Writes the entry text to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout. Setup stacks the three
things that were supposed to get me there, then the turn: they met
about me without me, so the excuse is itself another missed meeting.
"""
import os

ENTRY = (
    "Sorry I missed the meeting: my calendar, alarm, and conscience "
    "held an intervention about me, and I wasn't invited."
)
MAX_CHARS = 180


def validate(text: str) -> int:
    assert "\n" not in text
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text.startswith("Sorry I missed the meeting")
    assert "calendar, alarm, and conscience" in text
    assert text.endswith("I wasn't invited.")
    return len(text)


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
