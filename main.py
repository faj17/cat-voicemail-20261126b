#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting recorded by a cat to /output/entry.txt.
The line is assembled from a setup (the cat confesses the crime that
caused the voicemail) and a punch (the threat extends to the message
itself), then validated against the 120-character gate before writing.
"""
import os

MAX_CHARS = 120

SETUP = "Hey, it's the cat. I knocked your phone off the table, so leave a message"
PUNCH = "I'll knock that off too."


def assemble():
    return SETUP + " \u2014 " + PUNCH


def validate(line):
    if not isinstance(line, str):
        raise TypeError("entry must be str")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    line.encode("utf-8")
    return line


def main():
    line = validate(assemble())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
