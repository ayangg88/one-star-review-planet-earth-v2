#!/usr/bin/env python3
"""Planet Earth, reviewed like a hotel guest would review it.

The brief for this bounty was a one-star review of Earth, no longer
than 159 characters. The line below is the entry: a complaint about
the slowest room service in the known universe.
"""

from __future__ import annotations

import os
import sys

# The entry itself. 139 characters, one star, zero patience.
REVIEW_LINE = (
    "One star. The planet's great, but room service is a vending "
    "machine called evolution, and it took four billion years to "
    "deliver a sandwich."
)

LOWER_BOUND = 1
UPPER_BOUND = 159
DEFAULT_DESTINATION = "/output/entry.txt"


def measure(text: str) -> int:
    """Return how many characters a review line carries."""
    return len(text)


def within_limits(text: str) -> bool:
    """True when the line fits the bounty's 1-159 character window."""
    size = measure(text)
    return LOWER_BOUND <= size <= UPPER_BOUND


def pick_destination() -> str:
    """Work out where the entry file should land.

    An ENTRY_PATH environment variable wins when set; otherwise the
    entry goes to the standard /output/entry.txt location.
    """
    override = os.environ.get("ENTRY_PATH", "").strip()
    if override:
        return override
    return DEFAULT_DESTINATION


def store(text: str, destination: str) -> None:
    """Write the review to disk, creating the folder if needed."""
    if not text:
        raise ValueError("refusing to write an empty review")
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(text)
        handle.write("\n")


def main(argv: list[str] | None = None) -> int:
    """Validate the review, save it, and echo it back."""
    _ = argv  # no command-line options; the review is fixed
    if not within_limits(REVIEW_LINE):
        print(
            f"review is {measure(REVIEW_LINE)} chars, "
            f"must be {LOWER_BOUND}-{UPPER_BOUND}",
            file=sys.stderr,
        )
        return 1
    destination = pick_destination()
    store(REVIEW_LINE, destination)
    print(REVIEW_LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
