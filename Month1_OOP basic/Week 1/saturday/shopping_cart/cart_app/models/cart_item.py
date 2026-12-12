"""Mô-đun định nghĩa `CartItem` — một dòng hàng bên trong `ShoppingCart`."""

from __future__ import annotations

from ..utils.validators import validate_positive_int
from .product import Product


class CartItem:
    """Đại diện cho một mục hàng (sản phẩm + số lượng) trong giỏ hàng.

    Quan hệ với `Product` là **Tụ hợp (Aggregation)**: `CartItem` tham chiếu đến `Product`,
    nhưng `Product` vẫn tồn tại độc lập trong cửa hàng khi `CartItem` bị xóa khỏi giỏ.
    """

    def __init__(self, product: Product, quantity: int = 1) -> None:
        if not isinstance(product, Product):
            raise TypeError("`product` phải là một thể hiện của lớp Product.")
        self.product: Product = product
        self._quantity: int = 0
        self.set_quantity(quantity)

    @property
    def quantity(self) -> int:
        """Số lượng sản phẩm trong dòng hàng hiện tại."""
        return self._quantity

    @property
    def subtotal(self) -> float:
        """Thành tiền của dòng hàng (`unit_price * quantity`)."""
        return self.product.unit_price * self._quantity

    def increase(self, amount: int) -> None:
        """Tăng số lượng thêm `amount`, kiểm tra giới hạn tồn kho của sản phẩm."""
        valid_amount = validate_positive_int(amount, "Số lượng tăng thêm")
        self.set_quantity(self._quantity + valid_amount)

    def set_quantity(self, new_quantity: int) -> None:
        """Cập nhật số lượng mới (phải > 0 và không vượt quá tồn kho hiện có)."""
        valid_qty = validate_positive_int(new_quantity, "Số lượng")
        if not self.product.has_stock(valid_qty):
            raise ValueError(
                f"Vượt quá tồn kho cho '{self.product.sku}' (còn {self.product.stock})."
            )
        self._quantity = valid_qty

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(sku={self.product.sku!r}, "
            f"quantity={self._quantity}, subtotal={self.subtotal!r})"
        )
