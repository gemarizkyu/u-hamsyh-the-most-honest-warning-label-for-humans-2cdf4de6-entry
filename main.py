"""The Most Honest Warning Label for Humans.

A deterministic program: it writes one carefully chosen warning label for
the box of a human being to /output/entry.txt.

No network, no randomness, no model calls, no environment secrets. The
label is a fixed string, validated against the competition gate before it
is written: UTF-8 text, 1 to 180 characters, a single line of plain text,
at most 25 words.
"""

import os

LABEL = (
    "WARNING: This human rehearses entire arguments in the shower, "
    "then says 'it's fine' in person."
)
# Why this line: it reads as a warning label, names a truth almost
# everyone recognises in themselves (rehearsing confrontations that
# never happen), and lands through understatement and contrast rather
# than shock — brave in the shower, "it's fine" in person.

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 180
MAX_WORDS = 25


def validate_label(label: str) -> None:
    """Enforce the competition gate on the label before writing it."""
    if not label or not label.strip():
        raise ValueError("label must not be empty or only whitespace")
    if "\n" in label or "\r" in label:
        raise ValueError("label must be a single line of plain text")
    if len(label) > MAX_CHARS:
        raise ValueError(f"label is {len(label)} chars, over the {MAX_CHARS} cap")
    words = label.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"label is {len(words)} words, over the {MAX_WORDS} cap")


def main() -> None:
    validate_label(LABEL)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LABEL)
    print(f"wrote {len(LABEL)} chars, {len(LABEL.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
