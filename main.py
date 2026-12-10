"""A Dog's One-Line Yelp Review (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
a one-line Yelp review written by a dog about the vacuum cleaner.

Deterministic: no network, no clock, no randomness. The review itself is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The review (edit this constant to change the entry) ---
# One scene, one twist, punch at the end: the vacuum swallowed the dog's
# tennis ball in 2019, and the dog has held the grudge every morning since.
# The one-star rating is part of the joke — a seven-year grudge, rated.
TEXT = (
    "One star for the vacuum: it swallowed my tennis ball in 2019, "
    "and I've barked at it every morning since."
)


# The bounty scores one short text: 1-200 characters, not only whitespace.
# Fail loudly instead of submitting an empty or over-long entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 200


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
