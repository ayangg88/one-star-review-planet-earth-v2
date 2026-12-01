#!/usr/bin/env python3
"""A one-star review of Planet Earth, written as if the planet ran room service.

Writes the single review line to /output/entry.txt and prints it.
Standard library only; no input, no network, no arguments.
The line is 142 characters: praise for the planet, then a complaint that
its room service — a vending machine called evolution — took four billion
years to deliver one sandwich.
"""

import os

ENTRY = (
    # One star, one line: the guest praises the planet, then bills
    # evolution for a four-billion-year sandwich delivery.
    "One star. The planet's great, but room service is a vending machine "
    "called evolution, and it took four billion years to deliver a sandwich."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the review line to path and return it unchanged."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return ENTRY


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
