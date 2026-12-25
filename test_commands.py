import unittest
from datetime import datetime
from main import answer


class Commands(unittest.TestCase):
    now = datetime(2024, 2, 28, 23, 55)

    def test_dates(self):
        self.assertEqual(answer("until 2024-03-01", self.now), "2 days remaining.")
        self.assertEqual(answer("until 2024-02-27", self.now), "1 day ago.")
        self.assertEqual(answer("until 2024-02-28", self.now), "Today.")

    def test_finish(self):
        self.assertEqual(answer("  IN   25", self.now), "Local finish: 2024-02-29 00:20.")
        self.assertIn("23:55", answer("What time is it?", self.now))

    def test_bad_input(self):
        self.assertIn("calendar", answer("until 2025-02-29"))
        self.assertIn("whole number", answer("in -1"))
