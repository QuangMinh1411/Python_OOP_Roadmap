"""Bài ôn luyện 2: giới hạn khóa cấu hình và lưu lịch sử thay đổi.

Áp dụng __getattr__, __setattr__ (Wednesday, Item 47), property chỉ đọc
và đóng gói trạng thái (Tuesday, mục 5.1–5.4).
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime, timezone
import keyword
import math


type ConfigValue = str | int | float | bool | None


def _validate_value(value: ConfigValue) -> None:
    """Chỉ dùng giá trị đơn giản, bất biến để lịch sử không bị sửa gián tiếp."""
    if type(value) not in (str, int, float, bool, type(None)):
        raise TypeError("Giá trị cấu hình phải là str, int, float, bool hoặc None.")
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("Giá trị float phải hữu hạn.")


@dataclass(frozen=True)
class ConfigChange:
    """Một lần thay đổi thành công; thời điểm được ghi theo UTC."""

    key: str
    old_value: ConfigValue
    new_value: ConfigValue
    changed_at: datetime


class ConfigManager:
    """Các khóa trong defaults là toàn bộ khóa được phép đọc/ghi.

    Hỗ trợ config.theme và config['theme']. Không thêm/xóa khóa sau khởi tạo.
    Khởi tạo và gán lại cùng giá trị, cùng kiểu không tạo lịch sử.
    """

    __slots__ = ("_values", "_history")

    def __init__(self, defaults: Mapping[str, ConfigValue]) -> None:
        if not isinstance(defaults, Mapping):
            raise TypeError("defaults phải là mapping, ví dụ dict.")
        values = dict(defaults)
        for key, value in values.items():
            if not isinstance(key, str):
                raise TypeError("Khóa cấu hình phải là chuỗi.")
            if (
                not key.isidentifier()
                or keyword.iskeyword(key)
                or key.startswith("_")
                or key in dir(type(self))
            ):
                raise ValueError(f"Khóa cấu hình không hợp lệ hoặc trùng tên API: {key!r}")
            _validate_value(value)
        # Gán trực tiếp để tránh gọi __setattr__ khi chưa có trạng thái nội bộ.
        object.__setattr__(self, "_values", values)
        object.__setattr__(self, "_history", [])

    def _check_key(self, key: str) -> None:
        if not isinstance(key, str):
            raise TypeError("Khóa cấu hình phải là chuỗi.")
        if key not in self._values:
            raise KeyError(f"Khóa cấu hình không được phép: {key!r}")

    def __getitem__(self, key: str) -> ConfigValue:
        self._check_key(key)
        return self._values[key]

    def __setitem__(self, key: str, value: ConfigValue) -> None:
        self._check_key(key)
        _validate_value(value)
        old_value = self._values[key]
        # False và 0 bằng nhau theo == nhưng là hai cấu hình khác kiểu.
        if type(old_value) is type(value) and old_value == value:
            return
        change = ConfigChange(key, old_value, value, datetime.now(timezone.utc))
        self._values[key] = value
        self._history.append(change)

    def __getattr__(self, name: str) -> ConfigValue:
        """Chỉ được gọi khi Python không tìm thấy thuộc tính thông thường."""
        try:
            return self[name]
        except KeyError as exc:
            raise AttributeError(f"Không có khóa cấu hình {name!r}.") from exc

    def __setattr__(self, name: str, value: ConfigValue) -> None:
        """Mọi phép gán thuộc tính đều đi qua kiểm tra và ghi lịch sử."""
        try:
            self[name] = value
        except KeyError as exc:
            raise AttributeError(f"Không được phép gán thuộc tính {name!r}.") from exc

    def __delattr__(self, name: str) -> None:
        raise AttributeError("Không được phép xóa thuộc tính cấu hình.")

    def __delitem__(self, key: str) -> None:
        self._check_key(key)
        raise TypeError("Không được phép xóa khóa cấu hình.")

    @property
    def allowed_keys(self) -> tuple[str, ...]:
        """Các khóa hợp lệ theo thứ tự khai báo, chỉ đọc."""
        return tuple(self._values)

    @property
    def history(self) -> tuple[ConfigChange, ...]:
        """Ảnh chụp lịch sử chỉ đọc, theo thứ tự thay đổi."""
        return tuple(self._history)

    def as_dict(self) -> dict[str, ConfigValue]:
        """Trả bản sao để người gọi không sửa trực tiếp cấu hình nội bộ."""
        return dict(self._values)


if __name__ == "__main__":
    config = ConfigManager({"theme": "light", "debug": False, "timeout": 30})
    config.theme = "dark"
    config["timeout"] = 60
    config.debug = True
    config.debug = True  # Không thay đổi nên không thêm bản ghi.
    print("Cấu hình:", config.as_dict())
    for change in config.history:
        print(f"{change.key}: {change.old_value!r} -> {change.new_value!r}")
    try:
        config.unknown = "value"
    except AttributeError as exc:
        print("Từ chối:", exc)
