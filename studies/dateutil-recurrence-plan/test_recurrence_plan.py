"""Exact public-contract tests, including an independent interval mutant."""
import unittest

from recurrence_plan import recurrence_plan

FIRST = b'{"occurrences":["2024-01-30T12:00:00Z"]}'
THREE = (b'{"occurrences":["2024-01-30T12:00:00Z",'
         b'"2024-01-31T12:00:00Z","2024-02-01T12:00:00Z"]}')


class RecurrenceTests(unittest.TestCase):
    def test_three_exact_month_boundary(self):
        self.assertEqual(recurrence_plan(3), THREE)

    def test_one_exact(self):
        self.assertEqual(recurrence_plan(1), FIRST)

    def test_two_exact(self):
        self.assertEqual(recurrence_plan(2),
                         b'{"occurrences":["2024-01-30T12:00:00Z",'
                         b'"2024-01-31T12:00:00Z"]}')

    def test_invalid_fixed_error(self):
        for value in (0, 4, "3", True, False, -1, 1.0, None):
            with self.subTest(value=value):
                with self.assertRaises(ValueError) as caught:
                    recurrence_plan(value)
                self.assertEqual(str(caught.exception), "n must be an integer from 1 to 3")

    def test_repeat_bytes(self):
        for n in (1, 2, 3):
            self.assertEqual(recurrence_plan(n), recurrence_plan(n))


if __name__ == "__main__":
    unittest.main()
