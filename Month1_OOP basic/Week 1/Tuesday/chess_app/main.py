"""Mini Project Chương 2 (Mục 10 - Class.md): Hệ thống quản lý Bàn cờ Vua cơ bản.

Kịch bản chạy thử và kiểm thử bằng `assert` cho package `chess_app/`:
- Hợp thành (Composition): `Board` tự tạo và quản lý đủ 64 `Position`.
- Tụ hợp (Aggregation): `Position` chứa 0 hoặc 1 `Piece`; quân cờ bị ăn vẫn tồn tại độc lập.
- Đóng gói (`_non_public`) & Chú thích kiểu đầy đủ (Type hints).

Cách chạy:
- Từ thư mục `Tuesday/`: `python -m chess_app.main`
- Hoặc chạy trực tiếp: `python chess_app/main.py`
"""

from __future__ import annotations

import sys
from pathlib import Path

# Hỗ trợ chạy trực tiếp `python chess_app/main.py` bên cạnh `python -m chess_app.main`
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from chess_app.board import Board
from chess_app.piece import Piece


def run_demo() -> None:
    """Khởi tạo bàn cờ, di chuyển quân cờ, ăn quân và kiểm chứng bằng `assert`."""
    # 1. Tạo bàn cờ (Hợp thành 64 đối tượng Position)
    board = Board()
    assert len(board.positions) == 64

    # 2. Tạo các quân cờ và đặt lên bàn cờ (Tụ hợp Position <-> Piece)
    white_king = Piece(name="White King", color="white")
    white_rook = Piece(name="White Rook", color="white")
    black_queen = Piece(name="Black Queen", color="black")
    black_king = Piece(name="Black King", color="black")

    board.place_piece(("e", 1), white_king)
    board.place_piece(("a", 1), white_rook)
    board.place_piece(("d", 8), black_queen)
    board.place_piece(("e", 8), black_king)

    print("=== TRẠNG THÁI BÀN CỜ BAN ĐẦU ===")
    print(board.render())

    # 3. Di chuyển quân White King từ e1 -> e2
    board.move_piece(("e", 1), ("e", 2))
    assert board.get_position(("e", 1)).get_piece() is None
    assert board.get_position(("e", 2)).get_piece() is white_king

    # 4. Di chuyển quân Black Queen từ d8 -> d4, sau đó White Rook di chuyển a1 -> d1 -> d4 (ăn Black Queen)
    board.move_piece(("d", 8), ("d", 4))
    assert board.get_position(("d", 8)).get_piece() is None
    assert board.get_position(("d", 4)).get_piece() is black_queen

    board.move_piece(("a", 1), ("d", 1))
    assert board.get_position(("a", 1)).get_piece() is None
    assert board.get_position(("d", 1)).get_piece() is white_rook

    board.move_piece(("d", 1), ("d", 4))
    assert board.get_position(("d", 1)).get_piece() is None
    assert board.get_position(("d", 4)).get_piece() is white_rook

    # Kiểm chứng Tụ hợp (Aggregation): Black Queen bị ăn rời khỏi Position nhưng vẫn tồn tại
    assert board.get_captured_pieces() == [black_queen]

    print("\n=== TRẠNG THÁI BÀN CỜ SAU KHI DI CHUYỂN & ĂN QUÂN ===")
    print(board.render())
    print("\nQuân cờ đã bị ăn:", board.get_captured_pieces())

    # 5. Kiểm tra các tình huống lỗi (di chuyển ô trống, ăn quân cùng màu, tọa độ ngoài bàn cờ)
    for case_name, action in [
        ("Di chuyển từ ô trống", lambda: board.move_piece(("h", 5), ("h", 6))),
        ("Ăn quân cùng màu", lambda: board.move_piece(("d", 4), ("e", 2))),
        ("Tọa độ ngoài bàn cờ", lambda: board.move_piece(("z", 9), ("a", 1))),
    ]:
        try:
            action()
            raise AssertionError(f"Mong đợi ValueError cho trường hợp: {case_name}")
        except ValueError as err:
            print(f"[OK] {case_name} -> ValueError: {err}")

    print("\nMini Project (chess_app): Tất cả kiểm thử đều đạt!")


if __name__ == "__main__":
    run_demo()
