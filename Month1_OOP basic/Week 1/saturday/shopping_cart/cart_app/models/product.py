"""Mô-đun định nghĩa thực thể `Product` trong danh mục cửa hàng."""

from __future__ import annotations

from ..utils.validators import (
    validate_non_empty_text,
    validate_non_negative_float,
    validate_non_negative_int,
    validate_positive_int,
    validate_sku,
)


class Product:
    """Đại diện cho một sản phẩm độc lập trong cửa hàng.

    Tồn kho `_stock` được đóng gói theo quy ước `_non_public` (`Class.md` - Mục 2.5)
    và chỉ thay đổi qua các phương thức nghiệp vụ `reserve()` / `restock()`.
    """

    def __init__(self, sku: str, name: str, unit_price: float, stock: int) -> None:
        self.sku: str = validate_sku(sku)
        self.name: str = validate_non_empty_text(name, "Tên sản phẩm")
        self.unit_price: float = validate_non_negative_float(unit_price, "Đơn giá")
        self._stock: int = validate_non_negative_int(stock, "Tồn kho")

    @property
    def stock(self) -> int:
        """Số lượng tồn kho hiện tại (chỉ đọc từ bên ngoài)."""
        return self._stock

    def has_stock(self, quantity: int) -> bool:
        """Kiểm tra tồn kho có đáp ứng được `quantity` hay không."""
        valid_qty = validate_positive_int(quantity, "Số lượng")
        return valid_qty <= self._stock

    def reserve(self, quantity: int) -> None:
        """Trừ tồn kho khi xác nhận thanh toán."""
        valid_qty = validate_positive_int(quantity, "Số lượng xuất kho")
        if valid_qty > self._stock:
            raise ValueError(
                f"Sản phẩm '{self.sku}' không đủ tồn kho (yêu cầu {valid_qty}, còn {self._stock})."
            )
        self._stock -= valid_qty

    def restock(self, quantity: int) -> None:
        """Nhập thêm hàng vào tồn kho."""
        valid_qty = validate_positive_int(quantity, "Số lượng nhập kho")
        self._stock += valid_qty

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self.sku!r}, name={self.name!r}, "
            f"unit_price={self.unit_price!r}, stock={self._stock!r})"
        )
