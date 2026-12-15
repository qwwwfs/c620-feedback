import unittest
from decode import decode, delta


class Feedback(unittest.TestCase):
    def test_wrap(self):
        self.assertEqual(delta(2, 8190), 4)
        self.assertEqual(delta(8190, 2), -4)

    def test_fields(self):
        self.assertEqual(decode(bytes.fromhex("0001ffff80002000")), (1, -1, -32768, 32))
        for invalid in (b"", bytes.fromhex("2000000000000000")):
            self.assertRaises(ValueError, decode, invalid)
