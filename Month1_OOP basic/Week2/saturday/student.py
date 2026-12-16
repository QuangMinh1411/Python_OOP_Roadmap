"""Bài thực hành Week 2 - Saturday: Refactor lớp `Student` sang `@property` kèm validation điểm 0–10.

Tham chiếu `when_to_use_object_oriented_programming.md` (Chương 5 - Mục 5.2) &
`consider_property_instead_of_refactoring.md` (Chương 6 - Item 45):
- Trước khi refactor (Plain attributes):
    `self.name = name`, `self.score = score` — bên ngoài truy cập trực tiếp nhưng
    không có cơ chế ngăn giá trị sai như `student.score = -5` hay `student.score = 15`.
- Sau khi refactor (`@property`):
  - Giữ nguyên hoàn toàn cú pháp ở call site (`student.name`, `student.score = 8.5`),
    không làm vỡ mã nguồn đang gọi.
  - Bổ sung validation `0.0 <= score <= 10.0` (và kiểm tra `name` không rỗng) cho cả
    lúc khởi tạo (`__init__`) lẫn khi cập nhật qua setter.
  - Bổ sung `@property` chỉ đọc tính toán động `letter_grade` và `is_passed`.
"""

from __future__ import annotations

import math


def _validate_name(value: object) -> str:
    """Kiểm tra tên sinh viên là chuỗi không rỗng."""
    if not isinstance(value, str):
        raise TypeError(f"name phải là chuỗi (str), nhận được: {type(value).__name__}")
    cleaned = value.strip()
    if not cleaned:
        raise ValueError("Tên sinh viên không được để trống.")
    return cleaned


def _validate_score(value: object, min_score: float, max_score: float) -> float:
    """Kiểm tra điểm số là số hữu hạn trong đoạn `[min_score, max_score]`."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"score phải là kiểu số (int/float), nhận được: {type(value).__name__}"
        )
    numeric = float(value)
    if not math.isfinite(numeric) or not (min_score <= numeric <= max_score):
        raise ValueError(
            f"Điểm số phải nằm trong khoảng [{min_score}, {max_score}], nhận được: {value!r}"
        )
    return numeric


class Student:
    """Sinh viên với `name` và `score` (0–10) được kiểm soát hợp lệ bằng `@property`."""

    _MIN_SCORE: float = 0.0
    _MAX_SCORE: float = 10.0
    _PASS_SCORE: float = 4.0

    def __init__(self, name: str, score: float = 0.0) -> None:
        self.name = name
        self.score = score

    @property
    def name(self) -> str:
        """Họ tên sinh viên."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        self._name = _validate_name(value)

    @property
    def score(self) -> float:
        """Điểm số của sinh viên trong đoạn [0.0, 10.0]."""
        return self._score

    @score.setter
    def score(self, value: float) -> None:
        self._score = _validate_score(value, self._MIN_SCORE, self._MAX_SCORE)

    @property
    def letter_grade(self) -> str:
        """Xếp loại điểm chữ quy đổi động từ `score` (chỉ đọc)."""
        if self._score >= 8.5:
            return "A"
        if self._score >= 7.0:
            return "B"
        if self._score >= 5.5:
            return "C"
        if self._score >= 4.0:
            return "D"
        return "F"

    @property
    def is_passed(self) -> bool:
        """Cho biết sinh viên có đạt môn hay không (`score >= 4.0`, chỉ đọc)."""
        return self._score >= self._PASS_SCORE

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(name={self._name!r}, "
            f"score={self._score!r}, letter_grade={self.letter_grade!r})"
        )


if __name__ == "__main__":
    # 1. Call site giữ nguyên cú pháp truy cập thuộc tính trực tiếp như trước khi refactor
    student = Student("  Trần Minh Quang  ", 8.5)
    assert student.name == "Trần Minh Quang"
    assert student.score == 8.5
    assert student.letter_grade == "A"
    assert student.is_passed is True

    # 2. Cập nhật hợp lệ (bao gồm hai đầu mút 0 và 10)
    student.score = 10
    assert student.score == 10.0
    assert student.letter_grade == "A"

    student.score = 0
    assert student.score == 0.0
    assert student.letter_grade == "F"
    assert student.is_passed is False

    student.score = 7.25
    assert student.letter_grade == "B"
    assert student.is_passed is True

    # 3. Từ chối điểm ngoài [0, 10] hoặc sai kiểu ở cả __init__ lẫn setter
    for invalid_score, expected_exc in (
        (-0.5, ValueError),
        (10.1, ValueError),
        (float("nan"), ValueError),
        (float("inf"), ValueError),
        ("8.5", TypeError),
        (True, TypeError),
        (None, TypeError),
    ):
        try:
            Student("Lan Anh", invalid_score)  # type: ignore[arg-type]
            raise AssertionError(f"Khởi tạo phải ném {expected_exc.__name__}")
        except expected_exc:
            pass

        try:
            student.score = invalid_score  # type: ignore[assignment]
            raise AssertionError(f"Setter phải ném {expected_exc.__name__}")
        except expected_exc as exc:
            print(f"Gán student.score = {invalid_score!r} -> {expected_exc.__name__}: {exc}")

    # Giá trị hợp lệ trước đó vẫn được bảo toàn
    assert student.score == 7.25

    # 4. Chặn gán tên rỗng và chặn sửa/xóa các thuộc tính chỉ đọc
    try:
        student.name = "   "
        raise AssertionError("Phải từ chối name rỗng")
    except ValueError as exc:
        print(f"Gán student.name = '   ' -> ValueError: {exc}")

    try:
        student.letter_grade = "A"  # type: ignore[misc]
        raise AssertionError("Không được phép gán vào property chỉ đọc letter_grade")
    except AttributeError as exc:
        print(f"Gán student.letter_grade = 'A' -> AttributeError: {exc}")

    try:
        del student.score
        raise AssertionError("Không được phép xóa score")
    except AttributeError as exc:
        print(f"Xóa student.score -> AttributeError: {exc}")

    print(f"\nTất cả kiểm tra cho {student!r} đều đạt!")
