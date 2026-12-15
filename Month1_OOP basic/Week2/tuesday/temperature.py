"""Bài thực hành Week 2 - Tuesday: Lớp `Temperature` chuyển đổi đơn vị nhiệt độ bằng `@property`.

Tham chiếu `when_to_use_object_oriented_programming.md` (Chương 5 - Mục 5.2 & 5.4):
- Lưu trữ trạng thái nội bộ duy nhất theo độ C (`_celsius`), tránh trùng lặp dữ liệu (DRY).
- Dùng `@property` để tự động chuyển đổi sang độ F (`fahrenheit`) và Kelvin (`kelvin`),
  đồng thời kiểm tra giới hạn vật lý (không thấp hơn độ không tuyệt đối -273.15°C).
"""

from __future__ import annotations


class Temperature:
    """Biểu diễn nhiệt độ được lưu trữ theo độ C và tự động quy đổi sang °F, K."""

    _ABSOLUTE_ZERO_C: float = -273.15

    def __init__(self, celsius: float|int = 0.0) -> None:
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        """Nhiệt độ theo độ Celsius (°C)."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < self._ABSOLUTE_ZERO_C:
            raise ValueError(
                f"Nhiệt độ không thể thấp hơn độ không tuyệt đối ({self._ABSOLUTE_ZERO_C}°C)."
            )
        self._celsius = float(value)

    @property
    def fahrenheit(self) -> float:
        """Nhiệt độ quy đổi sang độ Fahrenheit (°F)."""
        return self._celsius * 9.0 / 5.0 + 32.0

    @fahrenheit.setter
    def fahrenheit(self, value: float) -> None:
        self.celsius = (value - 32.0) * 5.0 / 9.0

    @property
    def kelvin(self) -> float:
        """Nhiệt độ quy đổi sang Kelvin (K)."""
        return self._celsius + 273.15

    @kelvin.setter
    def kelvin(self, value: float) -> None:
        self.celsius = value - 273.15

    def __repr__(self) -> str:
        return f"{type(self).__name__}(celsius={self._celsius!r})"


if __name__ == "__main__":
    # 1. Khởi tạo theo độ C và đọc giá trị quy đổi sang °F, K
    temp = Temperature(25)
    print(f"Khởi tạo: {temp}")
    print(f"  Celsius   : {temp.celsius:.2f} °C")
    print(f"  Fahrenheit: {temp.fahrenheit:.2f} °F")
    print(f"  Kelvin    : {temp.kelvin:.2f} K")

    # 2. Thay đổi độ C -> °F và K tự động cập nhật theo
    temp.celsius = 100
    print(f"\nĐiểm sôi của nước ({temp}):")
    print(f"  Fahrenheit: {temp.fahrenheit:.2f} °F")
    print(f"  Kelvin    : {temp.kelvin:.2f} K")

    # 3. Gán trực tiếp qua độ F hoặc Kelvin -> độ C tự động quy đổi ngược lại
    temp.fahrenheit = 32
    print(f"\nSau khi gán temp.fahrenheit = 32 -> {temp.celsius:.2f} °C, {temp.kelvin:.2f} K")

    temp.kelvin = 0
    print(f"Sau khi gán temp.kelvin = 0 -> {temp.celsius:.2f} °C, {temp.fahrenheit:.2f} °F")

    # 4. Thử gán nhiệt độ dưới độ không tuyệt đối -> ValueError
    try:
        temp.celsius = -300
    except ValueError as exc:
        print(f"\nThử gán `temp.celsius = -300` -> ValueError: {exc}")
