"""Điểm vào (entry point) cho ứng dụng CLI Quản lý Danh bạ (`contact_app`).

Cách chạy:
- Chạy trực tiếp:
    python contact_app/main.py
- Chạy theo dạng module (từ thư mục `saturday/`):
    python -m contact_app.main
"""

from __future__ import annotations

import sys
from pathlib import Path

# Hỗ trợ chạy trực tiếp `python contact_app/main.py` bên cạnh `python -m contact_app.main`
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from contact_app.models import ContactBook
from contact_app.ui import ContactBookCLI


def main() -> None:
    """Khởi tạo sổ danh bạ và chạy giao diện CLI tương tác."""
    book = ContactBook("Danh bạ cá nhân")
    cli = ContactBookCLI(book)
    cli.run()


if __name__ == "__main__":
    main()
