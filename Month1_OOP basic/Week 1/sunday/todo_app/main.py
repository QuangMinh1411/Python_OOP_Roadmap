"""Điểm vào (entry point) cho ứng dụng CLI Quản lý Todo List (`todo_app`).

Cách chạy:
- Chạy trực tiếp:
    python todo_app/main.py
- Chạy theo dạng module (từ thư mục `sunday/`):
    python -m todo_app.main
"""

from __future__ import annotations

import sys
from pathlib import Path

# Hỗ trợ chạy trực tiếp `python todo_app/main.py` bên cạnh `python -m todo_app.main`
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from todo_app.models import TaskList
from todo_app.ui import TodoCLI


def main() -> None:
    """Khởi tạo danh sách công việc và chạy giao diện CLI tương tác."""
    task_list = TaskList("Danh sách công việc")
    cli = TodoCLI(task_list)
    cli.run()


if __name__ == "__main__":
    main()
