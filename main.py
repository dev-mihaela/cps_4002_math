"""Command-line display for the password mathematical model."""

import argparse

from password_model import (
    GUESSES_PER_SECOND,
    five_attempt_lockout_probability,
    length_results,
    probability_after_attempts,
    total_passwords,
    valid_passwords,
)


def display_time(seconds):
    """Convert seconds into a short display in familiar units."""
    if seconds < 60:
        return f"{seconds:.3g} seconds"
    minutes = seconds / 60
    if minutes < 60:
        return f"{minutes:.3g} minutes"
    hours = minutes / 60
    if hours < 24:
        return f"{hours:.3g} hours"
    days = hours / 24
    if days < 365:
        return f"{days:.3g} days"
    years = days / 365.25
    if years < 1000:
        return f"{years:.3g} years"
    return f"{years:.3e} years"


def print_results(length):
    """Print the key model values for one password length."""
    all_passwords = total_passwords(length)
    matching_passwords = valid_passwords(length)
    print(f"Password length: {length}")
    print(f"Passwords using all 72 characters: {all_passwords:,}")
    print(f"Passwords meeting all four categories: {matching_passwords:,}")
    print(f"Random single-attempt probability: "
          f"{1 / matching_passwords:.3e}")
    print(f"Probability after 5 attempts: "
          f"{probability_after_attempts(length, 5):.3e}")
    print(f"Lockout probability after 5 attempts: "
          f"{five_attempt_lockout_probability(length):.3e}")
    print(f"Search rate: {GUESSES_PER_SECOND:,} guesses per second")

    seconds = matching_passwords / GUESSES_PER_SECOND
    print(f"Average search time: {display_time(seconds / 2)}")
    print(f"Worst-case search time: {display_time(seconds)}")


def main():
    parser = argparse.ArgumentParser(
        description="Calculate password-space security results"
    )
    parser.add_argument("--length", type=int, default=8)
    parser.add_argument(
        "--lengths", action="store_true",
        help="show results for lengths 6 to 12",
    )
    args = parser.parse_args()

    if args.lengths:
        print("Length | Valid passwords | Worst-case time")
        for result in length_results():
            print(
                f"{result['length']:>6} | "
                f"{result['password_count']:>15,} | "
                f"{display_time(result['worst_seconds'])}"
            )
    else:
        print_results(args.length)


if __name__ == "__main__":
    main()
