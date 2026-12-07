"""Bài 1 (Mục 9 - Class.md): Cơ bản - Khởi tạo & Type hints.

Yêu cầu:
- Tạo lớp `Rectangle` có phương thức `__init__(self, width: float, height: float) -> None`.
- Cài đặt phương thức `area() -> float` và `perimeter() -> float`.
- Đảm bảo chú thích kiểu (Type hints) đầy đủ để vượt qua kiểm tra `mypy`.
"""

from __future__ import annotations

import math


class Rectangle:
    """Đại diện cho một hình chữ nhật với chiều rộng và chiều cao."""

    def __init__(self, width: float, height: float) -> None:
        """Khởi tạo hình chữ nhật.

        Args:
            width: Chiều rộng (> 0).
            height: Chiều cao (> 0).

        Raises:
            ValueError: Nếu chiều rộng hoặc chiều cao <= 0.
        """
        if width <= 0 or height <= 0:
            raise ValueError("Chiều rộng và chiều cao phải lớn hơn 0.")
        self.width: float = float(width)
        self.height: float = float(height)

    def area(self) -> float:
        """Tính diện tích hình chữ nhật (width * height)."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Tính chu vi hình chữ nhật (2 * (width + height))."""
        return 2.0 * (self.width + self.height)

    def __repr__(self) -> str:
        return f"Rectangle(width={self.width}, height={self.height})"


if __name__ == "__main__":
    rect = Rectangle(5.0, 3.0)
    print("Hình chữ nhật:", rect)
    print(f"Diện tích: {rect.area()}")
    print(f"Chu vi: {rect.perimeter()}")

    assert math.isclose(rect.area(), 15.0)
    assert math.isclose(rect.perimeter(), 16.0)

    # Kiểm tra ngoại lệ khi kích thước không hợp lệ
    for invalid_dims in [(0.0, 5.0), (4.0, -2.0)]:
        try:
            Rectangle(*invalid_dims)
            raise AssertionError(f"Mong đợi ValueError với kích thước {invalid_dims}")
        except ValueError as err:
            print(f"[OK] Kích thước {invalid_dims} -> ValueError: {err}")

    print("\nBài 1: Tất cả kiểm thử đều đạt!")
