"""Mô-đun định nghĩa thực thể `InventoryItem` đại diện cho một mặt hàng trong kho."""

from __future__ import annotations

from ..utils.validators import (
    validate_non_empty_text,
    validate_non_negative_float,
    validate_non_negative_int,
    validate_positive_int,
    validate_sku,
)


class InventoryItem:
    """Đại diện cho một mặt hàng tồn kho với mã SKU, đơn giá, tồn kho và ngưỡng cảnh báo.

    Đóng gói thuộc tính `_sku` và `_quantity` theo quy ước `_non_public` (`Class.md` - Mục 2.5):
    số lượng tồn kho chỉ thay đổi thông qua `stock_in()` và `stock_out()` để đảm bảo không bao giờ âm.
    """

    def __init__(
        self,
        sku: str,
        name: str,
        unit_price: float,
        quantity: int = 0,
        *,
        min_stock: int = 0,
        unit: str = "cái",
    ) -> None:
        self._sku: str = validate_sku(sku)
        self.name: str = validate_non_empty_text(name, "Tên mặt hàng")
        self.unit_price: float = validate_non_negative_float(unit_price, "Đơn giá")
        self._quantity: int = validate_non_negative_int(quantity, "Số lượng tồn ban đầu")
        self.min_stock: int = validate_non_negative_int(min_stock, "Ngưỡng tồn tối thiểu")
        self.unit: str = validate_non_empty_text(unit, "Đơn vị tính")

    @property
    def sku(self) -> str:
        return self._sku

    @property
    def quantity(self) -> int:
        return self._quantity

    @property
    def total_value(self) -> float:
        """Tổng giá trị tồn kho của mặt hàng (`unit_price * quantity`)."""
        return self.unit_price * self._quantity

    @property
    def is_low_stock(self) -> bool:
        """Trả về `True` nếu tồn kho hiện tại nhỏ hơn hoặc bằng ngưỡng tối thiểu `min_stock`."""
        return self._quantity <= self.min_stock

    def stock_in(self, amount: int) -> int:
        """Nhập thêm `amount` đơn vị vào kho và trả về số lượng tồn mới."""
        valid_amount = validate_positive_int(amount, "Số lượng nhập kho")
        self._quantity += valid_amount
        return self._quantity

    def stock_out(self, amount: int) -> int:
        """Xuất `amount` đơn vị khỏi kho và trả về số lượng tồn mới.

        Raises:
            ValueError: Nếu `amount <= 0` hoặc vượt quá tồn kho hiện tại.
        """
        valid_amount = validate_positive_int(amount, "Số lượng xuất kho")
        if valid_amount > self._quantity:
            raise ValueError(
                f"Không đủ tồn kho cho '{self._sku}' "
                f"(yêu cầu xuất {valid_amount}, hiện còn {self._quantity} {self.unit})."
            )
        self._quantity -= valid_amount
        return self._quantity

    def update(
        self,
        *,
        name: str | None = None,
        unit_price: float | None = None,
        min_stock: int | None = None,
        unit: str | None = None,
    ) -> None:
        """Cập nhật nguyên tử các thông tin mô tả của mặt hàng (kiểm tra hết trước khi ghi)."""
        new_name = (
            validate_non_empty_text(name, "Tên mặt hàng") if name is not None else self.name
        )
        new_price = (
            validate_non_negative_float(unit_price, "Đơn giá")
            if unit_price is not None
            else self.unit_price
        )
        new_min_stock = (
            validate_non_negative_int(min_stock, "Ngưỡng tồn tối thiểu")
            if min_stock is not None
            else self.min_stock
        )
        new_unit = (
            validate_non_empty_text(unit, "Đơn vị tính") if unit is not None else self.unit
        )

        self.name = new_name
        self.unit_price = new_price
        self.min_stock = new_min_stock
        self.unit = new_unit

    def __str__(self) -> str:
        low_tag = " [SẮP HẾT]" if self.is_low_stock else ""
        return (
            f"{self._sku} | {self.name} | Tồn: {self._quantity} {self.unit} "
            f"(Tối thiểu: {self.min_stock}) | Giá: {self.unit_price:,.0f} VND{low_tag}"
        )

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self._sku!r}, name={self.name!r}, "
            f"unit_price={self.unit_price!r}, quantity={self._quantity}, "
            f"min_stock={self.min_stock}, unit={self.unit!r})"
        )
