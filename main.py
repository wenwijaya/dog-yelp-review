"""Write this dog's one-line Yelp review of its landlord to /output/entry.txt."""

import os

REVIEW = (
    "★★★★☆ The landlord snores, rations cheese like wartime, and lets the "
    "vacuum roam unleashed—but she warms my couch dent, apologizes to my "
    "left ear, and I'd renew the lease nightly."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
