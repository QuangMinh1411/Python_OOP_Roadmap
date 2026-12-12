"""Giao diện dòng lệnh (CLI) cho ứng dụng Quản lý Danh bạ."""

from __future__ import annotations

from collections.abc import Callable

from ..models.contact import Contact
from ..models.contact_book import ContactBook


class ContactBookCLI:
    """Lớp điều khiển vòng lặp tương tác dòng lệnh (CLI) cho `ContactBook`."""

    def __init__(
        self,
        book: ContactBook | None = None,
        *,
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[[str], None] = print,
    ) -> None:
        self._book: ContactBook = book if book is not None else ContactBook()
        self._input: Callable[[str], str] = input_fn
        self._output: Callable[[str], None] = output_fn

    def run(self) -> None:
        """Chạy vòng lặp menu chính của ứng dụng CLI."""
        self._output(f"\nChào mừng đến với Ứng dụng Quản lý Danh bạ ({self._book.title})!")
        while True:
            self._show_menu()
            try:
                choice = self._input("Chọn chức năng (0-6): ").strip()
            except (EOFError, KeyboardInterrupt):
                self._output("\nĐã thoát ứng dụng. Hẹn gặp lại!")
                break

            if choice == "0":
                self._output("Đã thoát ứng dụng. Hẹn gặp lại!")
                break
            elif choice == "1":
                self._handle_list()
            elif choice == "2":
                self._handle_add()
            elif choice == "3":
                self._handle_search()
            elif choice == "4":
                self._handle_filter_group()
            elif choice == "5":
                self._handle_update()
            elif choice == "6":
                self._handle_delete()
            else:
                self._output("[!] Lựa chọn không hợp lệ. Vui lòng nhập số từ 0 đến 6.")

    def _show_menu(self) -> None:
        self._output(f"\n{'=' * 56}")
        self._output(f" {self._book.title.upper()} (Tổng số liên hệ: {self._book.count()})")
        self._output(f"{'=' * 56}")
        self._output(" 1. Xem tất cả liên hệ")
        self._output(" 2. Thêm liên hệ mới")
        self._output(" 3. Tìm kiếm liên hệ (tên, SĐT, email, địa chỉ, nhóm)")
        self._output(" 4. Lọc liên hệ theo nhóm")
        self._output(" 5. Cập nhật thông tin liên hệ")
        self._output(" 6. Xóa liên hệ")
        self._output(" 0. Thoát")
        self._output(f"{'-' * 56}")

    def _render_contacts(self, contacts: list[Contact], heading: str) -> None:
        self._output(f"\n--- {heading} ({len(contacts)} kết quả) ---")
        if not contacts:
            self._output("  (Danh sách trống)")
            return

        header = f"{'STT':<4} | {'Họ tên':<22} | {'Số điện thoại':<16} | {'Email':<22} | {'Nhóm':<12} | {'Địa chỉ'}"
        self._output(header)
        self._output("-" * max(len(header) + 10, 95))
        for idx, c in enumerate(contacts, start=1):
            email_display = c.email or "-"
            addr_display = c.address or "-"
            self._output(
                f"{idx:<4} | {c.name:<22} | {c.phone:<16} | {email_display:<22} | {c.group:<12} | {addr_display}"
            )

    def _handle_list(self) -> None:
        sort_choice = self._input("Sắp xếp theo (name/phone/group) [mặc định: name]: ").strip().lower() or "name"
        try:
            contacts = self._book.list_contacts(sort_by=sort_choice)
        except ValueError as err:
            self._output(f"[Lỗi] {err}")
            return
        self._render_contacts(contacts, f"Danh sách liên hệ (sắp xếp theo {sort_choice})")

    def _handle_add(self) -> None:
        self._output("\n--- Thêm liên hệ mới ---")
        name = self._input("Họ tên (*): ")
        phone = self._input("Số điện thoại (*): ")
        email = self._input("Email (Enter để bỏ qua): ")
        address = self._input("Địa chỉ (Enter để bỏ qua): ")
        group = self._input("Nhóm [mặc định: Chung]: ") or "Chung"

        try:
            contact = Contact(name=name, phone=phone, email=email, address=address, group=group)
            self._book.add_contact(contact)
            self._output(f"[OK] Đã thêm liên hệ: {contact}")
        except ValueError as err:
            self._output(f"[Lỗi] {err}")

    def _handle_search(self) -> None:
        keyword = self._input("Nhập từ khóa tìm kiếm (tên, SĐT, email, địa chỉ, nhóm): ")
        results = self._book.search(keyword)
        self._render_contacts(results, f"Kết quả tìm kiếm cho '{keyword.strip()}'")

    def _handle_filter_group(self) -> None:
        groups = self._book.list_groups()
        if groups:
            self._output(f"Các nhóm hiện có: {', '.join(groups)}")
        group = self._input("Nhập tên nhóm cần lọc: ")
        results = self._book.filter_by_group(group)
        self._render_contacts(results, f"Liên hệ thuộc nhóm '{group.strip()}'")

    def _handle_update(self) -> None:
        phone = self._input("Nhập SĐT của liên hệ cần cập nhật: ").strip()
        existing = self._book.find_by_phone(phone)
        if existing is None:
            self._output(f"[Lỗi] Không tìm thấy liên hệ có số điện thoại '{phone}'.")
            return

        self._output(f"Liên hệ hiện tại: {existing}")
        self._output("(Nhấn Enter để giữ nguyên giá trị cũ)")
        new_name = self._input(f"Họ tên mới [{existing.name}]: ").strip() or None
        new_phone = self._input(f"SĐT mới [{existing.phone}]: ").strip() or None
        new_email = self._input(f"Email mới [{existing.email or '-'}]: ").strip() or None
        new_address = self._input(f"Địa chỉ mới [{existing.address or '-'}]: ").strip() or None
        new_group = self._input(f"Nhóm mới [{existing.group}]: ").strip() or None

        try:
            updated = self._book.update_by_phone(
                phone,
                name=new_name,
                new_phone=new_phone,
                email=new_email,
                address=new_address,
                group=new_group,
            )
            self._output(f"[OK] Đã cập nhật: {updated}")
        except (LookupError, ValueError) as err:
            self._output(f"[Lỗi] {err}")

    def _handle_delete(self) -> None:
        phone = self._input("Nhập SĐT của liên hệ cần xóa: ").strip()
        existing = self._book.find_by_phone(phone)
        if existing is None:
            self._output(f"[Lỗi] Không tìm thấy liên hệ có số điện thoại '{phone}'.")
            return

        confirm = self._input(f"Xác nhận xóa '{existing.name}' ({existing.phone})? (y/n): ").strip().lower()
        if confirm != "y":
            self._output("Đã hủy thao tác xóa.")
            return

        try:
            removed = self._book.remove_by_phone(phone)
            self._output(f"[OK] Đã xóa liên hệ: {removed.name} ({removed.phone})")
        except LookupError as err:
            self._output(f"[Lỗi] {err}")
