"""Tiện ích kiểm tra hợp lệ và chuyển đổi dữ liệu cho `todo_app`."""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date


def validate_non_empty_text(value: str, field_name: str) -> str:
    """Kiểm tra chuỗi bắt buộc không rỗng và cắt khoảng trắng thừa."""
    if not isinstance(value, str):
        raise TypeError(f"{field_name} phải là chuỗi.")
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} không được để trống.")
    return cleaned


def validate_task_id(task_id: int) -> int:
    """Kiểm tra mã công việc là số nguyên dương (`> 0`)."""
    if isinstance(task_id, bool) or not isinstance(task_id, int):
        raise TypeError("Mã công việc (task_id) phải là số nguyên.")
    if task_id <= 0:
        raise ValueError("Mã công việc (task_id) phải lớn hơn 0.")
    return task_id


def normalize_tag(tag: str) -> str:
    """Chuẩn hóa một nhãn (tag) về chữ thường, không rỗng và không chứa dấu phẩy."""
    cleaned = validate_non_empty_text(tag, "Nhãn (tag)").lower()
    if "," in cleaned:
        raise ValueError("Một nhãn không được chứa dấu phẩy ','.")
    return cleaned


def normalize_tags(tags: Iterable[str] | None) -> set[str]:
    """Chuẩn hóa tập hợp nhãn, loại bỏ trùng lặp và chuỗi trống."""
    if tags is None:
        return set()
    result: set[str] = set()
    for raw_tag in tags:
        cleaned = raw_tag.strip()
        if cleaned:
            result.add(normalize_tag(cleaned))
    return result


def parse_due_date(raw: str | date | None) -> date | None:
    """Chuyển đổi chuỗi định dạng `YYYY-MM-DD` hoặc `date` sang `date | None`."""
    if raw is None:
        return None
    if isinstance(raw, date):
        return raw
    cleaned = raw.strip()
    if not cleaned:
        return None
    try:
        return date.fromisoformat(cleaned)
    except ValueError as err:
        raise ValueError(
            f"Ngày hạn không hợp lệ: {raw!r}. Vui lòng nhập theo định dạng YYYY-MM-DD."
        ) from err
