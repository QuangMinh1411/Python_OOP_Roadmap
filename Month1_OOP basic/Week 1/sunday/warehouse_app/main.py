"""Điểm vào (entry point) cho ứng dụng CLI Quản lý Xuất/Nhập Kho (`warehouse_app`).

Cách chạy:
- Chạy trực tiếp:
    python warehouse_app/main.py
- Chạy theo dạng module (từ thư mục `sunday/`):
    python -m warehouse_app.main
"""

from __future__ import annotations

import sys
from pathlib import Path

# Hỗ trợ chạy trực tiếp `python warehouse_app/main.py` bên cạnh `python -m warehouse_app.main`
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from warehouse_app.models import Warehouse
from warehouse_app.ui import WarehouseCLI


def main() -> None:
    """Khởi tạo kho hàng và chạy giao diện CLI tương tác."""
    warehouse = Warehouse("Kho hàng chính")
    cli = WarehouseCLI(warehouse)
    cli.run()


if __name__ == "__main__":
    main()
