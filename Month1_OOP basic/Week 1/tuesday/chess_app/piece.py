"""Mô-đun `piece.py` thuộc package `chess_app`: định nghĩa lớp `Piece`.

Trong mô hình UML (Figure 2.2 & 2.3 - Class.md):
- `Piece` tồn tại độc lập với `Position` (quan hệ Tụ hợp / Aggregation).
- Khi bị ăn (captured), quân cờ không còn nằm trên ô `Position` nào nữa nhưng đối tượng `Piece` vẫn tồn tại.
"""

from __future__ import annotations

VALID_COLORS: frozenset[str] = frozenset({"white", "black"})


class Piece:
    """Đại diện cho một quân cờ trên bàn cờ vua."""

    def __init__(self, name: str, color: str) -> None:
        """Khởi tạo quân cờ với tên và màu quân.

        Args:
            name: Tên quân cờ (ví dụ: 'White King', 'Black Queen').
            color: Màu quân ('white' hoặc 'black').

        Raises:
            ValueError: Nếu tên rỗng hoặc màu không hợp lệ.
        """
        normalized_name = name.strip()
        normalized_color = color.strip().lower()

        if not normalized_name:
            raise ValueError("Tên quân cờ không được để trống.")
        if normalized_color not in VALID_COLORS:
            raise ValueError(
                f"Màu quân cờ không hợp lệ: {color!r}. Chỉ chấp nhận 'white' hoặc 'black'."
            )

        self.name: str = normalized_name
        self.color: str = normalized_color

    def short_code(self) -> str:
        """Trả về mã viết tắt 2 ký tự để hiển thị trên bàn cờ (ví dụ: 'WK', 'BQ')."""
        color_prefix = "W" if self.color == "white" else "B"
        words = self.name.split()
        role_word = words[-1].lower()
        role_map = {
            "king": "K",
            "queen": "Q",
            "rook": "R",
            "bishop": "B",
            "knight": "N",
            "pawn": "P",
        }
        role_code = role_map.get(role_word, role_word[0].upper())
        return f"{color_prefix}{role_code}"

    def __repr__(self) -> str:
        return f"Piece(name={self.name!r}, color={self.color!r})"
