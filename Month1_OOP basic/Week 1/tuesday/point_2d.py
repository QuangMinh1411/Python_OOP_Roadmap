"""Bài thực hành Chương 2 (Class.md): Xây dựng lớp Point2D.

Áp dụng các nguyên lý từ Class.md:
- `from __future__ import annotations` để tự tham chiếu kiểu `Point2D` trong chính lớp (Mục 2.3.2.2).
- Khởi tạo đầy đủ thuộc tính `x`, `y` trong `__init__()` với giá trị mặc định (Mục 2.3.3).
- Tính khoảng cách Euclidean bằng `math.hypot()` (Mục 2.3.2.2).
"""

from __future__ import annotations

import math


class Point2D:
    """Đại diện cho một điểm trên mặt phẳng tọa độ 2D (x, y)."""

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        """Khởi tạo điểm với tọa độ (x, y), mặc định tại gốc tọa độ (0.0, 0.0)."""
        self.x: float = float(x)
        self.y: float = float(y)

    def move(self, x: float, y: float) -> None:
        """Di chuyển điểm tới vị trí tọa độ mới (x, y)."""
        self.x = float(x)
        self.y = float(y)

    def reset(self) -> None:
        """Đưa điểm về lại gốc tọa độ (0.0, 0.0)."""
        self.move(0.0, 0.0)

    def calculate_distance(self, other: Point2D) -> float:
        """Tính khoảng cách Euclidean từ điểm hiện tại tới điểm `other`.

        Công thức: sqrt((x1 - x2)^2 + (y1 - y2)^2) sử dụng `math.hypot`.
        """
        return math.hypot(self.x - other.x, self.y - other.y)

    def midpoint(self, other: Point2D) -> Point2D:
        """Trả về một đối tượng Point2D mới là trung điểm giữa hai điểm."""
        return Point2D((self.x + other.x) / 2.0, (self.y + other.y) / 2.0)

    def __repr__(self) -> str:
        return f"Point2D(x={self.x}, y={self.y})"


if __name__ == "__main__":
    # 1. Khởi tạo các điểm
    origin = Point2D()
    p1 = Point2D(3.0, 4.0)
    p2 = Point2D(6.0, 8.0)

    print("Gốc tọa độ:", origin)
    print("p1:", p1)
    print("p2:", p2)

    # 2. Tính khoảng cách Euclidean
    d_origin_p1 = origin.calculate_distance(p1)
    d_p1_p2 = p1.calculate_distance(p2)
    d_self = p1.calculate_distance(p1)

    print(f"Khoảng cách {origin} -> {p1}: {d_origin_p1}")
    print(f"Khoảng cách {p1} -> {p2}: {d_p1_p2}")
    print(f"Khoảng cách từ p1 tới chính nó: {d_self}")

    assert math.isclose(d_origin_p1, 5.0)
    assert math.isclose(d_p1_p2, 5.0)
    assert math.isclose(d_self, 0.0)
    assert math.isclose(p1.calculate_distance(p2), p2.calculate_distance(p1))

    # 3. Kiểm tra trung điểm, di chuyển và reset
    mid = p1.midpoint(p2)
    print(f"Trung điểm của p1 và p2: {mid}")
    assert math.isclose(mid.x, 4.5) and math.isclose(mid.y, 6.0)

    p1.reset()
    assert p1.x == 0.0 and p1.y == 0.0
    print("Sau khi reset p1:", p1)

    print("\nTất cả kiểm thử đều đạt!")
