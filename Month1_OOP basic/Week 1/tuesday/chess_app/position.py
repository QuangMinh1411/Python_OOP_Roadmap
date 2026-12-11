"""Mô-đun `position.py` thuộc package `chess_app`: định nghĩa lớp `Position`.

Trong mô hình UML (Figure 2.2 & 2.3 - Class.md):
- `Position` có quan hệ Tụ hợp (Aggregation, hình thoi rỗng) với 0 hoặc 1 `Piece`.
- Thuộc tính `_piece: Piece | None` tuân thủ quy ước `_non_public` (Mục 2.5).
"""

from __future__ import annotations

from chess_app.piece import Piece

VALID_FILES: tuple[str, ...] = ("a", "b", "c", "d", "e", "f", "g", "h")
VALID_RANKS: tuple[int, ...] = (1, 2, 3, 4, 5, 6, 7, 8)


class Position:
    """Đại diện cho một ô tọa độ (file, rank) trên bàn cờ vua."""

    def __init__(self, file: str, rank: int, piece: Piece | None = None) -> None:
        """Khởi tạo một ô trên bàn cờ.

        Args:
            file: Cột từ 'a' đến 'h'.
            rank: Hàng từ 1 đến 8.
            piece: Quân cờ đặt trên ô (mặc định None).

        Raises:
            ValueError: Nếu `file` hoặc `rank` nằm ngoài phạm vi bàn cờ 8x8.
        """
        normalized_file = file.strip().lower()
        if normalized_file not in VALID_FILES:
            raise ValueError(f"Cột (file) không hợp lệ: {file!r}. Phải từ 'a' đến 'h'.")
        if rank not in VALID_RANKS:
            raise ValueError(f"Hàng (rank) không hợp lệ: {rank!r}. Phải từ 1 đến 8.")

        self.file: str = normalized_file
        self.rank: int = rank
        self._piece: Piece | None = piece

    def get_piece(self) -> Piece | None:
        """Trả về quân cờ hiện đang đứng ở ô này, hoặc None nếu ô trống."""
        return self._piece

    def is_empty(self) -> bool:
        """Kiểm tra ô cờ có đang trống hay không."""
        return self._piece is None

    def place_piece(self, piece: Piece) -> Piece | None:
        """Đặt một quân cờ vào ô hiện tại.

        Nếu ô đã có quân cờ khác, trả về quân cờ cũ (bị ăn/thay thế),
        ngược lại trả về None.
        """
        previous_piece = self._piece
        self._piece = piece
        return previous_piece

    def remove_piece(self) -> Piece | None:
        """Gỡ bỏ và trả về quân cờ khỏi ô (ô trở về trạng thái trống `None`)."""
        removed_piece = self._piece
        self._piece = None
        return removed_piece

    def coordinate(self) -> tuple[str, int]:
        """Trả về cặp tọa độ `(file, rank)` của ô."""
        return (self.file, self.rank)

    def __repr__(self) -> str:
        piece_info = self._piece.name if self._piece is not None else "Empty"
        return f"Position({self.file}{self.rank}: {piece_info})"
