"""One-line product review of being human.

Angle chosen after rejecting the stock complaints (no manual, dead
battery, broken sleep, aging-as-subscription): those fit any product.
Instead, a specific memory defect -- the brain deletes useful secrets
but archives one mortifying wave at a stranger in high definition,
which reads less like storage and more like blackmail. The one-star
rating is the customer's verdict on being held hostage by their own
archive, so the rating is part of the joke, not stapled on.
"""

import os

REVIEW = (
    "My brain deletes passwords but keeps my 2014 wave at a stranger "
    "in 4K, apparently for blackmail: 1/5 stars."
)


def check(review: str) -> None:
    """Guard the brief: one sentence, <=25 words, closes with rating."""
    words = review.split()
    assert len(words) <= 25, f"too many words: {len(words)}"
    assert 1 <= len(review) <= 180, f"bad length: {len(review)}"
    # Exactly one sentence-ending period, at the very end.
    assert review.endswith(".") and review.count(".") == 1
    assert "!" not in review and "?" not in review
    # Star rating closes the sentence, inside the joke's verdict.
    assert words[-2] == "1/5" and words[-1] == "stars."


def main() -> None:
    check(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
