"""Mô-đun định nghĩa thực thể `Contact` đại diện cho một liên hệ trong danh bạ."""

from __future__ import annotations

from ..utils.validators import (
    normalize_phone,
    validate_email,
    validate_name,
    validate_phone,
)


class Contact:
    """Đại diện cho một liên hệ cá nhân trong danh bạ.

    Mọi thuộc tính đều được kiểm tra hợp lệ và khởi tạo đầy đủ trong `__init__()`
    (theo Mục 2.3.3 - `Class.md`) nhằm tránh lỗi `AttributeError`.
    """

    def __init__(
        self,
        name: str,
        phone: str,
        email: str = "",
        address: str = "",
        group: str = "Chung",
    ) -> None:
        """Khởi tạo một đối tượng `Contact` mới.

        Args:
            name: Họ tên người liên hệ (bắt buộc, không rỗng).
            phone: Số điện thoại (bắt buộc, gồm 8–15 chữ số).
            email: Địa chỉ email (tùy chọn).
            address: Địa chỉ liên hệ (tùy chọn).
            group: Nhóm danh bạ, ví dụ 'Gia đình', 'Công việc', 'Bạn bè' (mặc định 'Chung').

        Raises:
            ValueError: Nếu `name`, `phone` hoặc `email` không hợp lệ.
        """
        self.name: str = validate_name(name)
        self.phone: str = validate_phone(phone)
        self.email: str = validate_email(email)
        self.address: str = address.strip()
        self.group: str = group.strip() or "Chung"

    @property
    def normalized_phone(self) -> str:
        """Trả về số điện thoại đã chuẩn hóa để so khớp chính xác."""
        return normalize_phone(self.phone)

    def update(
        self,
        *,
        name: str | None = None,
        phone: str | None = None,
        email: str | None = None,
        address: str | None = None,
        group: str | None = None,
    ) -> None:
        """Cập nhật một hoặc nhiều trường thông tin (nguyên tử: chỉ ghi khi tất cả đều hợp lệ)."""
        new_name = validate_name(name) if name is not None else self.name
        new_phone = validate_phone(phone) if phone is not None else self.phone
        new_email = validate_email(email) if email is not None else self.email
        new_address = address.strip() if address is not None else self.address
        new_group = (group.strip() or "Chung") if group is not None else self.group

        self.name = new_name
        self.phone = new_phone
        self.email = new_email
        self.address = new_address
        self.group = new_group

    def matches(self, keyword: str) -> bool:
        """Kiểm tra liên hệ có khớp từ khóa tìm kiếm (không phân biệt hoa/thường) hay không."""
        query = keyword.strip().lower()
        if not query:
            return True

        searchable_fields = (
            self.name.lower(),
            self.phone.lower(),
            self.normalized_phone.lower(),
            self.email.lower(),
            self.address.lower(),
            self.group.lower(),
        )
        if any(query in field for field in searchable_fields):
            return True

        normalized_query = normalize_phone(query)
        return bool(normalized_query) and normalized_query in self.normalized_phone

    def __str__(self) -> str:
        parts = [f"{self.name} | SĐT: {self.phone}"]
        if self.email:
            parts.append(f"Email: {self.email}")
        if self.address:
            parts.append(f"Địa chỉ: {self.address}")
        parts.append(f"Nhóm: {self.group}")
        return " | ".join(parts)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"name={self.name!r}, phone={self.phone!r}, "
            f"email={self.email!r}, address={self.address!r}, group={self.group!r})"
        )
