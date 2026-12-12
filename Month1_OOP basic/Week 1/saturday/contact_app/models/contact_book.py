"""Mô-đun định nghĩa lớp `ContactBook` quản lý tập hợp các đối tượng `Contact`."""

from __future__ import annotations

from ..utils.validators import normalize_phone, validate_title
from .contact import Contact


class ContactBook:
    """Sổ danh bạ quản lý nhiều đối tượng `Contact` theo quan hệ Hợp thành (Composition).

    Trạng thái nội bộ `_contacts` tuân thủ quy ước 1 dấu gạch dưới (`_non_public`,
    Mục 2.5 - `Class.md`) để bảo vệ danh sách khỏi việc bị sửa đổi trực tiếp từ bên ngoài.
    """

    def __init__(self, title: str = "Danh bạ cá nhân") -> None:
        """Khởi tạo sổ danh bạ rỗng.

        Args:
            title: Tên sổ danh bạ.
        """
        self.title: str = validate_title(title)
        self._contacts: list[Contact] = []

    def add_contact(self, contact: Contact) -> None:
        """Thêm một liên hệ mới vào danh bạ.

        Raises:
            TypeError: Nếu `contact` không phải thực thể của `Contact`.
            ValueError: Nếu số điện thoại đã tồn tại trong danh bạ.
        """
        if not isinstance(contact, Contact):
            raise TypeError("Đối tượng thêm vào phải là một thể hiện của lớp Contact.")
        if self.find_by_phone(contact.phone) is not None:
            raise ValueError(f"Số điện thoại '{contact.phone}' đã tồn tại trong danh bạ.")
        self._contacts.append(contact)

    def find_by_phone(self, phone: str) -> Contact | None:
        """Tìm chính xác một liên hệ theo số điện thoại (đã chuẩn hóa)."""
        target = normalize_phone(phone)
        if not target:
            return None
        for contact in self._contacts:
            if contact.normalized_phone == target:
                return contact
        return None

    def search(self, keyword: str) -> list[Contact]:
        """Tìm tất cả liên hệ khớp từ khóa (tên, SĐT, email, địa chỉ, nhóm).

        Args:
            keyword: Chuỗi cần tìm (không phân biệt chữ hoa/thường).

        Returns:
            Danh sách các `Contact` khớp từ khóa, sắp xếp theo tên.
        """
        matched = [contact for contact in self._contacts if contact.matches(keyword)]
        return sorted(matched, key=lambda c: c.name.lower())

    def filter_by_group(self, group: str) -> list[Contact]:
        """Lọc danh sách liên hệ theo tên nhóm (không phân biệt chữ hoa/thường)."""
        target = group.strip().lower()
        if not target:
            return []
        matched = [c for c in self._contacts if c.group.lower() == target]
        return sorted(matched, key=lambda c: c.name.lower())

    def update_by_phone(
        self,
        phone: str,
        *,
        name: str | None = None,
        new_phone: str | None = None,
        email: str | None = None,
        address: str | None = None,
        group: str | None = None,
    ) -> Contact:
        """Tìm liên hệ theo `phone` và cập nhật thông tin mới.

        Raises:
            LookupError: Nếu không tìm thấy liên hệ có số điện thoại `phone`.
            ValueError: Nếu `new_phone` trùng với một liên hệ khác hoặc dữ liệu không hợp lệ.
        """
        contact = self.find_by_phone(phone)
        if contact is None:
            raise LookupError(f"Không tìm thấy liên hệ với số điện thoại '{phone}'.")

        if new_phone is not None:
            existing = self.find_by_phone(new_phone)
            if existing is not None and existing is not contact:
                raise ValueError(f"Số điện thoại mới '{new_phone}' đã thuộc về '{existing.name}'.")

        contact.update(
            name=name,
            phone=new_phone,
            email=email,
            address=address,
            group=group,
        )
        return contact

    def remove_by_phone(self, phone: str) -> Contact:
        """Xóa và trả về liên hệ có số điện thoại tương ứng.

        Raises:
            LookupError: Nếu không tìm thấy liên hệ cần xóa.
        """
        contact = self.find_by_phone(phone)
        if contact is None:
            raise LookupError(f"Không tìm thấy liên hệ với số điện thoại '{phone}'.")
        self._contacts.remove(contact)
        return contact

    def list_contacts(self, *, sort_by: str = "name") -> list[Contact]:
        """Trả về bản sao danh sách toàn bộ liên hệ, sắp xếp theo tiêu chí chỉ định.

        Args:
            sort_by: Một trong các giá trị `'name'`, `'phone'`, `'group'`.

        Raises:
            ValueError: Nếu `sort_by` không nằm trong các tiêu chí hỗ trợ.
        """
        key_funcs = {
            "name": lambda c: c.name.lower(),
            "phone": lambda c: c.normalized_phone,
            "group": lambda c: (c.group.lower(), c.name.lower()),
        }
        if sort_by not in key_funcs:
            raise ValueError(f"Tiêu chí sắp xếp không hỗ trợ: {sort_by!r}. Chọn 'name', 'phone' hoặc 'group'.")
        return sorted(self._contacts, key=key_funcs[sort_by])

    def list_groups(self) -> list[str]:
        """Trả về danh sách các nhóm hiện có trong danh bạ (không trùng lặp, đã sắp xếp)."""
        return sorted({contact.group for contact in self._contacts}, key=str.lower)

    def count(self) -> int:
        """Trả về tổng số liên hệ hiện có."""
        return len(self._contacts)

    def __len__(self) -> int:
        return len(self._contacts)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(title={self.title!r}, contacts={len(self._contacts)})"
