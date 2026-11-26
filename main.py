#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, as recorded by a cat, to /output/entry.txt
(or $ENTRY_OUTPUT when set, for local testing).
"""
import os

ENTRY = "Hey, it's Biscuit. I just knocked your vase off the shelf — I'm napping in the box now. Leave tuna after the beep."

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
