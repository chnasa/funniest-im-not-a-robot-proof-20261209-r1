"""Funniest "I'm Not a Robot" Proof Wins — entry v04.

One sentence, 24 words, 128 characters: a human proof built on a
concrete, long-lived, embarrassing habit no AI agent can claim as its own —
singing the wrong lyrics, confidently, loudly, in front of the band itself.
"""

from pathlib import Path

ENTRY = (
    "I have sung the wrong lyrics to my favorite song for eleven years, "
    "confidently, loudly, and in front of the band who wrote them."
)

OUTPUT_PATH = Path("/output/entry.txt")

MAX_CHARS = 250
MAX_WORDS = 25


def validate(text: str) -> None:
    """Fail loudly instead of writing an entry the sealed gate would refuse."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
