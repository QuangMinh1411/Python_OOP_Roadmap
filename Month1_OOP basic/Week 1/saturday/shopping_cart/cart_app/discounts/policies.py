"""Định nghĩa giao diện trừu tượng `DiscountPolicy` và các chính sách giảm giá cụ thể.

Áp dụng SOLID (`OOP Design.md` - Mục 1.6):
- **ISP & DIP:** `ShoppingCart` chỉ phụ thuộc vào giao diện nhỏ gọn `DiscountPolicy`.
- **OCP:** Thêm chương trình khuyến mãi mới bằng cách tạo lớp con mới mà không sửa `ShoppingCart`.
- **LSP:** Mọi chính sách con đều có thể thay thế cho `DiscountPolicy` mà không làm hỏng hành vi tính tiền.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from ..utils.validators import (
    validate_non_empty_text,
    validate_non_negative_float,
    validate_rate,
)


class DiscountPolicy(ABC):
    """Giao diện trừu tượng cho mọi chính sách giảm giá trên giỏ hàng."""

    @property
    @abstractmethod
    def code(self) -> str:
        """Mã định danh chương trình giảm giá (chuỗi rỗng nếu không áp mã)."""

    @property
    @abstractmethod
    def description(self) -> str:
        """Mô tả ngắn gọn chính sách giảm giá."""

    @abstractmethod
    def calculate_discount(self, subtotal: float) -> float:
        """Tính số tiền được giảm ứng với `subtotal` (luôn nằm trong `[0.0, subtotal]`)."""


class NoDiscount(DiscountPolicy):
    """Chính sách mặc định: không giảm giá (Null Object Pattern)."""

    @property
    def code(self) -> str:
        return ""

    @property
    def description(self) -> str:
        return "Không áp dụng giảm giá"

    def calculate_discount(self, subtotal: float) -> float:
        validate_non_negative_float(subtotal, "Tạm tính")
        return 0.0


class PercentageDiscount(DiscountPolicy):
    """Giảm giá theo tỷ lệ phần trăm, tùy chọn mức giảm tối đa và đơn tối thiểu."""

    def __init__(
        self,
        code: str,
        rate: float,
        *,
        max_discount: float | None = None,
        min_subtotal: float = 0.0,
    ) -> None:
        self._code: str = validate_non_empty_text(code, "Mã giảm giá").upper()
        self._rate: float = validate_rate(rate, "Tỷ lệ giảm giá")
        self._max_discount: float | None = (
            validate_non_negative_float(max_discount, "Mức giảm tối đa")
            if max_discount is not None
            else None
        )
        self._min_subtotal: float = validate_non_negative_float(min_subtotal, "Đơn tối thiểu")

    @property
    def code(self) -> str:
        return self._code

    @property
    def description(self) -> str:
        pct = self._rate * 100
        if self._max_discount is not None:
            return f"Giảm {pct:.0f}% (tối đa {self._max_discount:,.0f} VND)"
        return f"Giảm {pct:.0f}%"

    def calculate_discount(self, subtotal: float) -> float:
        valid_subtotal = validate_non_negative_float(subtotal, "Tạm tính")
        if valid_subtotal < self._min_subtotal:
            return 0.0
        raw_discount = valid_subtotal * self._rate
        if self._max_discount is not None:
            raw_discount = min(raw_discount, self._max_discount)
        return min(raw_discount, valid_subtotal)


class FixedAmountDiscount(DiscountPolicy):
    """Giảm trực tiếp một số tiền cố định khi đơn hàng đạt ngưỡng tối thiểu."""

    def __init__(self, code: str, amount: float, *, min_subtotal: float = 0.0) -> None:
        self._code: str = validate_non_empty_text(code, "Mã giảm giá").upper()
        self._amount: float = validate_non_negative_float(amount, "Số tiền giảm")
        self._min_subtotal: float = validate_non_negative_float(min_subtotal, "Đơn tối thiểu")

    @property
    def code(self) -> str:
        return self._code

    @property
    def description(self) -> str:
        if self._min_subtotal > 0:
            return f"Giảm {self._amount:,.0f} VND cho đơn từ {self._min_subtotal:,.0f} VND"
        return f"Giảm trực tiếp {self._amount:,.0f} VND"

    def calculate_discount(self, subtotal: float) -> float:
        valid_subtotal = validate_non_negative_float(subtotal, "Tạm tính")
        if valid_subtotal < self._min_subtotal:
            return 0.0
        return min(self._amount, valid_subtotal)
