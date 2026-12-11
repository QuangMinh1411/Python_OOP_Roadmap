"""Xây dựng hàm `inspect_object(obj)` liệt kê thuộc tính instance, class và phương thức.

Tham chiếu: `Class_Object OOP.md` (Chương 7 - Python Distilled):
- Mục 3.3 (Mục 7.25, tr. 206–207): Quy trình tra cứu thuộc tính (`Data Descriptor` -> `obj.__dict__` -> `cls.__mro__`).
- Mục 4.1 (Mục 7.19, tr. 190–191): Duyệt chuỗi kế thừa theo MRO (C3 Linearization).
- Mục 4.4 (Bảng 7.1 & 7.2, tr. 222–223): Không gian tên `cls.__dict__` và `i.__dict__`.
- Mục 7.1 (Mục 7.2, 7.12, 7.13): Phân biệt Instance Method, `@classmethod`, `@staticmethod`.
- Mục 7.17 & 7.27: Hỗ trợ nhận diện `@property` và lớp dùng `__slots__`.
"""

from __future__ import annotations

import inspect
import types
from typing import Any, ClassVar


def _is_dunder(name: str) -> bool:
    """Kiểm tra tên có phải phương thức/thuộc tính đặc biệt dạng `__name__` không."""
    return len(name) > 4 and name.startswith("__") and name.endswith("__")


def _mangle_slot_name(owner_cls: type, slot_name: str) -> str:
    """Áp dụng quy tắc name mangling cho tên slot bắt đầu bằng `__` (như `__secret`)."""
    if slot_name.startswith("__") and not slot_name.endswith("__"):
        class_name = owner_cls.__name__.lstrip("_")
        if class_name:
            return f"_{class_name}{slot_name}"
    return slot_name


def _collect_slot_names(cls: type) -> set[str]:
    """Thu thập toàn bộ tên thuộc tính khai báo trong `__slots__` dọc theo MRO."""
    slot_names: set[str] = set()
    for base in cls.__mro__:
        raw_slots = base.__dict__.get("__slots__", ())
        if isinstance(raw_slots, str):
            raw_slots = (raw_slots,)
        for slot in raw_slots:
            if slot in ("__dict__", "__weakref__"):
                continue
            slot_names.add(_mangle_slot_name(base, slot))
    return slot_names


def _classify_method(raw_value: Any) -> tuple[str, Any] | None:
    """Phân loại một thành viên trong `cls.__dict__` nếu nó là phương thức.

    Trả về tuple `(loại_phương_thức, đối_tượng_hàm)` hoặc `None` nếu không phải phương thức.
    """
    if isinstance(raw_value, staticmethod):
        return ("staticmethod", raw_value.__func__)
    if isinstance(raw_value, classmethod):
        return ("classmethod", raw_value.__func__)
    if inspect.isfunction(raw_value):
        return ("instance method", raw_value)
    if isinstance(
        raw_value,
        (
            types.MethodDescriptorType,
            types.WrapperDescriptorType,
            types.ClassMethodDescriptorType,
            types.BuiltinFunctionType,
        ),
    ):
        return ("builtin method", raw_value)
    return None


def _format_signature(func: Any) -> str:
    """Lấy chữ ký tham số của hàm/phương thức (xử lý an toàn cho built-in C)."""
    try:
        return str(inspect.signature(func))
    except (TypeError, ValueError):
        return "(...)"


def inspect_object(
    obj: object,
    *,
    include_dunder: bool = False,
    display: bool = True,
) -> dict[str, Any]:
    """Liệt kê toàn bộ thuộc tính instance, thuộc tính class và phương thức của `obj`.

    Args:
        obj: Đối tượng bất kỳ cần kiểm tra.
        include_dunder: Nếu `True`, bao gồm cả các tên đặc biệt `__name__` (mặc định `False`).
        display: Nếu `True`, in báo cáo chi tiết ra terminal (mặc định `True`).

    Returns:
        Dictionary chứa thông tin đã phân loại gồm các khóa:
        - `class_name`: Tên lớp của đối tượng.
        - `mro`: Danh sách tên các lớp trong chuỗi MRO.
        - `instance_attributes`: Dict `{tên: giá_trị}` của thuộc tính mức thực thể.
        - `class_attributes`: Dict `{tên: giá_trị}` của thuộc tính mức lớp (bao gồm `@property`).
        - `methods`: Dict `{tên: mô_tả_loại_và_chữ_ký}` của các phương thức.
    """
    cls = type(obj)
    slot_names = _collect_slot_names(cls) if not isinstance(obj, type) else set()

    # -------------------------------------------------------------------------
    # 1. Thu thập THUỘC TÍNH INSTANCE (từ `obj.__dict__` và `__slots__`)
    # -------------------------------------------------------------------------
    instance_attributes: dict[str, Any] = {}
    instance_storage: dict[str, str] = {}

    if not isinstance(obj, type) and hasattr(obj, "__dict__"):
        for name, value in obj.__dict__.items():
            if not include_dunder and _is_dunder(name):
                continue
            instance_attributes[name] = value
            instance_storage[name] = "__dict__"

    for slot_name in sorted(slot_names):
        if not include_dunder and _is_dunder(slot_name):
            continue
        if slot_name in instance_attributes:
            continue
        try:
            instance_attributes[slot_name] = getattr(obj, slot_name)
            instance_storage[slot_name] = "__slots__"
        except AttributeError:
            # Slot đã khai báo nhưng chưa được gán giá trị
            continue

    # -------------------------------------------------------------------------
    # 2. Thu thập THUỘC TÍNH CLASS & PHƯƠNG THỨC dọc theo `cls.__mro__`
    # -------------------------------------------------------------------------
    class_attributes: dict[str, Any] = {}
    class_attr_owners: dict[str, str] = {}
    methods: dict[str, str] = {}
    seen_members: set[str] = set()

    for base in cls.__mro__:
        if base is object and not include_dunder:
            continue

        for name, raw_value in base.__dict__.items():
            if name in seen_members:
                continue
            if not include_dunder and _is_dunder(name):
                continue

            # Bỏ qua descriptor nội bộ sinh ra bởi `__slots__` vì giá trị đã lấy ở phần instance
            if name in slot_names and isinstance(raw_value, types.MemberDescriptorType):
                seen_members.add(name)
                continue

            seen_members.add(name)

            method_info = _classify_method(raw_value)
            if method_info is not None:
                kind, func = method_info
                sig = _format_signature(func)
                methods[name] = f"{kind}{sig} [{base.__name__}]"
            else:
                class_attributes[name] = raw_value
                class_attr_owners[name] = base.__name__

    result: dict[str, Any] = {
        "class_name": cls.__name__,
        "mro": [c.__name__ for c in cls.__mro__],
        "instance_attributes": instance_attributes,
        "class_attributes": class_attributes,
        "methods": methods,
    }

    if display:
        _print_inspection_report(
            obj=obj,
            result=result,
            instance_storage=instance_storage,
            class_attr_owners=class_attr_owners,
        )

    return result


def _print_inspection_report(
    obj: object,
    result: dict[str, Any],
    instance_storage: dict[str, str],
    class_attr_owners: dict[str, str],
) -> None:
    """In kết quả phân tích của `inspect_object()` thành bảng rõ ràng trên terminal."""
    inst_attrs: dict[str, Any] = result["instance_attributes"]
    cls_attrs: dict[str, Any] = result["class_attributes"]
    methods: dict[str, str] = result["methods"]

    print(f"\n{'=' * 78}")
    print(f" INSPECT OBJECT : {obj!r}")
    print(f" Kiểu (Class)   : {result['class_name']}")
    print(f" Chuỗi MRO      : {' -> '.join(result['mro'])}")
    print(f"{'=' * 78}")

    print(f"\n1. Thuộc tính Instance ({len(inst_attrs)}):")
    if not inst_attrs:
        print("   (không có)")
    else:
        for name, value in inst_attrs.items():
            storage = instance_storage.get(name, "__dict__")
            shadow_note = "  <-- che khuất (shadow) class attribute" if name in cls_attrs else ""
            print(f"   - {name:<20} = {value!r}  [{storage}]{shadow_note}")

    print(f"\n2. Thuộc tính Class ({len(cls_attrs)}):")
    if not cls_attrs:
        print("   (không có)")
    else:
        for name, value in cls_attrs.items():
            owner = class_attr_owners.get(name, result["class_name"])
            if isinstance(value, property):
                try:
                    current_val = repr(getattr(obj, name))
                except Exception as err:  # noqa: BLE001
                    current_val = f"<lỗi khi đọc: {type(err).__name__}>"
                mode = "read/write" if value.fset is not None else "read-only"
                print(f"   - {name:<20} = @property ({mode}, giá trị={current_val})  [{owner}]")
            else:
                shadow_note = "  <-- đang bị instance che khuất" if name in inst_attrs else ""
                print(f"   - {name:<20} = {value!r}  [{owner}]{shadow_note}")

    print(f"\n3. Phương thức ({len(methods)}):")
    if not methods:
        print("   (không có)")
    else:
        for name, desc in methods.items():
            print(f"   - {name:<20} : {desc}")


# =============================================================================
# MINH HỌA & KIỂM THỬ
# =============================================================================
class Account:
    """Lớp tài khoản cơ sở để kiểm thử `inspect_object`."""

    bank_name: ClassVar[str] = "PyBank"
    interest_rate: ClassVar[float] = 0.05

    def __init__(self, owner: str, balance: float) -> None:
        self.owner: str = owner
        self.balance: float = float(balance)

    def deposit(self, amount: float) -> None:
        self.balance += amount

    @classmethod
    def from_string(cls, raw: str) -> Account:
        owner, balance_str = raw.split(":")
        return cls(owner.strip(), float(balance_str))

    @staticmethod
    def is_valid_amount(amount: float) -> bool:
        return amount > 0

    @property
    def is_vip(self) -> bool:
        return self.balance >= 1000.0

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.owner!r}, {self.balance!r})"


class SavingsAccount(Account):
    """Lớp con kiểm chứng duyệt MRO, kế thừa thuộc tính lớp và ghi đè phương thức."""

    min_balance: ClassVar[float] = 100.0

    def __init__(self, owner: str, balance: float, term_months: int) -> None:
        super().__init__(owner, balance)
        self.term_months: int = term_months

    def deposit(self, amount: float) -> None:
        """Ghi đè `Account.deposit`."""
        super().deposit(amount)

    def calculate_interest(self) -> float:
        return self.balance * self.interest_rate * (self.term_months / 12)


class SlottedPoint:
    """Lớp dùng `__slots__` (không có `__dict__`) để kiểm chứng hỗ trợ `__slots__`."""

    __slots__ = ("x", "y")
    dimensions: ClassVar[int] = 2

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def distance_to_origin(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5

    def __repr__(self) -> str:
        return f"SlottedPoint(x={self.x}, y={self.y})"


def run_tests() -> None:
    """Chạy các kịch bản kiểm thử cho `inspect_object()`."""
    # Trường hợp 1: Đối tượng lớp con có kế thừa, thuộc tính động và shadowing
    sa = SavingsAccount("Guido", 1500.0, term_months=12)
    sa.branch = "Ha Noi"  # type: ignore[attr-defined]  # Thuộc tính động mới
    sa.interest_rate = 0.08  # type: ignore[misc]  # Che khuất (shadow) Account.interest_rate

    info = inspect_object(sa)
    assert info["class_name"] == "SavingsAccount"
    assert info["mro"] == ["SavingsAccount", "Account", "object"]
    assert info["instance_attributes"] == {
        "owner": "Guido",
        "balance": 1500.0,
        "term_months": 12,
        "branch": "Ha Noi",
        "interest_rate": 0.08,
    }
    assert info["class_attributes"]["min_balance"] == 100.0
    assert info["class_attributes"]["bank_name"] == "PyBank"
    assert info["class_attributes"]["interest_rate"] == 0.05
    assert isinstance(info["class_attributes"]["is_vip"], property)
    assert set(info["methods"].keys()) == {
        "deposit",
        "calculate_interest",
        "from_string",
        "is_valid_amount",
    }
    # Đảm bảo `deposit` lấy từ lớp con `SavingsAccount` theo đúng MRO
    assert "[SavingsAccount]" in info["methods"]["deposit"]
    assert "classmethod" in info["methods"]["from_string"]
    assert "staticmethod" in info["methods"]["is_valid_amount"]

    # Trường hợp 2: Đối tượng của lớp dùng `__slots__` (không có `__dict__`)
    pt = SlottedPoint(3.0, 4.0)
    assert not hasattr(pt, "__dict__")
    pt_info = inspect_object(pt)
    assert pt_info["instance_attributes"] == {"x": 3.0, "y": 4.0}
    assert pt_info["class_attributes"] == {"dimensions": 2}
    assert "distance_to_origin" in pt_info["methods"]

    # Trường hợp 3: Tùy chọn `include_dunder=True` liệt kê thêm magic methods (`__init__`, `__repr__`, ...)
    dunder_info = inspect_object(pt, include_dunder=True, display=False)
    assert "__init__" in dunder_info["methods"]
    assert "__repr__" in dunder_info["methods"]

    print("\nTất cả kiểm thử cho `inspect_object()` đều đạt!")


if __name__ == "__main__":
    run_tests()
