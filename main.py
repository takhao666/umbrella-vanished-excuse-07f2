#!/usr/bin/env python3
"""Umbrella excuse: one funny line (<= 280 characters).

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (else /output)
and prints it. The umbrella speaks for itself: flipped inside out by
the wind, then borrowed "for five minutes" three rainy seasons ago.
"""
import os

TEXT = "I didn't vanish: the wind flipped me inside out and broke two ribs, then a stranger borrowed me 'for five minutes' — three rainy seasons ago, and I'm still waiting by his door like a wet apology."
LIMIT = 280


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = TEXT + "\n"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    assert len(TEXT) <= LIMIT, len(TEXT)
    assert "\n" not in TEXT  # exactly one line, as the bout requires
    print(TEXT)


if __name__ == "__main__":
    main()
