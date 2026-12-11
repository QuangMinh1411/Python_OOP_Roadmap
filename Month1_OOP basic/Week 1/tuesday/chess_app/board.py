"""Mô-đun `board.py` thuộc package `chess_app`: định nghĩa lớp `Board`.

Trong mô hình UML (Figure 2.2 & 2.3 - Class.md):
- `Board` có quan hệ Hợp thành (Composition, hình thoi đặc) với đúng 64 đối tượng `Position`.
- Toàn bộ 64 `Position` được tạo ra và kiểm soát vòng đời bên trong `Board.__init__()`.
"""

from __future__ import annotations

from chess_app.piece import Piece
from chess_app.position import VALID_FILES, VALID_RANKS, Position

Coordinate = tuple[str, int]


class Board:
    """Quản lý bàn cờ vua 8x8 gồm 64 ô `Position` và thao tác di chuyển quân cờ."""

    def __init__(self) -> None:
        """Khởi tạo bàn cờ trống bằng cách hợp thành đủ 64 đối tượng `Position`."""
        self.positions: dict[Coordinate, Position] = {
            (file, rank): Position(file, rank)
            for file in VALID_FILES
            for rank in VALID_RANKS
        }
        self._captured_pieces: list[Piece] = []

    def get_position(self, coord: Coordinate) -> Position:
        """Lấy đối tượng `Position` tại tọa độ `(file, rank)`."""
        normalized_coord: Coordinate = (coord[0].strip().lower(), coord[1])
        if normalized_coord not in self.positions:
            raise ValueError(f"Tọa độ {coord!r} không tồn tại trên bàn cờ 8x8.")
        return self.positions[normalized_coord]

    def place_piece(self, coord: Coordinate, piece: Piece) -> None:
        """Đặt một quân cờ vào ô chỉ định trên bàn cờ."""
        position = self.get_position(coord)
        position.place_piece(piece)

    def move_piece(self, from_pos: Coordinate, to_pos: Coordinate) -> None:
        """Di chuyển quân cờ từ `from_pos` sang `to_pos`.

        Args:
            from_pos: Tọa độ ô xuất phát, ví dụ `('e', 2)`.
            to_pos: Tọa độ ô đích, ví dụ `('e', 4)`.

        Raises:
            ValueError: Nếu tọa độ không hợp lệ, `from_pos == to_pos`, ô xuất phát
                không có quân cờ, hoặc ô đích đang chứa quân cờ cùng màu.
        """
        source = self.get_position(from_pos)
        target = self.get_position(to_pos)

        if source is target:
            raise ValueError("Ô xuất phát và ô đích không được trùng nhau.")

        moving_piece = source.get_piece()
        if moving_piece is None:
            raise ValueError(f"Không có quân cờ nào tại ô {source.file}{source.rank}.")

        target_piece = target.get_piece()
        if target_piece is not None and target_piece.color == moving_piece.color:
            raise ValueError(
                f"Không thể di chuyển tới ô {target.file}{target.rank} đang có quân cùng màu ({target_piece.name})."
            )

        source.remove_piece()
        captured = target.place_piece(moving_piece)
        if captured is not None:
            self._captured_pieces.append(captured)

    def get_captured_pieces(self) -> list[Piece]:
        """Trả về bản sao danh sách các quân cờ đã bị ăn (vẫn tồn tại độc lập - Aggregation)."""
        return list(self._captured_pieces)

    def render(self) -> str:
        """Vẽ bàn cờ 8x8 dạng văn bản để dễ quan sát trạng thái các quân cờ."""
        lines: list[str] = ["   a  b  c  d  e  f  g  h"]
        for rank in reversed(VALID_RANKS):
            row_cells: list[str] = []
            for file in VALID_FILES:
                piece = self.positions[(file, rank)].get_piece()
                cell = piece.short_code() if piece is not None else ".."
                row_cells.append(cell)
            lines.append(f"{rank}  " + " ".join(row_cells) + f"  {rank}")
        lines.append("   a  b  c  d  e  f  g  h")
        return "\n".join(lines)
