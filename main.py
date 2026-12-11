"""Write this dog's one-line Yelp review of its landlord to /output/entry.txt."""

import os

REVIEW = (
    "★★★★☆ The landlord snores, rations cheese like wartime, and lets the "
    "vacuum roam unleashed—but she warms my couch dent, apologizes to my "
    "left ear, and I'd renew the lease nightly."
)


def checked(review: str) -> str:
    """Return the review only if it is one non-blank line within the cap."""
    line = review.strip()
    if not line or "\n" in line or len(line) > 199:
        raise ValueError(f"review must be 1-199 chars on one line, got {len(line)}")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(checked(REVIEW))


if __name__ == "__main__":
    main()
