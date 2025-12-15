import unittest

from app import add


class TestAdd(unittest.TestCase):

    def test_add_positive(self):
        result = add(2, 3)
        self.assertEqual(result, 5)

    def test_add_invalid_type(self):
        with self.assertRaises(ValueError):
            add("2", 3)
