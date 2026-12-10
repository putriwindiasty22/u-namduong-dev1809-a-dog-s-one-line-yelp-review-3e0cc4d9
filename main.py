#!/usr/bin/env python3
"""A dog's one-line Yelp review of the vacuum cleaner.

Writes the review to /output/entry.txt.
"""

import os

REVIEW = (
    "The vacuum ate my tennis ball, screamed at me for an hour, "
    "then went back to living in MY closet rent-free. "
    "One star. Would bark again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
