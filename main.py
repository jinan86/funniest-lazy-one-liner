#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - entry program.

Writes a single one-liner about being lazy to /output/entry.txt.
Deterministic, stdlib only, no network, no input files.
"""

import os

LINE = "My workout routine: I pay for a gym membership, never go, and call the guilt cardio."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
