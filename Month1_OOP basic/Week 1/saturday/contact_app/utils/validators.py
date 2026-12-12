"""Các hàm chuẩn hóa và kiểm tra hợp lệ (validation) cho dữ liệu danh bạ."""

from __future__ import annotations

import re

_PHONE_PATTERN = re.compile(r"\+?[\d\s().-]+")
_EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def normalize_phone(phone: str) -> str:
    """Chuẩn hóa số điện thoại để so sánh và phát hiện trùng lặp.

    Giữ lại dấu `+` ở đầu (nếu có) và toàn bộ chữ số; loại bỏ khoảng trắng, `-`, `.`, `()`.
    """
    cleaned = phone.strip()
    has_leading_plus = cleaned.startswith("+")
    digits = re.sub(r"\D", "", cleaned)
    return f"+{digits}" if has_leading_plus and digits else digits


def validate_title(title: str) -> str:
    """Kiểm tra tên sổ danh bạ không được để trống."""
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Tên sổ danh bạ không được để trống.")
    return cleaned


def validate_name(name: str) -> str:
    """Kiểm tra họ tên liên hệ không được để trống."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("Tên liên hệ không được để trống.")
    return cleaned


def validate_phone(phone: str) -> str:
    """Kiểm tra định dạng số điện thoại (8–15 chữ số, cho phép `+` ở đầu và ký tự phân tách)."""
    cleaned = phone.strip()
    if not cleaned:
        raise ValueError("Số điện thoại không được để trống.")
    if not _PHONE_PATTERN.fullmatch(cleaned):
        raise ValueError(f"Số điện thoại chứa ký tự không hợp lệ: {phone!r}")
    digits_only = re.sub(r"\D", "", cleaned)
    if not (8 <= len(digits_only) <= 15):
        raise ValueError("Số điện thoại phải gồm từ 8 đến 15 chữ số.")
    return cleaned


def validate_email(email: str) -> str:
    """Kiểm tra email tùy chọn; nếu có nhập thì phải đúng định dạng cơ bản `local@domain.tld`."""
    cleaned = email.strip()
    if cleaned and not _EMAIL_PATTERN.fullmatch(cleaned):
        raise ValueError(f"Địa chỉ email không hợp lệ: {email!r}")
    return cleaned
