"""Tiện ích chuẩn hóa và kiểm tra hợp lệ dữ liệu cho `contact_app`."""

from __future__ import annotations

from .validators import (
    normalize_phone,
    validate_email,
    validate_name,
    validate_phone,
    validate_title,
)

__all__ = [
    "normalize_phone",
    "validate_email",
    "validate_name",
    "validate_phone",
    "validate_title",
]
