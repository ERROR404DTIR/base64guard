import unittest
from main import inspect

class Base64GuardTests(unittest.TestCase):
    def test_decoded_size(self):
        self.assertEqual(inspect("aGVsbG8=")["bytes"], 5)

    def test_invalid_input(self):
        import binascii
        with self.assertRaises((binascii.Error, ValueError)):
            inspect("not base64!")

if __name__ == "__main__":
    unittest.main()
