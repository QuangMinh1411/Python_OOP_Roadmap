"""Mô-đun `member.py` thuộc package `library_app`: định nghĩa lớp `Member`."""

from __future__ import annotations

from library_app.book import Book


class Member:
    """Đại diện cho độc giả/thành viên của thư viện."""

    def __init__(self, member_id: str, name: str, max_books: int = 3) -> None:
        if not member_id.strip() or not name.strip():
            raise ValueError("Mã thành viên và tên không được để trống.")
        if max_books <= 0:
            raise ValueError("Số sách mượn tối đa phải lớn hơn 0.")

        self.member_id: str = member_id.strip()
        self.name: str = name.strip()
        self.max_books: int = max_books
        self._borrowed_books: list[Book] = []

    def borrow_book(self, book: Book) -> None:
        """Mượn một cuốn sách từ thư viện."""
        if len(self._borrowed_books) >= self.max_books:
            raise ValueError(
                f"Thành viên '{self.name}' đã đạt giới hạn mượn ({self.max_books} cuốn)."
            )
        book.mark_borrowed()
        self._borrowed_books.append(book)

    def return_book(self, book: Book) -> None:
        """Trả một cuốn sách đã mượn về thư viện."""
        if book not in self._borrowed_books:
            raise ValueError(
                f"Thành viên '{self.name}' không mượn cuốn sách '{book.title}'."
            )
        book.mark_returned()
        self._borrowed_books.remove(book)

    def get_borrowed_books(self) -> list[Book]:
        """Trả về bản sao danh sách các cuốn sách thành viên đang mượn."""
        return list(self._borrowed_books)

    def __repr__(self) -> str:
        return (
            f"Member(member_id={self.member_id!r}, name={self.name!r}, "
            f"borrowed={len(self._borrowed_books)}/{self.max_books})"
        )
