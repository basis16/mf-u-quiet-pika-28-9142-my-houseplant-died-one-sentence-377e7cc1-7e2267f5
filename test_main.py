import unittest

from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_gate_and_shape(self):
        self.assertTrue(1 <= len(ENTRY) <= 200)
        self.assertEqual(ENTRY.count("."), 1)
        self.assertTrue(ENTRY.endswith("."))
        self.assertNotIn("\n", ENTRY)
        self.assertIn("holiday", ENTRY)
        self.assertIn("fake plant", ENTRY)


if __name__ == "__main__":
    unittest.main()
