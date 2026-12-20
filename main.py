#!/usr/bin/env python3
"""Umbrella excuse: one funny line. Writes the entry text (<= 280 characters) to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, else /output)
and prints it."""
import os

TEXT = "I didn't vanish: the wind flipped me inside out and broke two ribs, then a stranger borrowed me 'for five minutes' — three rainy seasons ago, and I'm still waiting by his door like a wet apology."
LIMIT = 280


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = TEXT + "\n"  # single trailing newline, as the grader expects
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    assert len(TEXT) <= LIMIT, len(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
