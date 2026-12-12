"""Package `cart_app`: Phiên bản OOP sau khi refactor từ `procedural_cart.py`."""

from __future__ import annotations

from .discounts import (
    DiscountPolicy,
    FixedAmountDiscount,
    NoDiscount,
    PercentageDiscount,
)
from .models import CartItem, OrderReceipt, Product, ReceiptLine, ShoppingCart
from .rendering import ReceiptRenderer

__all__ = [
    "CartItem",
    "DiscountPolicy",
    "FixedAmountDiscount",
    "NoDiscount",
    "OrderReceipt",
    "PercentageDiscount",
    "Product",
    "ReceiptLine",
    "ReceiptRenderer",
    "ShoppingCart",
]
