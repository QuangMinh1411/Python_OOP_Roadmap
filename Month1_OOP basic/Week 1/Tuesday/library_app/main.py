"""Bài 5 (Mục 9 - Class.md): Nâng cao - Tổ chức Module & Package (`library_app/`).

Kịch bản kiểm thử sự hợp tác giữa các đối tượng `Book` và `Member`
được nhập (import) từ các mô-đun riêng biệt trong package `library_app`.

Cách chạy:
- Từ thư mục `Tuesday/`: `python -m library_app.main`
- Hoặc chạy trực tiếp: `python library_app/main.py`
"""

from __future__ import annotations

import sys
from pathlib import Path

# Hỗ trợ chạy trực tiếp tệp `python library_app/main.py` bên cạnh `python -m library_app.main`
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from library_app.book import Book
from library_app.member import Member


def run_demo() -> None:
    """Chạy kịch bản mượn/trả sách và kiểm chứng bằng `assert`."""
    # 1. Tạo danh mục sách
    book1 = Book("978-1835461488", "Python Object-Oriented Programming (5E)", "Steven F. Lott")
    book2 = Book("978-0132350884", "Clean Code", "Robert C. Martin")

    # 2. Tạo thành viên thư viện
    alice = Member("MEM01", "Lan Anh", max_books=2)
    bob = Member("MEM02", "Minh Quang", max_books=2)

    print("Khởi tạo:", alice, "|", bob)
    print("Sách:", book1)
    print("Sách:", book2)

    # 3. Lan Anh mượn sách book1
    alice.borrow_book(book1)
    assert not book1.is_available()
    assert alice.get_borrowed_books() == [book1]
    print(f"\nSau khi {alice.name} mượn '{book1.title}':", alice)

    # 4. Minh Quang không thể mượn sách đang được mượn
    try:
        bob.borrow_book(book1)
        raise AssertionError("Mong đợi ValueError khi mượn sách đã có người mượn.")
    except ValueError as err:
        print(f"[OK] {bob.name} mượn sách trùng -> ValueError: {err}")

    # 5. Lan Anh trả sách, sau đó Minh Quang mượn thành công
    alice.return_book(book1)
    assert book1.is_available()
    assert alice.get_borrowed_books() == []

    bob.borrow_book(book1)
    bob.borrow_book(book2)
    assert len(bob.get_borrowed_books()) == 2
    print(f"Sau khi {alice.name} trả sách và {bob.name} mượn 2 cuốn:", bob)

    print("\nBài 5 (library_app): Tất cả kiểm thử đều đạt!")


if __name__ == "__main__":
    run_demo()
