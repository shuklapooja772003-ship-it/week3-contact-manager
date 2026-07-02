import unittest
from contacts_manager import valid_name, valid_phone, valid_email


class TestContactManager(unittest.TestCase):

    def test_valid_name(self):
        self.assertTrue(valid_name("Pooja Shukla"))
        self.assertFalse(valid_name("12345"))

    def test_valid_phone(self):
        self.assertTrue(valid_phone("9876543210"))
        self.assertFalse(valid_phone("123"))

    def test_valid_email(self):
        self.assertTrue(valid_email("abc@gmail.com"))
        self.assertFalse(valid_email("abcgmail.com"))


if __name__ == "__main__":
    unittest.main()