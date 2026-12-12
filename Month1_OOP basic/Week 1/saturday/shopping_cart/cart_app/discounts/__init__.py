"""Tầng chính sách giảm giá (Discount Policies) áp dụng OCP, LSP và DIP."""

from __future__ import annotations

from .policies import (
    DiscountPolicy,
    FixedAmountDiscount,
    NoDiscount,
    PercentageDiscount,
)

__all__ = [
    "DiscountPolicy",
    "FixedAmountDiscount",
    "NoDiscount",
    "PercentageDiscount",
]
