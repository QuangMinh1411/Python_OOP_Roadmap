"""So sánh `obj.__dict__` và `ClassName.__dict__` trước và sau khi gán thuộc tính động.

Tham chiếu: `Class_Object OOP.md` (Chương 7 - Python Distilled):
- Mục 3.1 & 3.2: Quy trình định nghĩa lớp (namespace -> `cls.__dict__`) và khởi tạo thực thể (`self.__dict__`).
- Mục 3.3 (Mục 7.25, tr. 206–207): Quy trình tra cứu thuộc tính (`Data Descriptor` -> `obj.__dict__` -> `cls.__mro__`).
- Mục 4.4 (Bảng 7.1 & 7.2, tr. 222–223): Thuộc tính nội bộ `cls.__dict__` và `i.__dict__`.
"""

from __future__ import annotations

import types
from typing import ClassVar


class Account:
    """Lớp tài khoản minh họa không gian tên mức lớp (`__dict__`) và mức thực thể (`__dict__`)."""

    bank_name: ClassVar[str] = "PyBank"
    interest_rate: ClassVar[float] = 0.05

    def __init__(self, owner: str, balance: float) -> None:
        self.owner: str = owner
        self.balance: float = float(balance)

    def deposit(self, amount: float) -> None:
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        self.deposit(-amount)

    def inquiry(self) -> float:
        return self.balance

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.owner!r}, {self.balance!r})"


def _format_class_dict(cls: type) -> dict[str, str]:
    """Định dạng `cls.__dict__` gọn gàng để dễ quan sát khi in ra terminal."""
    formatted: dict[str, str] = {}
    for key, value in cls.__dict__.items():
        if key == "__doc__" and isinstance(value, str):
            formatted[key] = f"{value[:45]}..." if len(value) > 45 else value
        elif isinstance(value, types.FunctionType):
            formatted[key] = f"<function {cls.__name__}.{key}>"
        else:
            formatted[key] = repr(value)
    return formatted


def print_snapshot(title: str, cls: type, instances: dict[str, object]) -> None:
    """In ảnh chụp so sánh `obj.__dict__` của các thực thể với `ClassName.__dict__`."""
    print(f"\n{'=' * 78}")
    print(f" {title}")
    print(f"{'=' * 78}")

    for label, obj in instances.items():
        print(f"• {label}.__dict__ ({type(obj.__dict__).__name__}):")
        print(f"    keys  : {list(obj.__dict__.keys())}")
        print(f"    items : {obj.__dict__}")

    cls_dict_pretty = _format_class_dict(cls)
    print(f"• {cls.__name__}.__dict__ ({type(cls.__dict__).__name__}):")
    print(f"    keys  : {list(cls.__dict__.keys())}")
    for key, repr_val in cls_dict_pretty.items():
        print(f"    {key:<22}: {repr_val}")


def run_demo() -> None:
    """Chạy toàn bộ các kịch bản in và so sánh `obj.__dict__` vs. `ClassName.__dict__`."""
    acc1 = Account("Guido", 1000.0)
    acc2 = Account("Beazley", 500.0)

    # =========================================================================
    # BƯỚC 1: TRƯỚC KHI GÁN THUỘC TÍNH ĐỘNG
    # =========================================================================
    print_snapshot(
        "1. TRƯỚC KHI GÁN THUỘC TÍNH ĐỘNG (Trạng thái khởi tạo ban đầu)",
        Account,
        {"acc1": acc1, "acc2": acc2},
    )

    # Kiểm chứng kiểu dữ liệu của __dict__ ở instance vs. class
    assert isinstance(acc1.__dict__, dict)
    assert isinstance(Account.__dict__, types.MappingProxyType)

    # Dữ liệu riêng nằm ở instance.__dict__, phương thức & class variable nằm ở Class.__dict__
    assert set(acc1.__dict__.keys()) == {"owner", "balance"}
    assert set(acc2.__dict__.keys()) == {"owner", "balance"}
    assert "bank_name" in Account.__dict__ and "bank_name" not in acc1.__dict__
    assert "interest_rate" in Account.__dict__ and "interest_rate" not in acc1.__dict__
    assert "deposit" in Account.__dict__ and "deposit" not in acc1.__dict__

    print("\n[Nhận xét 1]")
    print("  - acc1.__dict__ là `dict` thường, chỉ chứa trạng thái riêng: {'owner', 'balance'}.")
    print("  - Account.__dict__ là `mappingproxy` (chỉ đọc trực tiếp), chứa class attributes")
    print("    ('bank_name', 'interest_rate'), các methods ('__init__', 'deposit', ...) và metadata.")

    # =========================================================================
    # BƯỚC 2: GÁN THUỘC TÍNH ĐỘNG MỚI LÊN INSTANCE (`acc1`)
    # =========================================================================
    class_keys_before = set(Account.__dict__.keys())

    acc1.vip_tier = "Gold"  # type: ignore[attr-defined]
    setattr(acc1, "branch", "Ha Noi")
    # Vì acc1.__dict__ là dict mutable, ghi thẳng vào __dict__ cũng tạo thuộc tính động tương đương:
    acc1.__dict__["note"] = "Khách hàng ưu tiên"

    print_snapshot(
        "2. SAU KHI GÁN THUỘC TÍNH ĐỘNG LÊN `acc1` (vip_tier, branch, note)",
        Account,
        {"acc1": acc1, "acc2": acc2},
    )

    assert acc1.vip_tier == "Gold"  # type: ignore[attr-defined]
    assert acc1.branch == "Ha Noi"  # type: ignore[attr-defined]
    assert acc1.note == "Khách hàng ưu tiên"  # type: ignore[attr-defined]
    assert {"vip_tier", "branch", "note"}.issubset(acc1.__dict__.keys())
    # Không ảnh hưởng tới instance khác (acc2) và không làm thay đổi Account.__dict__
    assert not hasattr(acc2, "vip_tier")
    assert set(acc2.__dict__.keys()) == {"owner", "balance"}
    assert set(Account.__dict__.keys()) == class_keys_before

    print("\n[Nhận xét 2]")
    print("  - Thuộc tính động gán vào `acc1` CHỈ xuất hiện trong `acc1.__dict__`.")
    print("  - `acc2.__dict__` và `Account.__dict__` hoàn toàn không bị thay đổi.")

    # =========================================================================
    # BƯỚC 3: GÁN THUỘC TÍNH ĐỘNG TRÙNG TÊN CLASS ATTRIBUTE (SHADOWING)
    # =========================================================================
    acc1.interest_rate = 0.08  # type: ignore[misc]  # Tạo key mới trong acc1.__dict__

    print_snapshot(
        "3. SAU KHI GÁN `acc1.interest_rate = 0.08` (Che khuất / Shadowing Class Attribute)",
        Account,
        {"acc1": acc1, "acc2": acc2},
    )

    assert "interest_rate" in acc1.__dict__
    assert "interest_rate" not in acc2.__dict__
    assert acc1.interest_rate == 0.08  # Tìm thấy ở acc1.__dict__ trước (Ưu tiên 2)
    assert acc2.interest_rate == 0.05  # Không có trong acc2.__dict__ -> tra cứu lên Account.__dict__
    assert Account.interest_rate == 0.05  # Giá trị trên lớp KHÔNG bị sửa đổi

    print("\n[Nhận xét 3]")
    print(f"  - acc1.interest_rate    = {acc1.interest_rate} (lấy từ acc1.__dict__ - che khuất lớp)")
    print(f"  - acc2.interest_rate    = {acc2.interest_rate} (lấy từ Account.__dict__)")
    print(f"  - Account.interest_rate = {Account.interest_rate} (giá trị gốc trên lớp giữ nguyên)")

    # =========================================================================
    # BƯỚC 4: GÁN THUỘC TÍNH ĐỘNG LÊN CLASS (`Account`)
    # =========================================================================
    # Kiểm chứng không thể sửa trực tiếp Account.__dict__ vì là mappingproxy
    try:
        Account.__dict__["currency"] = "VND"  # type: ignore[index]
        raise AssertionError("Mong đợi TypeError khi ghi trực tiếp vào Account.__dict__.")
    except TypeError as err:
        print(f"\n[Kiểm chứng mappingproxy] Account.__dict__['currency'] = 'VND' -> TypeError: {err}")

    # Cách đúng: gán qua đối tượng lớp `Account.attr = ...` (hoặc `setattr(Account, ...)`)
    Account.currency = "VND"  # type: ignore[attr-defined]

    print_snapshot(
        "4. SAU KHI GÁN THUỘC TÍNH ĐỘNG LÊN LỚP (`Account.currency = 'VND'`)",
        Account,
        {"acc1": acc1, "acc2": acc2},
    )

    assert "currency" in Account.__dict__
    assert "currency" not in acc1.__dict__
    assert "currency" not in acc2.__dict__
    assert acc1.currency == "VND"  # type: ignore[attr-defined]
    assert acc2.currency == "VND"  # type: ignore[attr-defined]

    print("\n[Nhận xét 4]")
    print("  - `currency` chỉ nằm trong `Account.__dict__`, KHÔNG nằm trong `acc1.__dict__`/`acc2.__dict__`.")
    print("  - Tuy nhiên cả `acc1.currency` và `acc2.currency` đều truy cập được nhờ chuỗi tra cứu MRO.")

    # =========================================================================
    # BƯỚC 5: XÓA THUỘC TÍNH ĐỘNG TRÊN INSTANCE -> HẾT SHADOWING
    # =========================================================================
    del acc1.interest_rate
    del acc1.vip_tier  # type: ignore[attr-defined]

    print_snapshot(
        "5. SAU KHI XÓA `del acc1.interest_rate` & `del acc1.vip_tier`",
        Account,
        {"acc1": acc1, "acc2": acc2},
    )

    assert "interest_rate" not in acc1.__dict__
    assert "vip_tier" not in acc1.__dict__
    assert acc1.interest_rate == 0.05  # Tự động quay lại đọc từ Account.__dict__

    print("\n[Nhận xét 5]")
    print("  - Xóa `acc1.interest_rate` chỉ xóa khóa khỏi `acc1.__dict__`.")
    print(f"  - Khi truy cập lại `acc1.interest_rate` -> tự động rơi về `Account.__dict__`: {acc1.interest_rate}")

    # =========================================================================
    # TỔNG KẾT SO SÁNH
    # =========================================================================
    print(f"\n{'=' * 78}")
    print(" TÓM TẮT SO SÁNH `obj.__dict__` vs. `ClassName.__dict__`")
    print(f"{'=' * 78}")
    print(
        "| Tiêu chí             | obj.__dict__                    | ClassName.__dict__                    |\n"
        "|----------------------|---------------------------------|---------------------------------------|\n"
        "| Kiểu dữ liệu         | dict (có thể sửa trực tiếp)     | mappingproxy (chặn sửa trực tiếp)     |\n"
        "| Nội dung lưu trữ     | Instance attributes riêng lẻ    | Class attributes, methods, metadata   |\n"
        "| Phạm vi ảnh hưởng    | Chỉ riêng thực thể `obj`        | Dùng chung cho lớp & mọi thực thể     |\n"
        "| Khi gán `obj.x = v`  | Thêm/sửa `x` trong obj.__dict__ | Không đổi (kể cả khi trùng tên lớp)   |\n"
        "| Khi gán `Cls.y = v`  | Không thêm vào obj.__dict__     | Thêm `y` vào Class.__dict__           |\n"
        "| Thứ tự tra cứu       | Kiểm tra trước Class.__dict__*  | Kiểm tra sau obj.__dict__ (theo MRO)  |\n"
        "(*) Ngoại lệ: Data Descriptor (có __set__) trên lớp luôn được ưu tiên hơn obj.__dict__."
    )
    print("\nTất cả kiểm chứng so sánh `obj.__dict__` và `ClassName.__dict__` đều đạt!")


if __name__ == "__main__":
    run_demo()
