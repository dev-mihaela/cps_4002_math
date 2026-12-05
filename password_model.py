"""Mathematical model for an eight-character password system."""

import math


LOWERCASE_COUNT = 26
UPPERCASE_COUNT = 26
DIGIT_COUNT = 10
SYMBOL_COUNT = 10
TOTAL_CHARACTERS = 72
GUESSES_PER_SECOND = 1_000_000


def total_passwords(length):
    """Use multiplication counting: 72 choices for each position."""
    if length < 1:
        raise ValueError("Password length must be positive")
    return TOTAL_CHARACTERS ** length
