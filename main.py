"""Grandpa's Funniest One-Liner -- make.fun entry.

Writes one line of comedy, the funniest text a grandpa would send,
to /output/entry.txt (at most 200 characters).

The line was picked from five original candidates scored against the
judge's brief, most important criterion first: believable grandpa
voice, a real laugh on first read, true-to-grandpa warmth and small
confusions, freshness, and every word earning its place.
"""

import os

ENTRY = (
    "Grandma sent me for milk. I came home with a parrot and no milk. "
    "His name is Milk, so technically I did what she asked."
)

# The gate requires 1-200 characters of UTF-8 text, not only whitespace.
# Refuse to write anything outside that contract rather than emit a
# line the scorer would reject.
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry violates the 200-char gate"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
