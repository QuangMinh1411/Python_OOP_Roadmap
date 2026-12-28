"""Bài 2: Tính diện tích và chu vi nhiều hình bằng Duck Typing.

Mỗi hình tự cài đặt area() và perimeter(), không cần chung lớp cha.
Các kích thước dùng cùng đơn vị; diện tích dùng đơn vị bình phương.
"""

from math import isfinite, pi, sqrt


def validate_lengths(*lengths: float) -> None:
    """Kích thước phải hữu hạn và lớn hơn 0."""
    if any(not isfinite(length) or length <= 0 for length in lengths):
        raise ValueError("Kích thước phải là số hữu hạn lớn hơn 0.")


class Circle:
    def __init__(self, radius: float) -> None:
        validate_lengths(radius)
        self.radius = radius

    def area(self) -> float:
        return pi * self.radius**2

    def perimeter(self) -> float:
        return 2 * pi * self.radius


class Rectangle:
    def __init__(self, width: float, height: float) -> None:
        validate_lengths(width, height)
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


class Square:
    def __init__(self, side: float) -> None:
        validate_lengths(side)
        self.side = side

    def area(self) -> float:
        return self.side**2

    def perimeter(self) -> float:
        return 4 * self.side


class Triangle:
    def __init__(self, a: float, b: float, c: float) -> None:
        validate_lengths(a, b, c)
        shortest, middle, longest = sorted((a, b, c))
        if shortest + middle <= longest:
            raise ValueError("Tổng hai cạnh phải lớn hơn cạnh còn lại.")
        self.a = a
        self.b = b
        self.c = c

    def area(self) -> float:
        # Công thức Heron với s là nửa chu vi.
        s = self.perimeter() / 2
        return sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimeter(self) -> float:
        return self.a + self.b + self.c


def calculate_all(shapes) -> list[tuple[float, float]]:
    """Trả về các cặp (diện tích, chu vi) theo thứ tự đầu vào.

    Duck Typing: gọi trực tiếp hành vi của mỗi hình, không phân nhánh
    theo kiểu. Hình mới chỉ cần có area() và perimeter() phù hợp.
    """
    return [(shape.area(), shape.perimeter()) for shape in shapes]


def main() -> None:
    shapes = [Circle(2), Rectangle(3, 4), Square(5), Triangle(3, 4, 5)]
    for shape, (area, perimeter) in zip(shapes, calculate_all(shapes)):
        print(
            f"{shape.__class__.__name__}: "
            f"diện tích = {area:.2f}, chu vi = {perimeter:.2f}"
        )


if __name__ == "__main__":
    main()
