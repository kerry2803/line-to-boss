#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line to Your Boss You'd Never Send.

Writes the unsent line to the boss to /output/entry.txt.
"""
import os

ENTRY = (
    "You CC'd your own boss on my 11:47 p.m. Sunday reply to your "
    "'quick one' — congratulations, now two people know you can't "
    "plan a Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read the entry back and refuse anything outside the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert "\n" not in written.strip(), "entry must stay on one line"
    # Strengthened read-back guard: reject whitespace-only, padded, or
    # control-character output that could silently fail the gate.
    assert written.strip(), "entry must not be whitespace-only"
    assert written == written.strip(), "entry must have no edge whitespace"
    assert all(ch.isprintable() for ch in written), "entry must be printable"


if __name__ == "__main__":
    main()
