"""Bài thực hành Week 2 - Wednesday: Lớp `Product` kiểm soát `price` và `discount_rate` bằng `@property`.

Tham chiếu `metaclasses_and_attributes.md` (Chương 6 - Item 44):
- Dùng `@property` kèm setter cho `price` (>= 0) và `discount_rate` (trong đoạn [0.0, 1.0])
  để đảm bảo `final_price` (giá sau giảm) không bao giờ âm.
"""

from __future__ import annotations


def _to_valid_float(value: float, field_name: str) -> float:
    """Chuyển đổi và kiểm tra giá trị đầu vào là số thực hợp lệ (không nhận `bool`)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"{field_name} phải là kiểu số (int/float), nhận được: {type(value).__name__}"
        )
    return float(value)


class Product:
    """Sản phẩm với giá niêm yết `price`, tỷ lệ giảm `discount_rate` (0.0–1.0) và `final_price`."""

    def __init__(self, name: str, price: float, discount_rate: float = 0.0) -> None:
        if not name.strip():
            raise ValueError("Tên sản phẩm không được để trống.")
        self.name: str = name.strip()
        self.price = price
        self.discount_rate = discount_rate

    @property
    def price(self) -> float:
        """Giá gốc của sản phẩm (>= 0)."""
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        numeric = _to_valid_float(value, "price")
        if numeric < 0.0:
            raise ValueError(f"Giá sản phẩm không được âm, nhận được: {value!r}")
        self._price = numeric

    @property
    def discount_rate(self) -> float:
        """Tỷ lệ giảm giá dạng thập phân trong khoảng [0.0, 1.0] (ví dụ 0.2 = giảm 20%)."""
        return self._discount_rate

    @discount_rate.setter
    def discount_rate(self, value: float) -> None:
        numeric = _to_valid_float(value, "discount_rate")
        if not (0.0 <= numeric <= 1.0):
            raise ValueError(
                f"Tỷ lệ giảm giá phải nằm trong khoảng [0.0, 1.0], nhận được: {value!r}"
            )
        self._discount_rate = numeric

    @property
    def final_price(self) -> float:
        """Giá sau khi đã áp dụng giảm giá (chỉ đọc, luôn >= 0)."""
        return max(0.0, self._price * (1.0 - self._discount_rate))

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(name={self.name!r}, "
            f"price={self._price!r}, discount_rate={self._discount_rate!r})"
        )


if __name__ == "__main__":
    # 1. Khởi tạo sản phẩm hợp lệ và xem giá sau giảm
    laptop = Product("Laptop ThinkPad", price=25_000_000, discount_rate=0.15)
    print(f"Khởi tạo: {laptop}")
    print(f"  Giá sau giảm (15%): {laptop.final_price:,.0f} VND")

    # 2. Giảm giá tối đa 100% (discount_rate = 1.0) -> giá sau giảm = 0, không âm
    laptop.discount_rate = 1.0
    print(f"\nGiảm 100% -> final_price = {laptop.final_price:,.0f} VND")

    # 3. Cập nhật lại giá và tỷ lệ giảm hợp lệ
    laptop.price = 20_000_000
    laptop.discount_rate = 0.25
    print(f"Cập nhật (20M, giảm 25%) -> final_price = {laptop.final_price:,.0f} VND")

    # 4. Thử gán giá âm hoặc tỷ lệ giảm vượt ngưỡng -> bị từ chối bằng ValueError
    for label, action in (
        ("price = -100", lambda: setattr(laptop, "price", -100)),
        ("discount_rate = -0.1", lambda: setattr(laptop, "discount_rate", -0.1)),
        ("discount_rate = 1.2 (> 100%)", lambda: setattr(laptop, "discount_rate", 1.2)),
    ):
        try:
            action()
        except ValueError as exc:
            print(f"\nThử gán `{label}` -> ValueError: {exc}")
