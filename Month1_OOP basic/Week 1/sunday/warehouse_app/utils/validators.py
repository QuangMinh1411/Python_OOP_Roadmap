"""Các hàm kiểm tra hợp lệ dữ liệu cho hệ thống quản lý kho (`warehouse_app`)."""

from __future__ import annotations


def validate_sku(sku: str) -> str:
    """Chuẩn hóa mã hàng (SKU) về chữ hoa và đảm bảo không rỗng, không chứa khoảng trắng."""
    if not isinstance(sku, str):
        raise TypeError("Mã hàng (SKU) phải là chuỗi.")
    cleaned = sku.strip().upper()
    if not cleaned:
        raise ValueError("Mã hàng (SKU) không được để trống.")
    if any(ch.isspace() for ch in cleaned):
        raise ValueError(f"Mã hàng (SKU) không được chứa khoảng trắng: {sku!r}")
    return cleaned


def validate_non_empty_text(value: str, field_name: str) -> str:
    """Kiểm tra chuỗi bắt buộc không rỗng."""
    if not isinstance(value, str):
        raise TypeError(f"{field_name} phải là chuỗi.")
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} không được để trống.")
    return cleaned


def validate_non_negative_float(value: float, field_name: str) -> float:
    """Kiểm tra số thực không âm (từ chối kiểu `bool`)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{field_name} phải là số.")
    number = float(value)
    if number < 0:
        raise ValueError(f"{field_name} không được âm.")
    return number


def validate_positive_int(value: int, field_name: str) -> int:
    """Kiểm tra số nguyên dương (`> 0`, từ chối kiểu `bool`)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{field_name} phải là số nguyên.")
    if value <= 0:
        raise ValueError(f"{field_name} phải lớn hơn 0.")
    return value


def validate_non_negative_int(value: int, field_name: str) -> int:
    """Kiểm tra số nguyên không âm (`>= 0`, từ chối kiểu `bool`)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{field_name} phải là số nguyên.")
    if value < 0:
        raise ValueError(f"{field_name} không được âm.")
    return value
