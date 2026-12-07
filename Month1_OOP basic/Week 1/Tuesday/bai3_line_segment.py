"""Bài 3 (Mục 9 - Class.md): Trung bình khá - Hợp thành (Composition).

Yêu cầu:
- Xây dựng lớp `LineSegment` được hợp thành từ 2 đối tượng `Point` (`start` và `end`).
- Cài đặt phương thức `length() -> float` gọi lại `calculate_distance()` của `Point`.
"""

from __future__ import annotations

import math

from bai2_point_midpoint import Point


class LineSegment:
    """Đại diện cho một đoạn thẳng được hợp thành từ hai điểm `start` và `end`."""

    def __init__(self, start: Point, end: Point) -> None:
        """Khởi tạo đoạn thẳng với hai điểm đầu mút.

        Tạo bản sao độc lập của hai điểm để đảm bảo tính sở hữu chặt chẽ
        (Composition: vòng đời thành phần gắn liền với đối tượng tổng hợp).
        """
        self.start: Point = Point(start.x, start.y)
        self.end: Point = Point(end.x, end.y)

    def length(self) -> float:
        """Tính độ dài đoạn thẳng bằng cách ủy quyền cho `Point.calculate_distance()`."""
        return self.start.calculate_distance(self.end)

    def midpoint(self) -> Point:
        """Trả về trung điểm của đoạn thẳng."""
        return self.start.midpoint(self.end)

    def __repr__(self) -> str:
        return f"LineSegment(start={self.start!r}, end={self.end!r})"


if __name__ == "__main__":
    a = Point(1.0, 2.0)
    b = Point(4.0, 6.0)
    segment = LineSegment(a, b)

    print("Đoạn thẳng:", segment)
    print(f"Độ dài đoạn thẳng: {segment.length()}")
    print(f"Trung điểm đoạn thẳng: {segment.midpoint()}")

    assert math.isclose(segment.length(), 5.0)
    mid = segment.midpoint()
    assert math.isclose(mid.x, 2.5) and math.isclose(mid.y, 4.0)

    # Kiểm chứng tính độc lập của hợp thành (thay đổi điểm gốc bên ngoài không làm hỏng segment)
    a.move(100.0, 100.0)
    assert math.isclose(segment.length(), 5.0)
    print("Sau khi di chuyển điểm gốc `a` bên ngoài, độ dài segment vẫn là:", segment.length())

    print("\nBài 3: Tất cả kiểm thử đều đạt!")
