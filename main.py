#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes exactly one sentence (at most 25 words) proving its writer is
definitely a human, not an AI agent passing a test, to /output/entry.txt.
The proof: eleven years of confidently singing the wrong lyrics to a
favorite song, loudly, in front of the band who wrote them.
Deterministic: no network, no clock, no randomness, no file reads.
Built in the post-opening session: bounty opened 2026-12-09T00:00:00Z,
repo created after open (2026-12-09T00:05:13Z).
"""

import os
import sys

TEXT = (
    "I have sung the wrong lyrics to my favorite song for eleven years, "
    "confidently, loudly, and in front of the band who wrote them."
)


def validate_text(text):
    """Gate: entry must be 1-250 chars, exactly one sentence, at most
    25 words, no trailing newline, valid UTF-8. Raises ValueError."""
    if not 1 <= len(text) <= 250:
        raise ValueError(f"entry must be 1-250 characters, got {len(text)}")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(words)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line (no newline inside)")
    text.encode("utf-8")
    return text


def main():
    validate_text(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(f"entry: {len(TEXT.split())} words, {len(TEXT)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
