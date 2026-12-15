"""Bài thực hành Week 2 - Wednesday: Lớp `Person` với `@property` và `@age.setter`.

Tham chiếu `metaclasses_and_attributes.md` (Chương 6 - Item 44):
- Dùng thuộc tính công khai (`name`, `age`) làm giao diện chính của lớp.
- Chuyển `age` thành `@property` kèm `@age.setter` để kiểm tra ràng buộc `0 <= age <= 150`
  ngay cả khi khởi tạo trong `__init__` lẫn khi gán lại giá trị từ bên ngoài.
"""

from __future__ import annotations


class Person:
    """Biểu diễn một người với tên và độ tuổi hợp lệ trong khoảng [0, 150]."""

    _MIN_AGE: int = 0
    _MAX_AGE: int = 150

    def __init__(self, name: str, age: int) -> None:
        if not name.strip():
            raise ValueError("Tên không được để trống.")
        self.name: str = name.strip()
        self.age = age  # Tự động kích hoạt `@age.setter` để kiểm tra hợp lệ

    @property
    def age(self) -> int:
        """Tuổi của người (chỉ trả về giá trị đã lưu, không gây side effect)."""
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        """Kiểm tra tuổi nằm trong đoạn [0, 150], từ chối giá trị âm hoặc > 150."""
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"Tuổi phải là số nguyên (int), nhận được: {type(value).__name__}")
        if value < self._MIN_AGE or value > self._MAX_AGE:
            raise ValueError(
                f"Tuổi phải nằm trong khoảng {self._MIN_AGE}..{self._MAX_AGE}, nhận được: {value!r}"
            )
        self._age = value

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, age={self._age!r})"


if __name__ == "__main__":
    # 1. Khởi tạo và cập nhật tuổi hợp lệ
    person = Person("Minh Quang", 22)
    print(f"Khởi tạo: {person}")

    person.age = 25
    print(f"Sau khi cập nhật tuổi: {person}")

    # 2. Minh họa từ chối giá trị âm hoặc > 150 bằng ValueError
    for invalid_age in (-5, 151):
        try:
            person.age = invalid_age
        except ValueError as exc:
            print(f"Gán person.age = {invalid_age} -> ValueError: {exc}")

    # 3. Kiểm tra ngay cả khi khởi tạo qua __init__
    try:
        invalid_person = Person("Lan Anh", 200)
    except ValueError as exc:
        print(f"Khởi tạo Person('Lan Anh', 200) -> ValueError: {exc}")
