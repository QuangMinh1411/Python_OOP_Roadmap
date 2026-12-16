"""Bài thực hành Week 2 - Thursday: Lớp `ShoppingCart` bảo vệ danh sách `items` bằng bản sao bất biến.

Tham chiếu:
- `Class.md` (Chương 2 - Mục 2.5): Bảo vệ trạng thái nội bộ bằng thuộc tính `_items` và
  kiểm soát truy cập theo triết lý đóng gói của Python.
- `when_to_use_object_oriented_programming.md` (Chương 5 - Mục 5.2 & 5.4):
  - Dùng `@property` chỉ đọc `items` trả về `tuple` (bản sao bất biến của `_items`) để bên
    ngoài đọc/duyệt được như bình thường nhưng không thể tự ý thêm, xóa hay ghi đè phần tử.
  - Kết hợp `CartItem` bất biến (`@dataclass(frozen=True)`) để ngăn cả việc sửa ngầm thuộc
    tính bên trong từng phần tử của bản sao trả về.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass


def _validate_positive_int(value: object, field_name: str) -> int:
    """Kiểm tra số nguyên dương (> 0), loại trừ kiểu `bool`."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(
            f"{field_name} phải là số nguyên (int), nhận được: {type(value).__name__}"
        )
    if value <= 0:
        raise ValueError(f"{field_name} phải lớn hơn 0, nhận được: {value!r}")
    return value


def _validate_non_negative_number(value: object, field_name: str) -> float:
    """Kiểm tra số thực không âm (>= 0), loại trừ kiểu `bool`."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"{field_name} phải là kiểu số (int/float), nhận được: {type(value).__name__}"
        )
    numeric = float(value)
    if numeric < 0.0:
        raise ValueError(f"{field_name} không được âm, nhận được: {value!r}")
    return numeric


@dataclass(frozen=True)
class CartItem:
    """Mặt hàng bất biến trong giỏ hàng (không thể sửa trực tiếp sau khi tạo)."""

    name: str
    unit_price: float
    quantity: int = 1

    def __post_init__(self) -> None:
        if not isinstance(self.name, str):
            raise TypeError(
                f"name phải là chuỗi (str), nhận được: {type(self.name).__name__}"
            )
        cleaned_name = self.name.strip()
        if not cleaned_name:
            raise ValueError("Tên mặt hàng không được để trống.")
        valid_price = _validate_non_negative_number(self.unit_price, "unit_price")
        valid_qty = _validate_positive_int(self.quantity, "quantity")

        object.__setattr__(self, "name", cleaned_name)
        object.__setattr__(self, "unit_price", valid_price)
        object.__setattr__(self, "quantity", valid_qty)

    @property
    def subtotal(self) -> float:
        """Thành tiền của mặt hàng (`unit_price * quantity`)."""
        return self.unit_price * self.quantity


class ShoppingCart:
    """Giỏ hàng đóng gói danh sách `_items`, chỉ cho phép đọc bản sao `tuple` qua `items`."""

    def __init__(self, items: Iterable[CartItem] = ()) -> None:
        # Khởi tạo list mới để tách biệt hoàn toàn với danh sách truyền vào từ bên ngoài.
        self._items: list[CartItem] = []
        for item in items:
            if not isinstance(item, CartItem):
                raise TypeError(
                    f"Mỗi phần tử phải là CartItem, nhận được: {type(item).__name__}"
                )
            self._merge_or_append(item)

    @property
    def items(self) -> tuple[CartItem, ...]:
        """Trả về bản sao dạng `tuple` của danh sách mặt hàng (chỉ đọc, bất biến)."""
        return tuple(self._items)

    @property
    def total_quantity(self) -> int:
        """Tổng số lượng sản phẩm trong giỏ (chỉ đọc)."""
        return sum(item.quantity for item in self._items)

    @property
    def total_price(self) -> float:
        """Tổng tiền toàn bộ giỏ hàng (chỉ đọc)."""
        return sum(item.subtotal for item in self._items)

    def _merge_or_append(self, new_item: CartItem) -> None:
        for index, existing in enumerate(self._items):
            if existing.name == new_item.name and existing.unit_price == new_item.unit_price:
                self._items[index] = CartItem(
                    name=existing.name,
                    unit_price=existing.unit_price,
                    quantity=existing.quantity + new_item.quantity,
                )
                return
        self._items.append(new_item)

    def add_item(self, name: str, unit_price: float, quantity: int = 1) -> None:
        """Thêm mặt hàng hợp lệ vào giỏ (gộp số lượng nếu trùng tên và đơn giá)."""
        self._merge_or_append(CartItem(name=name, unit_price=unit_price, quantity=quantity))

    def remove_item(self, name: str, quantity: int | None = None) -> None:
        """Xóa mặt hàng hoặc giảm số lượng theo tên.

        Nếu `quantity` là `None`, xóa toàn bộ dòng hàng đầu tiên khớp tên.
        Nếu `quantity` được truyền vào, giảm bớt đúng số lượng đó (xóa dòng hàng nếu về 0).
        """
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Tên mặt hàng cần xóa không hợp lệ.")
        target_name = name.strip()

        for index, existing in enumerate(self._items):
            if existing.name != target_name:
                continue
            if quantity is None:
                del self._items[index]
                return
            remove_qty = _validate_positive_int(quantity, "quantity")
            if remove_qty > existing.quantity:
                raise ValueError(
                    f"Không thể xóa {remove_qty} '{target_name}' vì trong giỏ chỉ có {existing.quantity}."
                )
            remaining = existing.quantity - remove_qty
            if remaining == 0:
                del self._items[index]
            else:
                self._items[index] = CartItem(
                    name=existing.name,
                    unit_price=existing.unit_price,
                    quantity=remaining,
                )
            return

        raise ValueError(f"Không tìm thấy mặt hàng {target_name!r} trong giỏ hàng.")

    def clear(self) -> None:
        """Làm trống toàn bộ giỏ hàng."""
        self._items.clear()

    def __len__(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(items={self.items!r})"


if __name__ == "__main__":
    # 1. Truyền danh sách ban đầu từ ngoài -> sửa danh sách gốc không ảnh hưởng tới giỏ hàng
    initial_items = [CartItem("Bút bi", 5_000, 2)]
    cart = ShoppingCart(initial_items)
    initial_items.append(CartItem("Mặt hàng giả", 1_000, 99))
    assert len(cart) == 1
    assert cart.total_quantity == 2

    # 2. Thêm và gộp mặt hàng qua phương thức công khai
    cart.add_item("Sổ tay", 25_000, 1)
    cart.add_item("Bút bi", 5_000, 3)
    assert len(cart) == 2
    assert cart.total_quantity == 6
    assert cart.total_price == 50_000.0

    # 3. `cart.items` trả về tuple (bản sao bất biến) -> bên ngoài không thể tự ý sửa
    snapshot = cart.items
    assert isinstance(snapshot, tuple)

    try:
        snapshot.append(CartItem("Hack", 0, 1))  # type: ignore[attr-defined]
        raise AssertionError("tuple không được phép có .append()")
    except AttributeError as exc:
        print(f"Thử gọi cart.items.append(...) -> AttributeError: {exc}")

    try:
        snapshot[0] = CartItem("Hack", 0, 1)  # type: ignore[index]
        raise AssertionError("tuple không được phép gán phần tử theo chỉ số")
    except TypeError as exc:
        print(f"Thử gán cart.items[0] = ... -> TypeError: {exc}")

    try:
        snapshot[0].quantity = 999  # type: ignore[misc]
        raise AssertionError("CartItem bất biến không được phép sửa quantity")
    except AttributeError as exc:
        print(f"Thử sửa cart.items[0].quantity = 999 -> AttributeError: {exc}")

    try:
        cart.items = ()  # type: ignore[misc]
        raise AssertionError("Không được phép gán đè property chỉ đọc cart.items")
    except AttributeError as exc:
        print(f"Thử gán cart.items = () -> AttributeError: {exc}")

    # Ngay cả khi ép sang list bên ngoài rồi sửa, giỏ hàng nội bộ vẫn nguyên vẹn
    external_copy = list(cart.items)
    external_copy.clear()
    assert len(cart.items) == 2
    assert cart.total_price == 50_000.0

    # 4. Giảm số lượng và xóa mặt hàng hợp lệ
    cart.remove_item("Bút bi", quantity=2)
    assert cart.total_quantity == 4
    assert cart.total_price == 40_000.0

    cart.remove_item("Sổ tay")
    assert len(cart) == 1
    assert cart.total_price == 15_000.0

    print(f"\nTất cả kiểm tra cho {cart!r} đều đạt!")
