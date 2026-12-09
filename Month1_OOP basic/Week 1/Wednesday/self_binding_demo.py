"""Kiểm chứng cơ chế truyền `self` và Bound Method trong Python.

Tham chiếu: Class_Object OOP.md (Chương 7 - Python Distilled):
- Mục 7.2 (tr. 154): Instance Method & tham số `self`.
- Mục 7.4 (tr. 158) & Mục 7.17 (tr. 183): Bound Method và cơ chế Descriptor `__get__()` của hàm.
- Mục 7.5 (tr. 158): Bắt buộc chỉ định tường minh `self.` bên trong phương thức.
"""

from __future__ import annotations

import inspect
import types


class Account:
    """Lớp tài khoản minh họa cơ chế gọi phương thức qua instance và qua class."""

    def __init__(self, owner: str, balance: float) -> None:
        self.owner: str = owner
        self.balance: float = float(balance)

    def __repr__(self) -> str:
        # Dùng type(self).__name__ để lớp con hiển thị đúng tên lớp (Mục 6 - Lỗi #2)
        return f"{type(self).__name__}({self.owner!r}, {self.balance!r})"

    def deposit(self, amount: float) -> int:
        """Nạp tiền và trả về `id(self)` để kiểm chứng đối tượng được truyền vào `self`."""
        self.balance += amount
        return id(self)

    def withdraw(self, amount: float) -> int:
        """Rút tiền bằng cách gọi `self.deposit(-amount)`."""
        return self.deposit(-amount)

    def inquiry(self) -> float:
        return self.balance


def verify_self_mechanism() -> None:
    """Chạy các bước kiểm chứng cơ chế truyền `self` qua instance và qua class."""
    acc = Account("Guido", 1000.0)
    print(f"Khởi tạo đối tượng: {acc} (id={id(acc)})\n")

    # 1. Phân biệt truy cập qua Class vs. truy cập qua Instance
    cls_attr = Account.deposit
    inst_attr = acc.deposit

    print("=== 1. Bản chất của Account.deposit vs. acc.deposit ===")
    print(f"Account.deposit : {cls_attr!r} -> type = {type(cls_attr).__name__}")
    print(f"acc.deposit     : {inst_attr!r} -> type = {type(inst_attr).__name__}")

    assert isinstance(cls_attr, types.FunctionType)
    assert isinstance(inst_attr, types.MethodType)
    assert inspect.isfunction(Account.deposit)
    assert inspect.ismethod(acc.deposit)

    # Bound method thực chất gắn kết `acc` (__self__) với hàm gốc `Account.deposit` (__func__)
    assert inst_attr.__self__ is acc
    assert inst_attr.__func__ is Account.deposit
    # Cơ chế Descriptor của function (Mục 7.17, tr. 183):
    manual_bound = Account.deposit.__get__(acc, Account)
    assert manual_bound == inst_attr
    print("[OK] acc.deposit chính là Bound Method tạo bởi Account.deposit.__get__(acc, Account)")
    print(f"     __self__ is acc             : {inst_attr.__self__ is acc}")
    print(f"     __func__ is Account.deposit : {inst_attr.__func__ is Account.deposit}\n")

    # 2. Gọi method qua Instance: Python tự động truyền `acc` vào tham số đầu tiên `self`
    print("=== 2. Gọi qua Instance: acc.deposit(200.0) ===")
    self_id_via_instance = acc.deposit(200.0)
    assert self_id_via_instance == id(acc)
    assert acc.inquiry() == 1200.0
    print(f"Sau acc.deposit(200.0): {acc} | id(self) == id(acc): {self_id_via_instance == id(acc)}\n")

    # 3. Gọi method qua Class: ClassName.method(obj, ...) — phải truyền tường minh `acc` vào `self`
    print("=== 3. Gọi qua Class: Account.deposit(acc, 300.0) & Account.withdraw(acc, 100.0) ===")
    self_id_via_class = Account.deposit(acc, 300.0)
    assert self_id_via_class == id(acc)
    assert Account.inquiry(acc) == 1500.0

    self_id_withdraw = Account.withdraw(acc, 100.0)
    assert self_id_withdraw == id(acc)
    assert Account.inquiry(acc) == 1400.0
    print(f"Sau Account.deposit(acc, 300.0) & Account.withdraw(acc, 100.0): {acc}")
    print(f"id(self) == id(acc): {self_id_via_class == id(acc)}\n")

    # 4. Gọi Bound Method tách rời (như callback) vẫn nhớ `self` là `acc`
    print("=== 4. Lưu Bound Method vào biến và gọi độc lập ===")
    bound_deposit = acc.deposit
    bound_deposit(100.0)  # Không cần truyền `acc` vì `acc` đã được gắn sẵn trong __self__
    assert acc.balance == 1500.0
    print(f"Sau bound_deposit(100.0): {acc}\n")

    # 5. Gọi qua Class nhưng quên truyền `obj` -> thiếu đối số `amount` (vì 100.0 bị gán vào `self`)
    print("=== 5. Kiểm chứng lỗi khi gọi Account.deposit(100.0) mà quên truyền `acc` ===")
    try:
        Account.deposit(100.0)  # type: ignore[call-arg, arg-type]
        raise AssertionError("Mong đợi TypeError khi thiếu tham số.")
    except TypeError as err:
        print(f"[OK] Account.deposit(100.0) -> TypeError: {err}")

    # 6. Gọi qua Class với hai thực thể khác nhau để thấy cùng một hàm dùng chung ở lớp
    print("\n=== 6. Cùng 1 hàm Account.deposit dùng chung cho nhiều instance ===")
    other_acc = Account("Beazley", 500.0)
    assert acc.deposit.__func__ is other_acc.deposit.__func__ is Account.deposit
    Account.deposit(other_acc, 250.0)
    assert other_acc.balance == 750.0
    assert acc.balance == 1500.0  # Trạng thái của `acc` không bị ảnh hưởng
    print(f"acc       = {acc}")
    print(f"other_acc = {other_acc}")
    print("[OK] Cả hai dùng chung Account.deposit nhưng thao tác trên __dict__ riêng của từng `self`!")

    print("\nTất cả kiểm chứng cơ chế truyền `self` đều đạt!")


if __name__ == "__main__":
    verify_self_mechanism()
