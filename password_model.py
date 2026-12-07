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


def single_attempt_probability(length, valid_only=True):
    """A particular password has one chance among all matching passwords."""
    password_count = valid_passwords(length) if valid_only else total_passwords(length)
    return 1 / password_count


def probability_after_attempts(length, attempts, valid_only=True):
    """Estimate success after attempts with replacement or independent guesses."""
    if attempts < 0:
        raise ValueError("Attempts cannot be negative")
    password_count = valid_passwords(length) if valid_only else total_passwords(length)
    # 1 - (1 - 1/N)^attempts is the complement of failing every attempt.
    return 1 - (1 - 1 / password_count) ** attempts


def seconds_to_search(length, valid_only=True):
    """Divide the number of passwords by the guesses made per second."""
    password_count = valid_passwords(length) if valid_only else total_passwords(length)
    return password_count / GUESSES_PER_SECOND


def average_and_worst_seconds(length, valid_only=True):
    """Average testing time is half the space; worst-case is the full space."""
    worst = seconds_to_search(length, valid_only)
    return worst / 2, worst


def length_results(lengths=(6, 7, 8, 9, 10, 11, 12),
                   valid_only=True):
    """Collect the main results for a range of password lengths."""
    results = []
    for length in lengths:
        password_count = (valid_passwords(length) if valid_only
                          else total_passwords(length))
        average, worst = average_and_worst_seconds(length, valid_only)
        results.append({
            "length": length,
            "password_count": password_count,
            "single_probability": 1 / password_count,
            "seconds_after_search": worst,
            "average_seconds": average,
            "worst_seconds": worst,
        })
    return results


def five_attempt_lockout_probability(length, valid_only=True):
    """Calculate success before a five-attempt lockout activates."""
    return probability_after_attempts(length, 5, valid_only)
