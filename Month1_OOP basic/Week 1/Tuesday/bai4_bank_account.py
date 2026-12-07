"""Bài 4 (Mục 9 - Class.md): Khá - Quy ước đóng gói `_non_public`.

Yêu cầu:
- Xây dựng lớp `BankAccount` có thuộc tính nội bộ `_balance: float`.
- Cung cấp các phương thức công khai `deposit(amount: float)`, `withdraw(amount: float)`
  (kiểm tra không cho rút quá số dư) và `get_balance() -> float`.
"""

from __future__ import annotations


class BankAccount:
    """Đại diện cho tài khoản ngân hàng tuân thủ quy ước đóng gói `_non_public`."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        if not owner.strip():
            raise ValueError("Tên chủ tài khoản không được để trống.")
        if balance < 0:
            raise ValueError("Số dư ban đầu không được âm.")

        self.owner: str = owner.strip()
        self._balance: float = float(balance)

    def deposit(self, amount: float) -> None:
        """Nạp thêm tiền vào tài khoản."""
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._balance += float(amount)

    def withdraw(self, amount: float) -> None:
        """Rút tiền từ tài khoản (không cho rút quá số dư hiện có)."""
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        if amount > self._balance:
            raise ValueError(
                f"Không thể rút {amount:,.0f}: số dư hiện tại chỉ có {self._balance:,.0f}."
            )
        self._balance -= float(amount)

    def get_balance(self) -> float:
        """Lấy số dư hiện tại của tài khoản."""
        return self._balance

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance:.2f})"


if __name__ == "__main__":
    account = BankAccount("Nguyễn Văn A", balance=500_000.0)
    print("Tài khoản ban đầu:", account)

    account.deposit(250_000.0)
    assert account.get_balance() == 750_000.0
    print(f"Sau khi nạp 250,000: {account.get_balance():,.0f} VND")

    account.withdraw(400_000.0)
    assert account.get_balance() == 350_000.0
    print(f"Sau khi rút 400,000: {account.get_balance():,.0f} VND")

    # Kiểm tra rút quá số dư
    try:
        account.withdraw(1_000_000.0)
        raise AssertionError("Mong đợi ValueError khi rút quá số dư.")
    except ValueError as err:
        print(f"[OK] Rút quá số dư -> ValueError: {err}")

    print("\nBài 4: Tất cả kiểm thử đều đạt!")
