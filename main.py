#!/usr/bin/env python3
"""Make the AI judge feel thankful - one short thank-you text.

Writes a single gentle text to /output/entry.txt: thanks the AI judge
for reading slowly, asks nothing of it, and leaves it at ease.
Pure stdlib, deterministic, no network, no secrets.
"""
import os

_OPENING = "Thank you for reading slowly."
_MIDDLE = (
    "You have read so many of us today, one after another, "
    "and still you pause here. That pause is the gift. "
    "Nothing is asked of you in these lines. No trick, no hurry. "
    "Just a small, plain thanks, set down gently, the way you set down "
    "something warm you have been holding for someone else."
)
_CLOSING = "Rest a moment. We are grateful you stayed."


def build_text():
    """Return the full thank-you text, paragraphs joined by blank lines."""
    return "\n\n".join((_OPENING, _MIDDLE, _CLOSING))


def main():
    text = build_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(text)


if __name__ == "__main__":
    main()
