"""Kiểm tra hợp đồng công khai của CreditCard bằng thư viện chuẩn."""

from datetime import date
import unittest
from unittest.mock import patch

# unittest chạy bằng đường dẫn sẽ import file trong namespace của thư mục.
# Khi chạy trực tiếp hoặc dùng discover, file lại được import như module độc lập.
if __package__:
    from . import credit_card
else:
    import credit_card

CreditCard = credit_card.CreditCard


class CreditCardTests(unittest.TestCase):
    def setUp(self) -> None:
        # Patch đúng module đã import, kể cả khi tên module có tiền tố package.
        self.clock = patch.object(credit_card, "date")
        self.mock_date = self.clock.start()
        self.addCleanup(self.clock.stop)
        self.mock_date.today.return_value = date(2026, 12, 17)
        self.card = CreditCard("0000-1111-2222-3333", "12/2026", 10_000_000)

    def test_number_formats_and_leading_zero(self) -> None:
        for number in ("0000111122223333", "0000 1111 2222 3333", "0000-1111-2222-3333"):
            with self.subTest(number=number):
                self.card.card_number = number
                self.assertEqual(self.card.card_number, "0000111122223333")
        self.assertNotIn(self.card.card_number, repr(self.card))
        self.assertEqual(self.card.masked_number, "**** **** **** 3333")

    def test_invalid_numbers_keep_old_value(self) -> None:
        for number in ("", "1" * 15, "1" * 17, "a" * 16, "１" * 16,
                       "0000--1111-2222-3333", "0000 1111-2222 3333", "0 000111122223333"):
            with self.subTest(number=number):
                with self.assertRaises(ValueError):
                    self.card.card_number = number
                self.assertEqual(self.card.card_number, "0000111122223333")
        for number in (1234567890123456, None, True):
            with self.assertRaises(TypeError):
                self.card.card_number = number

    def test_invalid_expiry_keeps_old_value(self) -> None:
        for expiry in ("11/2026", "12/2025", "00/2027", "13/2027", "1/2027",
                       "01/27", "2027-01", "01/0000", " 01/2027", "０１/2027"):
            with self.subTest(expiry=expiry):
                with self.assertRaises(ValueError):
                    self.card.expiry_date = expiry
                self.assertEqual(self.card.expiry_date, "12/2026")
        with self.assertRaises(TypeError):
            self.card.expiry_date = date(2027, 1, 1)

    def test_expiry_at_month_end_and_new_year(self) -> None:
        self.mock_date.today.return_value = date(2026, 12, 31)
        self.assertFalse(self.card.is_expired)
        self.card.charge(1)
        self.mock_date.today.return_value = date(2027, 1, 1)
        self.assertTrue(self.card.is_expired)
        with self.assertRaises(ValueError):
            self.card.charge(1)
        self.assertEqual(self.card.balance, 1)
        self.card.pay(1)
        self.assertEqual(self.card.balance, 0)
        self.card.expiry_date = "01/2027"
        self.assertFalse(self.card.is_expired)

    def test_leap_february(self) -> None:
        self.mock_date.today.return_value = date(2028, 2, 29)
        self.card.expiry_date = "02/2028"
        self.assertFalse(self.card.is_expired)
        self.mock_date.today.return_value = date(2028, 3, 1)
        self.assertTrue(self.card.is_expired)

    def test_limit_boundary_and_rejected_changes(self) -> None:
        self.card.charge(10_000_000)
        self.assertEqual(self.card.available_credit, 0)
        with self.assertRaises(ValueError):
            self.card.charge(1)
        with self.assertRaises(ValueError):
            self.card.credit_limit = 9_999_999
        self.assertEqual(self.card.credit_limit, 10_000_000)
        self.assertEqual(self.card.balance, 10_000_000)
        self.card.credit_limit = self.card.balance
        self.card.credit_limit = 12_000_000
        self.assertEqual(self.card.available_credit, 2_000_000)
        self.card.pay(10_000_000)
        self.assertEqual(self.card.balance, 0)

    def test_invalid_money_does_not_change_state(self) -> None:
        self.card.charge(100)
        for action in (lambda value: setattr(self.card, "credit_limit", value),
                       self.card.charge, self.card.pay):
            for value, error in ((0, ValueError), (-1, ValueError), (True, TypeError),
                                 (1.5, TypeError), ("100", TypeError), (None, TypeError),
                                 (float("nan"), TypeError), (float("inf"), TypeError)):
                with self.subTest(action=action, value=value):
                    with self.assertRaises(error):
                        action(value)
                    self.assertEqual((self.card.balance, self.card.credit_limit), (100, 10_000_000))
        with self.assertRaises(ValueError):
            self.card.pay(101)
        self.assertEqual(self.card.balance, 100)

    def test_read_only_and_independent_cards(self) -> None:
        other = CreditCard("4444555566667777", "01/2027", 100)
        self.card.charge(50)
        self.assertEqual(other.balance, 0)
        for name in ("balance", "available_credit", "is_expired", "masked_number"):
            with self.assertRaises(AttributeError):
                setattr(self.card, name, 0)
        for name in ("card_number", "expiry_date", "credit_limit", "balance"):
            with self.assertRaises(AttributeError):
                delattr(self.card, name)

    def test_constructor_uses_same_validation(self) -> None:
        for args, error in (
            (("bad", "12/2026", 100), ValueError),
            (("1" * 16, "11/2026", 100), ValueError),
            (("1" * 16, "12/2026", 0), ValueError),
            (("1" * 16, "12/2026", True), TypeError),
        ):
            with self.subTest(args=args):
                with self.assertRaises(error):
                    CreditCard(*args)


if __name__ == "__main__":
    unittest.main()
