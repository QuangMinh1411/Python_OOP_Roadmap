"""Bài ôn luyện 1: CreditCard — validation, property và bất biến trạng thái.

Tham chiếu: Tuesday, Chương 5, mục 5.1–5.4; Wednesday, Item 44.
Quy ước bài tập: số thẻ có 16 chữ số ASCII, hạn dùng MM/YYYY,
tiền là số nguyên VND. Không kiểm tra Luhn hoặc kết nối ngân hàng.
"""

from __future__ import annotations

from datetime import date
import re


def _positive_money(value: int, field: str) -> int:
    """Dùng chung cho hạn mức, số tiền chi tiêu và số tiền trả nợ (DRY)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{field} phải là số nguyên VND, không nhận bool.")
    if value <= 0:
        raise ValueError(f"{field} phải lớn hơn 0.")
    return value


class CreditCard:
    """Thẻ tín dụng với bất biến 0 <= balance <= credit_limit.

    Các setter kiểm tra trước khi ghi để phép gán thất bại giữ nguyên dữ liệu.
    Thẻ được dùng đến hết tháng hết hạn; thẻ hết hạn vẫn được trả nợ.
    """

    def __init__(
        self, card_number: str, expiry_date: str, credit_limit: int
    ) -> None:
        self._balance = 0
        # Đi qua setter để không lặp validation trong __init__.
        self.card_number = card_number
        self.expiry_date = expiry_date
        self.credit_limit = credit_limit

    @property
    def card_number(self) -> str:
        """Số thẻ đã chuẩn hóa thành 16 chữ số."""
        return self._card_number

    @card_number.setter
    def card_number(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("card_number phải là chuỗi để giữ số 0 ở đầu.")
        # Chỉ nhận chuỗi liền hoặc bốn nhóm ngăn bằng dấu cách/dấu gạch ngang.
        if re.fullmatch(r"[0-9]{16}|[0-9]{4}([ -])[0-9]{4}\1[0-9]{4}\1[0-9]{4}", value) is None:
            raise ValueError("card_number phải gồm 16 chữ số hoặc 4 nhóm 4 chữ số.")
        self._card_number = value.replace(" ", "").replace("-", "")

    @property
    def expiry_date(self) -> str:
        """Tháng hết hạn theo định dạng MM/YYYY."""
        return self._expiry_date

    @expiry_date.setter
    def expiry_date(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError("expiry_date phải là chuỗi MM/YYYY.")
        if re.fullmatch(r"(0[1-9]|1[0-2])/[0-9]{4}", value) is None:
            raise ValueError("expiry_date phải đúng định dạng MM/YYYY, tháng từ 01 đến 12.")
        month, year = map(int, value.split("/"))
        today = date.today()
        if (year, month) < (today.year, today.month):
            raise ValueError("Không thể đặt ngày hết hạn trong tháng đã qua.")
        self._expiry_date = value

    @property
    def credit_limit(self) -> int:
        """Hạn mức tín dụng, không được thấp hơn dư nợ hiện tại."""
        return self._credit_limit

    @credit_limit.setter
    def credit_limit(self, value: int) -> None:
        valid_limit = _positive_money(value, "credit_limit")
        if valid_limit < self._balance:
            raise ValueError("credit_limit không được thấp hơn dư nợ hiện tại.")
        self._credit_limit = valid_limit

    @property
    def balance(self) -> int:
        """Dư nợ chỉ đọc; thay đổi qua charge() và pay()."""
        return self._balance

    @property
    def available_credit(self) -> int:
        """Hạn mức còn lại, tính lại khi đọc để tránh dữ liệu cũ."""
        return self._credit_limit - self._balance

    @property
    def is_expired(self) -> bool:
        """Kiểm tra lại theo ngày hiện tại, không lưu cache kết quả."""
        month, year = map(int, self._expiry_date.split("/"))
        today = date.today()
        return (year, month) < (today.year, today.month)

    @property
    def masked_number(self) -> str:
        """Số thẻ để hiển thị trong ví dụ và repr."""
        return f"**** **** **** {self._card_number[-4:]}"

    def charge(self, amount: int) -> None:
        """Chi tiêu: thẻ phải còn hạn và còn đủ hạn mức."""
        valid_amount = _positive_money(amount, "amount")
        if self.is_expired:
            raise ValueError("Không thể chi tiêu bằng thẻ đã hết hạn.")
        if valid_amount > self.available_credit:
            raise ValueError("Số tiền chi tiêu vượt hạn mức còn lại.")
        self._balance += valid_amount

    def pay(self, amount: int) -> None:
        """Trả nợ, không nhận số tiền lớn hơn dư nợ."""
        valid_amount = _positive_money(amount, "amount")
        if valid_amount > self._balance:
            raise ValueError("Số tiền trả không được vượt dư nợ.")
        self._balance -= valid_amount

    def __repr__(self) -> str:
        return (
            f"CreditCard(card_number={self.masked_number!r}, "
            f"expiry_date={self.expiry_date!r}, "
            f"credit_limit={self.credit_limit}, balance={self.balance})"
        )


if __name__ == "__main__":
    today = date.today()
    card = CreditCard("0000-1111-2222-3333", f"{today.month:02d}/{today.year}", 10_000_000)
    card.charge(2_000_000)
    card.pay(500_000)
    print(card)
    print(f"Hạn mức còn lại: {card.available_credit:,} VND")
    try:
        card.credit_limit = 1_000_000
    except ValueError as exc:
        print(f"Từ chối giảm hạn mức: {exc}")
