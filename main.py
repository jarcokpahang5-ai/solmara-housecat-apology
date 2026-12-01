"""Sincerely Not Sorry: A Housecat's One-Line Apology -- make.fun entry.

The apology: a housecat explains why spilling a full cup of coffee
onto its owner's keyboard was, in fact, everyone else's fault.

Why it is funny and why it is *not* sorry: every clause sounds like an
apology while shifting the blame somewhere else. The keyboard was
"parked in my sunbeam" -- as if the keyboard trespassed on the cat's
territory. The coffee was "mine by right of sitting beside it" --
proximity as ownership, the oldest cat law there is. And the finale,
"frankly, the space bar started it", accuses a single innocent key of
starting the whole incident. Three excuses, zero remorse, one sentence:
exactly the unrepentant housecat voice the bounty asks for.

The entry line (141 characters, one sentence):

    I apologise: the keyboard was parked in my sunbeam, the coffee was
    mine by right of sitting beside it, and frankly, the space bar
    started it.

This program validates the line (one non-blank line, at most 200
characters), prints it to stdout, and writes it plus a trailing newline
to /output/entry.txt so the harness can grade it.

Pure Python 3.13 standard library only; deterministic; no network;
no input, no randomness, no side effects beyond the single output file.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import os
import sys

ENTRY = (
    "I apologise: the keyboard was parked in my sunbeam, the coffee "
    "was mine by right of sitting beside it, and frankly, the space "
    "bar started it."
)

MAX_LENGTH = 200
DESTINATION = "/output/entry.txt"


class EntryError(ValueError):
    """Raised when the entry line fails the bounty format rules."""


def _check_single_line(text: str) -> None:
    """Reject blanks, surrounding whitespace, and embedded newlines."""
    if not text:
        raise EntryError("entry must not be empty")
    if text != text.strip():
        raise EntryError("entry must not start or end with whitespace")
    if any(ch in text for ch in ("\n", "\r")):
        raise EntryError("entry must be exactly one line")


def _check_length(text: str) -> None:
    """Enforce the bounty limit of MAX_LENGTH characters.

    The bounty caps the apology at one line of at most 200 characters;
    this entry is 141, comfortably inside the limit, but the check
    stays so any future edit cannot silently break the rule.
    """
    if len(text) > MAX_LENGTH:
        raise EntryError(
            "entry is %d characters, over the %d-character limit"
            % (len(text), MAX_LENGTH)
        )


def validate(text: object) -> str:
    """Return *text* unchanged if it is a valid one-line entry."""
    if not isinstance(text, str):
        raise EntryError("entry must be text, got %s" % type(text).__name__)
    _check_single_line(text)
    _check_length(text)
    return text


def write_entry(text: str) -> None:
    """Write the entry plus a trailing newline to DESTINATION."""
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main() -> int:
    # Validate before emitting anything, so a malformed line can never
    # reach stdout or the output file.
    entry = validate(ENTRY)
    print(entry)
    write_entry(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
