#!/usr/bin/env python3
"""
A worn-out wallet leaves its owner a one-star review.

Six years in a back pocket earns a wallet some opinions, and
this one has itemised receipts. The script does one job: put
that single line, exactly as written, where the judges read it.
"""

import os
import sys


# The review itself: one star, six years of service, and a
# Tuesday that explains the rating better than any essay could.
REVIEW = (
    "★☆☆☆☆ Six years in his back pocket, seams shot. Payday: stuffed. "
    "Tuesday: $14 gas-station sushi, $49 gym he ghosts, 2 a.m. "
    "'investment' sneakers. Now I hold lint, an expired coupon, "
    "and a grudge."
)

CHARACTER_LIMIT = 199


def check_the_review(text):
    """Enforce the brief: a single line, no longer than 199 chars."""
    assert text, "a review with nothing in it helps nobody"
    assert text == text.strip(), "no padding around the review"
    assert "\n" not in text, "one line means one line"
    assert "\r" not in text, "no carriage returns sneaking in"
    assert len(text) <= CHARACTER_LIMIT, (
        f"{len(text)} characters is over the {CHARACTER_LIMIT} limit"
    )
    return text


def pick_a_destination():
    """
    Prefer /output/entry.txt, where the grader looks first.

    If that folder is missing or refuses writes, fall back to a
    local ./output/entry.txt rather than losing the review.
    """
    preferred = "/output"
    try:
        os.makedirs(preferred, exist_ok=True)
        probe = os.path.join(preferred, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return os.path.join(preferred, "entry.txt")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def save_review(text, destination):
    """Write the review with exactly one trailing newline."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write((text + "\n").encode("utf-8"))
    return destination


def confirm_on_disk(text, destination):
    """
    Read the file back byte for byte.

    The stars are multi-byte characters, so comparing decoded
    text alone could hide an encoding slip; compare raw bytes
    against exactly what was meant to land on disk.
    """
    with open(destination, "rb") as handle:
        written = handle.read()
    expected = (text + "\n").encode("utf-8")
    assert written == expected, "what landed on disk is not the review"
    return len(written)


def main():
    review = check_the_review(REVIEW)
    where = save_review(review, pick_a_destination())
    confirm_on_disk(review, where)

    print(review)
    print(f"({len(review)} characters, written to {where})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
