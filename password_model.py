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


def valid_passwords(length):
    """Count passwords by choosing positive amounts for all four categories."""
    if length < 4:
        return 0

    total = 0
    category_counts = (LOWERCASE_COUNT, UPPERCASE_COUNT,
                       DIGIT_COUNT, SYMBOL_COUNT)

    # Each count tuple gives one way to split the positions between categories.
    for lower in range(1, length - 2):
        for upper in range(1, length - lower - 1):
            for digit in range(1, length - lower - upper):
                symbol = length - lower - upper - digit
                if symbol < 1:
                    continue

                # Pick positions for the first category, then remaining positions.
                ways = math.comb(length, lower)
                remaining = length - lower
                ways *= math.comb(remaining, upper)
                remaining -= upper
                ways *= math.comb(remaining, digit)
                # The symbol positions are the final positions left.

                character_choices = (
                    LOWERCASE_COUNT ** lower
                    * UPPERCASE_COUNT ** upper
                    * DIGIT_COUNT ** digit
                    * SYMBOL_COUNT ** symbol
                )
                total += ways * character_choices
    return total
