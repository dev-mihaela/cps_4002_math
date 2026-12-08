"""Small verification tests for the password model."""

import unittest

from password_model import (
    GUESSES_PER_SECOND,
    five_attempt_lockout_probability,
    probability_after_attempts,
    seconds_to_search,
    single_attempt_probability,
    total_passwords,
    valid_passwords,
)


class PasswordModelTests(unittest.TestCase):
    def test_eight_positions_have_72_choices(self):
        self.assertEqual(total_passwords(8), 72 ** 8)

    def test_four_character_categories_require_four_positions(self):
        self.assertEqual(valid_passwords(3), 0)

    def test_exactly_four_positions_has_known_count(self):
        # 26*26*10*10 choices and 4! arrangements.
        independent_answer = 26 * 26 * 10 * 10 * 24
        self.assertEqual(valid_passwords(4), independent_answer)

    def test_eight_character_valid_password_count(self):
        self.assertEqual(valid_passwords(8), 309_780_614_707_200)

    def test_single_attempt_probability_is_reciprocal(self):
        probability = single_attempt_probability(8)
        self.assertAlmostEqual(probability, 1 / 309_780_614_707_200)

    def test_five_attempt_probability_is_complement_of_failure(self):
        probability = probability_after_attempts(8, 5)
        n = 309_780_614_707_200
        expected = 1 - (1 - 1 / n) ** 5
        self.assertAlmostEqual(probability, expected)

    def test_search_time_uses_one_million_guesses_per_second(self):
        expected = 309_780_614_707_200 / GUESSES_PER_SECOND
        self.assertEqual(seconds_to_search(8), expected)

    def test_five_attempt_lockout_function_is_consistent(self):
        self.assertAlmostEqual(
            five_attempt_lockout_probability(8),
            probability_after_attempts(8, 5),
        )


if __name__ == "__main__":
    unittest.main()
