"""Bài thực hành Chương 2 (Class.md): Xây dựng lớp BankAccount.

Áp dụng các nguyên lý từ Class.md:
- Khởi tạo đầy đủ thuộc tính trong __init__() với giá trị mặc định (Mục 2.3.3).
- Chú thích kiểu dữ liệu (Type hints) đầy đủ để kiểm tra bằng mypy (Mục 2.3.2 & 2.3.3).
- Quy ước đóng gói nội bộ bằng một dấu gạch dưới `_balance` thay vì `__balance` (Mục 2.5).
"""

from __future__ import annotations


class BankAccount:
    """Đại diện cho một tài khoản ngân hàng cơ bản."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        """Khởi tạo tài khoản với tên chủ sở hữu và số dư ban đầu.

        Args:
            owner: Tên chủ tài khoản (không được để trống).
            balance: Số dư ban đầu (mặc định là 0.0, không được âm).

        Raises:
            ValueError: Nếu tên chủ tài khoản rỗng hoặc số dư ban đầu âm.
        """
        if not owner.strip():
            raise ValueError("Tên chủ tài khoản không được để trống.")
        if balance < 0:
            raise ValueError("Số dư ban đầu không được âm.")

        self.owner: str = owner.strip()
        # Quy ước Mục 2.5: dùng 1 dấu gạch dưới cho trạng thái nội bộ (non-public)
        self._balance: float = float(balance)

    def deposit(self, amount: float) -> None:
        """Nạp tiền vào tài khoản.

        Args:
            amount: Số tiền cần nạp (phải lớn hơn 0).

        Raises:
            ValueError: Nếu số tiền nạp <= 0.
        """
        if amount <= 0:
            raise ValueError("Số tiền nạp phải lớn hơn 0.")
        self._balance += float(amount)

    def withdraw(self, amount: float) -> None:
        """Rút tiền từ tài khoản.

        Args:
            amount: Số tiền cần rút (phải > 0 và không vượt quá số dư hiện tại).

        Raises:
            ValueError: Nếu số tiền rút <= 0 hoặc vượt quá số dư.
        """
        if amount <= 0:
            raise ValueError("Số tiền rút phải lớn hơn 0.")
        if amount > self._balance:
            raise ValueError(
                f"Số dư không đủ (hiện có: {self._balance:,.0f}, yêu cầu rút: {amount:,.0f})."
            )
        self._balance -= float(amount)

    def get_balance(self) -> float:
        """Trả về số dư hiện tại của tài khoản."""
        return self._balance

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance:.2f})"


if __name__ == "__main__":
    # 1. Khởi tạo tài khoản với số dư mặc định = 0
    acc_default = BankAccount("Minh Quang")
    assert acc_default.owner == "Minh Quang"
    assert acc_default.get_balance() == 0.0

    # 2. Khởi tạo tài khoản có số dư ban đầu, nạp tiền và rút tiền
    acc = BankAccount("Lan Anh", balance=1_000_000)
    print("Khởi tạo:", acc)

    acc.deposit(500_000)
    assert acc.get_balance() == 1_500_000.0
    print(f"Sau khi nạp 500,000: {acc.get_balance():,.0f} VND")

    acc.withdraw(300_000)
    assert acc.get_balance() == 1_200_000.0
    print(f"Sau khi rút 300,000: {acc.get_balance():,.0f} VND")

    # 3. Kiểm tra các trường hợp lỗi (nạp/rút không hợp lệ, rút quá số dư)
    for action_name, action in [
        ("Khởi tạo số dư âm", lambda: BankAccount("Test", -100)),
        ("Nạp số tiền <= 0", lambda: acc.deposit(0)),
        ("Rút số tiền <= 0", lambda: acc.withdraw(-50_000)),
        ("Rút quá số dư", lambda: acc.withdraw(5_000_000)),
    ]:
        try:
            action()
            raise AssertionError(f"Mong đợi ValueError cho trường hợp: {action_name}")
        except ValueError as err:
            print(f"[OK] {action_name} -> bắt được ValueError: {err}")

    print("\nTất cả kiểm thử đều đạt!")
