"""Tiện ích kiểm tra hợp lệ (validation) cho các tham số miền của giỏ hàng."""

from __future__ import annotations


def validate_sku(sku: str) -> str:
    """Chuẩn hóa và kiểm tra mã sản phẩm (SKU) không được để trống."""
    cleaned = sku.strip().upper()
    if not cleaned:
        raise ValueError("Mã sản phẩm (SKU) không được để trống.")
    return cleaned


def validate_non_empty_text(value: str, field_name: str) -> str:
    """Kiểm tra chuỗi bắt buộc không được rỗng."""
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


def validate_rate(value: float, field_name: str) -> float:
    """Kiểm tra tỷ lệ phần trăm dạng thập phân trong đoạn `[0.0, 1.0]`."""
    rate = validate_non_negative_float(value, field_name)
    if rate > 1.0:
        raise ValueError(f"{field_name} phải nằm trong khoảng 0.0 đến 1.0.")
    return rate
