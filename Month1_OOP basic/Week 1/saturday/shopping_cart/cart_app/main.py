"""SAU KHI REFACTOR (After): Điểm vào chạy kịch bản mua sắm với kiến trúc OOP `cart_app`.

Cách chạy:
- Chạy trực tiếp:
    python cart_app/main.py
- Chạy theo dạng module (từ thư mục `shopping_cart/`):
    python -m cart_app.main
"""

from __future__ import annotations

import sys
from pathlib import Path

# Hỗ trợ chạy trực tiếp `python cart_app/main.py` bên cạnh `python -m cart_app.main`
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cart_app.discounts import FixedAmountDiscount, PercentageDiscount
from cart_app.models import Product, ShoppingCart
from cart_app.rendering import ReceiptRenderer


def main() -> None:
    """Chạy kịch bản tương đương `procedural_cart.py` và minh họa nhiều giỏ hàng độc lập."""
    # 1. Danh mục sản phẩm tồn tại độc lập với giỏ hàng (Aggregation)
    keyboard = Product("KB-001", "Bàn phím cơ Keychron K2", 1_850_000.0, stock=5)
    mouse = Product("MS-002", "Chuột Logitech MX Master 3S", 2_200_000.0, stock=3)
    mousepad = Product("PD-003", "Lót chuột cỡ lớn", 180_000.0, stock=10)
    catalog = (keyboard, mouse, mousepad)

    renderer = ReceiptRenderer()

    # 2. Giỏ hàng 1: Chạy cùng kịch bản với `procedural_cart.py` để đối chiếu kết quả
    cart_quang = ShoppingCart("Nguyễn Minh Quang", tax_rate=0.08)
    cart_quang.add_item(keyboard, 1)
    cart_quang.add_item(mouse, 1)
    cart_quang.add_item(mousepad, 2)
    cart_quang.update_quantity("PD-003", 3)
    cart_quang.apply_discount(PercentageDiscount("SAVE10", rate=0.10, max_discount=500_000.0))

    receipt_quang = cart_quang.checkout()
    print(renderer.render(receipt_quang))

    # 3. Giỏ hàng 2: Minh họa khả năng tạo nhiều giỏ độc lập và thay thế DiscountPolicy (LSP/OCP)
    cart_lan_anh = ShoppingCart("Trần Lan Anh", tax_rate=0.08)
    cart_lan_anh.add_item(keyboard, 1)
    cart_lan_anh.apply_discount(
        FixedAmountDiscount("FLAT200K", amount=200_000.0, min_subtotal=1_000_000.0)
    )

    receipt_lan_anh = cart_lan_anh.checkout()
    print("\n" + renderer.render(receipt_lan_anh))

    print("\nTồn kho còn lại sau thanh toán:")
    for product in catalog:
        print(f"  - {product.sku}: {product.stock} sản phẩm")


if __name__ == "__main__":
    main()
