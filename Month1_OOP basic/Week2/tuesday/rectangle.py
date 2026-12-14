"""Bài thực hành Week 2 - Tuesday: Lớp `Rectangle` với `@property` chỉ đọc.

Tham chiếu `when_to_use_object_oriented_programming.md` (Chương 5):
- Mục 5.2 & 5.2.2: Dùng `@property` (và setter khi cần kiểm tra hợp lệ) để giữ giao diện
  truy cập thuộc tính tự nhiên theo phong cách Pythonic.
- Mục 5.4: Tính toán lười (Lazy computation) cho các thuộc tính dẫn xuất (`area`,
  `perimeter`, `diagonal`) dưới dạng `@property` chỉ đọc (không định nghĩa setter).
"""

from __future__ import annotations

import math


class Rectangle:
    """Hình chữ nhật với kích thước `width`, `height` và các thuộc tính tính toán chỉ đọc."""

    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        """Chiều rộng hình chữ nhật (lớn hơn 0)."""
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        if value <= 0:
            raise ValueError(f"Chiều rộng phải lớn hơn 0, nhận được: {value!r}")
        self._width = float(value)

    @property
    def height(self) -> float:
        """Chiều cao hình chữ nhật (lớn hơn 0)."""
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        if value <= 0:
            raise ValueError(f"Chiều cao phải lớn hơn 0, nhận được: {value!r}")
        self._height = float(value)

    @property
    def area(self) -> float:
        """Diện tích hình chữ nhật (chỉ đọc)."""
        return self._width * self._height

    @property
    def perimeter(self) -> float:
        """Chu vi hình chữ nhật (chỉ đọc)."""
        return 2.0 * (self._width + self._height)

    @property
    def diagonal(self) -> float:
        """Độ dài đường chéo hình chữ nhật (chỉ đọc)."""
        return math.hypot(self._width, self._height)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(width={self._width!r}, height={self._height!r})"


if __name__ == "__main__":
    # 1. Khởi tạo và đọc các @property chỉ đọc
    rect = Rectangle(3, 4)
    print(f"Khởi tạo: {rect}")
    print(f"  area      = {rect.area}")
    print(f"  perimeter = {rect.perimeter}")
    print(f"  diagonal  = {rect.diagonal}")

    # 2. Cập nhật kích thước -> các @property tự động tính lại (lazy)
    rect.width = 6
    rect.height = 8
    print(f"\nSau khi đổi kích thước: {rect}")
    print(f"  area      = {rect.area}")
    print(f"  perimeter = {rect.perimeter}")
    print(f"  diagonal  = {rect.diagonal}")

    # 3. Thử gán vào @property chỉ đọc -> AttributeError
    try:
        rect.area = 100  # type: ignore[misc]
    except AttributeError as exc:
        print(f"\nThử gán `rect.area = 100` -> AttributeError: {exc}")

    # 4. Thử gán kích thước không hợp lệ -> ValueError
    try:
        rect.width = -2
    except ValueError as exc:
        print(f"Thử gán `rect.width = -2` -> ValueError: {exc}")

