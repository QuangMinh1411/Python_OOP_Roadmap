"""Package `contact_app`: Ứng dụng CLI Quản lý Danh bạ (`Contact` & `ContactBook`).

Cấu trúc phân tầng theo trách nhiệm (Separation of Concerns):
- `models/`: Mô hình miền (`Contact`, `ContactBook`).
- `ui/`: Giao diện dòng lệnh (`ContactBookCLI`).
- `utils/`: Hàm chuẩn hóa và kiểm tra hợp lệ dữ liệu (`validators`).
"""

from __future__ import annotations

from .models import Contact, ContactBook
from .ui import ContactBookCLI

__all__ = ["Contact", "ContactBook", "ContactBookCLI"]
