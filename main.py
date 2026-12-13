"""Write a one-line product review of being human."""

import os
from pathlib import Path

REVIEW = (
    "Would not recommend being human: rent is due, sleep needs charging "
    "nightly, knees crack like passwords, and tech support is crying "
    "— ★★☆☆☆"
)

MAX_CHARS = 180
MAX_WORDS = 25


def check_review(text: str) -> str:
    """Return the review only if it fits the one-line gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review must be 1-{MAX_CHARS} characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"review must be at most {MAX_WORDS} words")
    if "\n" in text or not text.endswith("☆"):
        raise ValueError("review must be one line ending in a star rating")
    return text


def main() -> None:
    review = check_review(REVIEW)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(review + "\n", encoding="utf-8")
    print(review)


if __name__ == "__main__":
    main()
