"""Bài thực hành Week 2 - Saturday: Lớp `BankAccountV2` chuẩn hóa Encapsulation.

Nâng cấp từ `BankAccount` (Week 1) dựa trên `when_to_use_object_oriented_programming.md`
(Chương 5 - Mục 5.2 & 5.4):
- Bảo vệ số dư (`balance`) bằng `@property` chỉ đọc; chỉ có thể thay đổi qua `deposit()`
  và `withdraw()`, không cho phép gán hoặc xóa trực tiếp từ bên ngoài.
- Bảo vệ lịch sử giao dịch (`transactions`) bằng bản sao `tuple[Transaction, ...]` chứa
  các đối tượng `Transaction` bất biến (`@dataclass(frozen=True)`).
- Quản lý hạn mức rút tiền (`withdrawal_limit`) qua `@property` kèm setter kiểm tra
  hợp lệ (`> 0`) và cưỡng chế hạn mức trong mỗi lần rút `withdraw()`.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
import math


class TransactionType(StrEnum):
    """Loại giao dịch phát sinh trên tài khoản."""

    INITIAL = "INITIAL"
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"


def _validate_text(value: object, field_name: str, *, allow_empty: bool = False) -> str:
    """Kiểm tra chuỗi hợp lệ và chuẩn hóa khoảng trắng hai đầu."""
    if not isinstance(value, str):
        raise TypeError(
            f"{field_name} phải là chuỗi (str), nhận được: {type(value).__name__}"
        )
    cleaned = value.strip()
    if not allow_empty and not cleaned:
        raise ValueError(f"{field_name} không được để trống.")
    return cleaned


def _validate_amount(value: object, field_name: str, *, allow_zero: bool = False) -> float:
    """Kiểm tra số tiền hợp lệ (loại trừ `bool`, `NaN`, `inf`)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"{field_name} phải là kiểu số (int/float), nhận được: {type(value).__name__}"
        )
    numeric = float(value)
    if not math.isfinite(numeric):
        raise ValueError(f"{field_name} phải là số hữu hạn, nhận được: {value!r}")
    if allow_zero and numeric < 0.0:
        raise ValueError(f"{field_name} không được âm, nhận được: {value!r}")
    if not allow_zero and numeric <= 0.0:
        raise ValueError(f"{field_name} phải lớn hơn 0, nhận được: {value!r}")
    return numeric


@dataclass(frozen=True)
class Transaction:
    """Bản ghi giao dịch bất biến (không thể sửa sau khi phát sinh)."""

    tx_type: TransactionType
    amount: float
    balance_after: float
    timestamp: datetime
    note: str = ""


class BankAccountV2:
    """Tài khoản ngân hàng chuẩn hóa đóng gói: bảo vệ số dư, lịch sử giao dịch và hạn mức rút."""

    _DEFAULT_WITHDRAWAL_LIMIT: float = 5_000_000.0

    def __init__(
        self,
        owner: str,
        balance: float = 0.0,
        withdrawal_limit: float = _DEFAULT_WITHDRAWAL_LIMIT,
    ) -> None:
        self.owner = owner
        self.withdrawal_limit = withdrawal_limit

        initial_balance = _validate_amount(balance, "balance", allow_zero=True)
        self._balance: float = initial_balance
        self._transactions: list[Transaction] = []

        if initial_balance > 0.0:
            self._record_transaction(
                TransactionType.INITIAL,
                initial_balance,
                note="Số dư khởi tạo",
            )

    @property
    def owner(self) -> str:
        """Tên chủ tài khoản."""
        return self._owner

    @owner.setter
    def owner(self, value: str) -> None:
        self._owner = _validate_text(value, "owner")

    @property
    def balance(self) -> float:
        """Số dư hiện tại của tài khoản (chỉ đọc)."""
        return self._balance

    @property
    def withdrawal_limit(self) -> float:
        """Hạn mức rút tối đa cho mỗi giao dịch (> 0)."""
        return self._withdrawal_limit

    @withdrawal_limit.setter
    def withdrawal_limit(self, value: float) -> None:
        self._withdrawal_limit = _validate_amount(value, "withdrawal_limit")

    @property
    def transactions(self) -> tuple[Transaction, ...]:
        """Bản sao bất biến (`tuple`) của lịch sử giao dịch (chỉ đọc)."""
        return tuple(self._transactions)

    @property
    def total_deposited(self) -> float:
        """Tổng số tiền đã nạp vào tài khoản (chỉ đọc)."""
        return math.fsum(
            tx.amount for tx in self._transactions if tx.tx_type == TransactionType.DEPOSIT
        )

    @property
    def total_withdrawn(self) -> float:
        """Tổng số tiền đã rút khỏi tài khoản (chỉ đọc)."""
        return math.fsum(
            tx.amount for tx in self._transactions if tx.tx_type == TransactionType.WITHDRAWAL
        )

    def _record_transaction(
        self,
        tx_type: TransactionType,
        amount: float,
        note: str = "",
    ) -> Transaction:
        tx = Transaction(
            tx_type=tx_type,
            amount=amount,
            balance_after=self._balance,
            timestamp=datetime.now(),
            note=note,
        )
        self._transactions.append(tx)
        return tx

    def deposit(self, amount: float, note: str = "") -> Transaction:
        """Nạp tiền vào tài khoản và ghi nhận giao dịch bất biến."""
        valid_amount = _validate_amount(amount, "amount")
        clean_note = _validate_text(note, "note", allow_empty=True)
        self._balance += valid_amount
        return self._record_transaction(TransactionType.DEPOSIT, valid_amount, clean_note)

    def withdraw(self, amount: float, note: str = "") -> Transaction:
        """Rút tiền từ tài khoản, kiểm tra đồng thời hạn mức rút và số dư."""
        valid_amount = _validate_amount(amount, "amount")
        clean_note = _validate_text(note, "note", allow_empty=True)

        if valid_amount > self._withdrawal_limit:
            raise ValueError(
                f"Số tiền rút ({valid_amount:,.0f}) vượt quá hạn mức mỗi lần rút "
                f"({self._withdrawal_limit:,.0f})."
            )
        if valid_amount > self._balance:
            raise ValueError(
                f"Số dư không đủ (hiện có: {self._balance:,.0f}, yêu cầu rút: {valid_amount:,.0f})."
            )

        self._balance -= valid_amount
        return self._record_transaction(TransactionType.WITHDRAWAL, valid_amount, clean_note)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(owner={self._owner!r}, "
            f"balance={self._balance:.2f}, withdrawal_limit={self._withdrawal_limit:.2f})"
        )


if __name__ == "__main__":
    # 1. Khởi tạo tài khoản hợp lệ với số dư ban đầu và hạn mức rút
    acc = BankAccountV2("Lan Anh", balance=10_000_000, withdrawal_limit=3_000_000)
    assert acc.owner == "Lan Anh"
    assert acc.balance == 10_000_000.0
    assert acc.withdrawal_limit == 3_000_000.0
    assert len(acc.transactions) == 1
    assert acc.transactions[0].tx_type == TransactionType.INITIAL

    # 2. Nạp tiền và rút tiền trong hạn mức
    acc.deposit(2_000_000, note="Thưởng dự án")
    assert acc.balance == 12_000_000.0

    acc.withdraw(2_500_000, note="Rút ATM")
    assert acc.balance == 9_500_000.0
    assert acc.total_deposited == 2_000_000.0
    assert acc.total_withdrawn == 2_500_000.0
    assert len(acc.transactions) == 3

    # 3. Kiểm tra bảo vệ số dư (`balance` chỉ đọc)
    try:
        acc.balance = 999_999_999  # type: ignore[misc]
        raise AssertionError("Không được phép gán trực tiếp vào acc.balance")
    except AttributeError as exc:
        print(f"Thử gán acc.balance = ... -> AttributeError: {exc}")

    # 4. Kiểm tra lịch sử giao dịch bất biến (tuple + frozen Transaction)
    history = acc.transactions
    assert isinstance(history, tuple)

    try:
        history.append(history[0])  # type: ignore[attr-defined]
        raise AssertionError("tuple lịch sử giao dịch không được phép có .append()")
    except AttributeError as exc:
        print(f"Thử sửa list transactions -> AttributeError: {exc}")

    try:
        history[0].amount = 1.0  # type: ignore[misc]
        raise AssertionError("Transaction bất biến không được phép sửa amount")
    except AttributeError as exc:
        print(f"Thử sửa Transaction.amount -> AttributeError: {exc}")

    try:
        acc.transactions = ()  # type: ignore[misc]
        raise AssertionError("Không được phép gán đè acc.transactions")
    except AttributeError as exc:
        print(f"Thử gán acc.transactions = () -> AttributeError: {exc}")

    # 5. Kiểm tra hạn mức rút và bảo vệ setter của `withdrawal_limit`
    try:
        acc.withdraw(4_000_000)
        raise AssertionError("Phải chặn rút tiền vượt quá hạn mức")
    except ValueError as exc:
        print(f"Rút vượt hạn mức -> ValueError: {exc}")
    assert acc.balance == 9_500_000.0

    # Nâng hạn mức lên 5,000,000 -> rút 4,000,000 thành công
    acc.withdrawal_limit = 5_000_000
    acc.withdraw(4_000_000, note="Chuyển khoản lớn")
    assert acc.balance == 5_500_000.0

    # Rút vượt số dư hiện tại (khi nâng hạn mức cao hơn số dư) -> ValueError
    acc.withdrawal_limit = 10_000_000
    try:
        acc.withdraw(6_000_000)
        raise AssertionError("Phải chặn rút vượt số dư")
    except ValueError as exc:
        print(f"Rút vượt số dư -> ValueError: {exc}")

    # Hạn mức không hợp lệ (<= 0 hoặc bool/NaN) -> bị từ chối, giữ nguyên hạn mức cũ
    for bad_limit, expected_exc in (
        (0, ValueError),
        (-100_000, ValueError),
        (float("nan"), ValueError),
        (True, TypeError),
    ):
        try:
            acc.withdrawal_limit = bad_limit  # type: ignore[assignment]
            raise AssertionError("Phải từ chối withdrawal_limit không hợp lệ")
        except expected_exc:
            pass
    assert acc.withdrawal_limit == 10_000_000.0

    print(f"\nTất cả kiểm tra cho {acc!r} đều đạt!")
