
import unittest

from the_thanh_vien import (
    make_members,
    normalize_phone,
    validate_phone,
    validate_amount,
    lookup_member,
    register_member,
    earn_points,
    redeem_points,
    cancel_member,
)


class TestWinMartMember(unittest.TestCase):

    def setUp(self):
        self.members = make_members()

    def test_normalize_phone(self):
        self.assertEqual(
            normalize_phone(" 090.123.4567 "),
            "0901234567"
        )

    def test_invalid_phone(self):
        invalid_phones = [
            "",
            "123456789",
            "1234567890",
            "090123456",
            "09012345678",
            "abcdefghij",
        ]

        for phone in invalid_phones:
            with self.subTest(phone=phone):
                self.assertFalse(validate_phone(phone))

    def test_lookup_member(self):
        phone = next(iter(self.members))
        result = lookup_member(self.members, phone)
        self.assertIsNotNone(result)

    def test_register_member(self):
        register_member(self.members, "0912345678")
        self.assertIn("0912345678", self.members)

    def test_register_duplicate(self):
        phone = next(iter(self.members))

        with self.assertRaises(ValueError):
            register_member(self.members, phone)

    def test_register_invalid_phone(self):
        with self.assertRaises(ValueError):
            register_member(self.members, "123456789")

    def test_validate_amount(self):
        self.assertTrue(validate_amount(1000))
        self.assertFalse(validate_amount(999))
        self.assertFalse(validate_amount(-1000))
        self.assertFalse(validate_amount(1000.5))
        self.assertFalse(validate_amount("abc"))

    def test_earn_points(self):
        phone = next(iter(self.members))
        old_points = self.members[phone]

        earn_points(self.members, phone, 10000)

        self.assertEqual(
            self.members[phone],
            old_points + 10
        )

    def test_earn_invalid_amount(self):
        phone = next(iter(self.members))
        old_points = self.members[phone]

        with self.assertRaises(ValueError):
            earn_points(self.members, phone, 999)

        self.assertEqual(self.members[phone], old_points)

    def test_redeem_points(self):
        phone = next(iter(self.members))
        self.members[phone] = 100

        redeem_points(self.members, phone, 50)

        self.assertEqual(self.members[phone], 50)

    def test_redeem_zero_points(self):
        phone = next(iter(self.members))
        old_points = self.members[phone]

        with self.assertRaises(ValueError):
            redeem_points(self.members, phone, 0)

        self.assertEqual(self.members[phone], old_points)

    def test_redeem_exceed_balance(self):
        phone = next(iter(self.members))
        old_points = self.members[phone]

        with self.assertRaises(ValueError):
            redeem_points(self.members, phone, old_points + 1)

        self.assertEqual(self.members[phone], old_points)

    def test_cancel_member(self):
        phone = next(iter(self.members))

        cancel_member(self.members, phone)

        self.assertNotIn(phone, self.members)

    def test_cancel_invalid_member(self):
        with self.assertRaises(ValueError):
            cancel_member(self.members, "0999999999")


if __name__ == "__main__":
    unittest.main(verbosity=2)
