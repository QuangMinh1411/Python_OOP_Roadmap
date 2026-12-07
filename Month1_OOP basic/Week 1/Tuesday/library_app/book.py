"""Mô-đun `book.py` thuộc package `library_app`: định nghĩa lớp `Book`."""

from __future__ import annotations


class Book:
    """Đại diện cho một đầu sách trong thư viện."""

    def __init__(self, isbn: str, title: str, author: str) -> None:
        if not isbn.strip() or not title.strip() or not author.strip():
            raise ValueError("ISBN, tiêu đề và tác giả không được để trống.")
        self.isbn: str = isbn.strip()
        self.title: str = title.strip()
        self.author: str = author.strip()
        self._is_borrowed: bool = False

    def is_available(self) -> bool:
        """Kiểm tra sách hiện có sẵn để mượn hay không."""
        return not self._is_borrowed

    def mark_borrowed(self) -> None:
        """Đánh dấu sách đã được mượn."""
        if self._is_borrowed:
            raise ValueError(f"Sách '{self.title}' hiện đã có người mượn.")
        self._is_borrowed = True

    def mark_returned(self) -> None:
        """Đánh dấu sách đã được trả lại thư viện."""
        if not self._is_borrowed:
            raise ValueError(f"Sách '{self.title}' hiện chưa được mượn.")
        self._is_borrowed = False

    def __repr__(self) -> str:
        status = "Có sẵn" if self.is_available() else "Đang được mượn"
        return f"Book(isbn={self.isbn!r}, title={self.title!r}, status={status!r})"
