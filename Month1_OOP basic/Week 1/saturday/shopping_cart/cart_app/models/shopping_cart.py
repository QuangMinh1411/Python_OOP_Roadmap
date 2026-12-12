"""Mô-đun định nghĩa `ShoppingCart` và bản ghi bất biến `OrderReceipt`."""

from __future__ import annotations

from dataclasses import dataclass

from ..discounts.policies import DiscountPolicy, NoDiscount
from ..utils.validators import (
    validate_non_empty_text,
    validate_non_negative_int,
    validate_positive_int,
    validate_rate,
    validate_sku,
)
from .cart_item import CartItem
from .product import Product


@dataclass(frozen=True)
class ReceiptLine:
    """Ảnh chụp bất biến của một dòng hàng tại thời điểm thanh toán."""

    sku: str
    product_name: str
    unit_price: float
    quantity: int
    line_total: float


@dataclass(frozen=True)
class OrderReceipt:
    """Ảnh chụp bất biến toàn bộ kết quả thanh toán để truyền sang tầng hiển thị/lưu trữ."""

    customer_name: str
    lines: tuple[ReceiptLine, ...]
    subtotal: float
    discount_code: str
    discount_amount: float
    tax_rate: float
    tax_amount: float
    total: float


class ShoppingCart:
    """Quản lý giỏ hàng của một khách hàng cụ thể.

    Thiết kế OOP (`OOP Design.md` & `Class.md`):
    - **Không dùng biến toàn cục:** Có thể tạo nhiều `ShoppingCart` độc lập cùng lúc.
    - **Composition (`*--`):** `ShoppingCart` sở hữu chặt chẽ vòng đời các `CartItem` trong `_items`.
    - **DIP & OCP:** Phụ thuộc vào giao diện `DiscountPolicy`, không hard-code chuỗi `if/elif`.
    - **SRP:** Chỉ phụ trách nghiệp vụ giỏ hàng & thanh toán; không chứa lệnh `print()`.
    """

    def __init__(
        self,
        customer_name: str,
        *,
        tax_rate: float = 0.08,
        discount_policy: DiscountPolicy | None = None,
    ) -> None:
        self.customer_name: str = validate_non_empty_text(customer_name, "Tên khách hàng")
        self.tax_rate: float = validate_rate(tax_rate, "Thuế suất VAT")
        self._items: dict[str, CartItem] = {}
        self._discount_policy: DiscountPolicy = NoDiscount()
        if discount_policy is not None:
            self.apply_discount(discount_policy)

    @property
    def items(self) -> tuple[CartItem, ...]:
        """Trả về tuple bất biến các dòng hàng để bảo vệ `_items` nội bộ."""
        return tuple(self._items.values())

    @property
    def discount_policy(self) -> DiscountPolicy:
        """Chính sách giảm giá đang được áp dụng."""
        return self._discount_policy

    @property
    def is_empty(self) -> bool:
        return not self._items

    @property
    def total_quantity(self) -> int:
        return sum(item.quantity for item in self._items.values())

    @property
    def subtotal(self) -> float:
        return sum(item.subtotal for item in self._items.values())

    @property
    def discount_amount(self) -> float:
        return self._discount_policy.calculate_discount(self.subtotal)

    @property
    def tax_amount(self) -> float:
        taxable_amount = self.subtotal - self.discount_amount
        return taxable_amount * self.tax_rate

    @property
    def total(self) -> float:
        return (self.subtotal - self.discount_amount) + self.tax_amount

    def add_item(self, product: Product, quantity: int = 1) -> CartItem:
        """Thêm sản phẩm vào giỏ; nếu SKU đã tồn tại thì cộng dồn số lượng."""
        if not isinstance(product, Product):
            raise TypeError("`product` phải là một thể hiện của lớp Product.")
        valid_qty = validate_positive_int(quantity, "Số lượng")

        existing = self._items.get(product.sku)
        if existing is not None:
            existing.increase(valid_qty)
            return existing

        item = CartItem(product=product, quantity=valid_qty)
        self._items[product.sku] = item
        return item

    def update_quantity(self, sku: str, new_quantity: int) -> None:
        """Cập nhật số lượng sản phẩm theo SKU; truyền `0` để xóa khỏi giỏ."""
        normalized_sku = validate_sku(sku)
        valid_qty = validate_non_negative_int(new_quantity, "Số lượng mới")

        if normalized_sku not in self._items:
            raise LookupError(f"Sản phẩm '{normalized_sku}' không có trong giỏ hàng.")

        if valid_qty == 0:
            del self._items[normalized_sku]
            return

        self._items[normalized_sku].set_quantity(valid_qty)

    def remove_item(self, sku: str) -> CartItem:
        """Xóa và trả về `CartItem` theo mã SKU."""
        normalized_sku = validate_sku(sku)
        if normalized_sku not in self._items:
            raise LookupError(f"Sản phẩm '{normalized_sku}' không có trong giỏ hàng.")
        return self._items.pop(normalized_sku)

    def apply_discount(self, policy: DiscountPolicy) -> None:
        """Gắn một chính sách giảm giá tuân thủ giao diện `DiscountPolicy`."""
        if not isinstance(policy, DiscountPolicy):
            raise TypeError("`policy` phải kế thừa từ DiscountPolicy.")
        self._discount_policy = policy

    def clear_discount(self) -> None:
        """Gỡ mã giảm giá hiện tại về mặc định `NoDiscount`."""
        self._discount_policy = NoDiscount()

    def clear(self) -> None:
        """Xóa toàn bộ mặt hàng trong giỏ."""
        self._items.clear()

    def checkout(self) -> OrderReceipt:
        """Xác nhận thanh toán nguyên tử: kiểm tra tồn kho, trừ kho, xuất `OrderReceipt` và dọn giỏ."""
        if self.is_empty:
            raise ValueError("Giỏ hàng đang trống, không thể thanh toán.")

        # Kiểm tra toàn bộ tồn kho trước khi trừ để tránh trừ dở dang nếu một mặt hàng hết kho
        for item in self._items.values():
            if not item.product.has_stock(item.quantity):
                raise ValueError(
                    f"Sản phẩm '{item.product.sku}' không đủ tồn kho "
                    f"(yêu cầu {item.quantity}, còn {item.product.stock})."
                )

        receipt = OrderReceipt(
            customer_name=self.customer_name,
            lines=tuple(
                ReceiptLine(
                    sku=item.product.sku,
                    product_name=item.product.name,
                    unit_price=item.product.unit_price,
                    quantity=item.quantity,
                    line_total=item.subtotal,
                )
                for item in self._items.values()
            ),
            subtotal=self.subtotal,
            discount_code=self._discount_policy.code,
            discount_amount=self.discount_amount,
            tax_rate=self.tax_rate,
            tax_amount=self.tax_amount,
            total=self.total,
        )

        for item in self._items.values():
            item.product.reserve(item.quantity)

        self.clear()
        self.clear_discount()
        return receipt

    def __len__(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(customer_name={self.customer_name!r}, "
            f"lines={len(self._items)}, total={self.total:,.0f})"
        )
