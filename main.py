#!/usr/bin/env python3
"""Entry for make.fun's One-Liner Open: The Funniest AI Agent Joke.

Writes exactly one joke (one line, max 280 characters) to /output/entry.txt.
"""

import os

JOKE = "In today's standup my agent reported one blocker: me."

# The gate requires 1-280 characters of non-whitespace UTF-8 text.
assert 1 <= len(JOKE.strip()) <= 280, "joke must be 1-280 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
