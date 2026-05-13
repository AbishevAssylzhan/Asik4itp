import unittest

from parser import parse_line
from filters import ErrorIterator
from password_utils import validate_password


class TestLogAnalyzer(unittest.TestCase):

    def test_parse_valid_line(self):
        line = "2024-01-15 09:32:11 ERROR 192.168.1.1 - Disk quota exceeded"
        result = parse_line(line)

        self.assertEqual(result["level"], "ERROR")
        self.assertEqual(result["ip"], "192.168.1.1")

    def test_parse_invalid_line(self):
        result = parse_line("wrong line")
        self.assertEqual(result, None)

    def test_error_iterator(self):
        lines = [
            "INFO 10.0.0.1 - Login",
            "ERROR 10.0.0.2 - Problem",
            "ERROR 10.0.0.3 - Problem"
        ]

        errors = list(ErrorIterator(lines))
        self.assertEqual(len(errors), 2)

    def test_password_validator(self):
        self.assertTrue(validate_password("Hello123!"))
        self.assertFalse(validate_password("hello123"))


if __name__ == "__main__":
    unittest.main()