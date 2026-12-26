from datetime import datetime
import unittest
from main import answer


class Dates(unittest.TestCase):
    def test_offsets(self):
        now = datetime(2024, 3, 1)
        self.assertEqual(answer('days -1', now), '2024-02-29 (Thursday).')
        self.assertEqual(answer('days 1', now), '2024-03-02 (Saturday).')

    def test_range(self):
        for value in ['1.5', '999999999999']:
            self.assertIn('whole number', answer('days ' + value))
