"""Bài 2 (Mục 9 - Class.md): Trung bình - Tương tác giữa các đối tượng.

Yêu cầu:
- Mở rộng lớp `Point` trong Chương 2 (`move`, `reset`, `calculate_distance`).
- Thêm phương thức `midpoint(self, other: Point) -> Point` trả về đối tượng `Point`
  mới là trung điểm của hai điểm.
- Viết lệnh `assert` để kiểm chứng.
"""

from __future__ import annotations

import math


class Point:
    """Đại diện cho một điểm trong mặt phẳng tọa độ 2D."""

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        """Khởi tạo điểm tại tọa độ (x, y), mặc định (0.0, 0.0)."""
        self.x: float = float(x)
        self.y: float = float(y)

    def move(self, x: float, y: float) -> None:
        """Di chuyển điểm tới vị trí (x, y)."""
        self.x = float(x)
        self.y = float(y)

    def reset(self) -> None:
        """Đưa điểm về gốc tọa độ (0.0, 0.0)."""
        self.move(0.0, 0.0)

    def calculate_distance(self, other: Point) -> float:
        """Tính khoảng cách Euclidean tới một đối tượng Point khác."""
        return math.hypot(self.x - other.x, self.y - other.y)

    def midpoint(self, other: Point) -> Point:
        """Trả về một đối tượng Point mới là trung điểm giữa `self` và `other`."""
        return Point((self.x + other.x) / 2.0, (self.y + other.y) / 2.0)

    def __repr__(self) -> str:
        return f"Point(x={self.x}, y={self.y})"


if __name__ == "__main__":
    p1 = Point(2.0, 4.0)
    p2 = Point(6.0, 8.0)

    mid = p1.midpoint(p2)
    print(f"p1 = {p1}, p2 = {p2}")
    print(f"Trung điểm mid = {mid}")
    print(f"Khoảng cách p1 -> p2 = {p1.calculate_distance(p2):.4f}")

    # Kiểm chứng bằng assert
    assert isinstance(mid, Point)
    assert mid is not p1 and mid is not p2  # Phải là một đối tượng Point mới
    assert math.isclose(mid.x, 4.0) and math.isclose(mid.y, 6.0)
    assert math.isclose(p1.calculate_distance(mid), mid.calculate_distance(p2))

    # Kiểm chứng với gốc tọa độ
    origin = Point()
    p3 = Point(3.0, 4.0)
    assert math.isclose(origin.calculate_distance(p3), 5.0)
    mid_origin_p3 = origin.midpoint(p3)
    assert math.isclose(mid_origin_p3.x, 1.5) and math.isclose(mid_origin_p3.y, 2.0)

    print("\nBài 2: Tất cả kiểm thử đều đạt!")
