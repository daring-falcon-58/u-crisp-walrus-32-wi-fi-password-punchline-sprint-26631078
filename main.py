#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — one line of comedy about Wi-Fi passwords.

Writes the entry to /output/entry.txt (or $ENTRY_OUTPUT).
Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
Deterministic, stdlib only, no network, no randomness.
"""

import os
import sys

ENTRY = "I wrote the Wi-Fi password on my hand. It rained. The router is now the only one who knows."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140) or not text.strip():
        print(f"entry fails gate: {len(text)} chars", file=sys.stderr)
        return 1
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
