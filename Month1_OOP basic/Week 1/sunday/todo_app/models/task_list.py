"""Mô-đun định nghĩa `TaskList` quản lý tập hợp các `Task` theo quan hệ Hợp thành."""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date
from typing import Any

from ..filters.base import TaskFilter
from ..utils.validators import validate_non_empty_text, validate_task_id
from .enums import Priority, TaskStatus
from .task import Task

_STATUS_SORT_ORDER: dict[TaskStatus, int] = {
    TaskStatus.IN_PROGRESS: 0,
    TaskStatus.TODO: 1,
    TaskStatus.DONE: 2,
    TaskStatus.CANCELLED: 3,
}


class TaskList:
    """Danh sách quản lý các công việc (`Task`) theo quan hệ Hợp thành (Composition).

    - Đóng gói trạng thái nội bộ `_tasks` và bộ sinh mã `_next_id` theo quy ước `_non_public`.
    - Hỗ trợ lọc linh hoạt qua giao diện `TaskFilter` (tuân thủ DIP & OCP).
    """

    def __init__(self, name: str = "Danh sách công việc") -> None:
        self.name: str = validate_non_empty_text(name, "Tên danh sách công việc")
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(
        self,
        title: str,
        *,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        due_date: date | str | None = None,
        tags: Iterable[str] | None = None,
    ) -> Task:
        """Tạo mới và thêm một `Task` với mã `task_id` tự tăng vào danh sách."""
        task = Task(
            task_id=self._next_id,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            tags=tags,
        )
        self._tasks[task.task_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        """Lấy công việc theo `task_id` (ném `LookupError` nếu không tồn tại)."""
        valid_id = validate_task_id(task_id)
        task = self._tasks.get(valid_id)
        if task is None:
            raise LookupError(f"Không tìm thấy công việc có mã #{valid_id}.")
        return task

    def update_task(
        self,
        task_id: int,
        *,
        title: str | None = None,
        description: str | None = None,
        priority: Priority | None = None,
        due_date: date | str | None = None,
        clear_due_date: bool = False,
        tags: Iterable[str] | None = None,
    ) -> Task:
        """Tìm công việc theo `task_id` và cập nhật thông tin."""
        task = self.get_task(task_id)
        task.update(
            title=title,
            description=description,
            priority=priority,
            due_date=due_date,
            clear_due_date=clear_due_date,
            tags=tags,
        )
        return task

    def remove_task(self, task_id: int) -> Task:
        """Xóa và trả về công việc theo `task_id`."""
        valid_id = validate_task_id(task_id)
        if valid_id not in self._tasks:
            raise LookupError(f"Không tìm thấy công việc có mã #{valid_id}.")
        return self._tasks.pop(valid_id)

    def start_task(self, task_id: int) -> Task:
        """Chuyển công việc sang trạng thái `IN_PROGRESS`."""
        task = self.get_task(task_id)
        task.start()
        return task

    def complete_task(self, task_id: int) -> Task:
        """Đánh dấu công việc hoàn thành (`DONE`)."""
        task = self.get_task(task_id)
        task.complete()
        return task

    def cancel_task(self, task_id: int) -> Task:
        """Hủy công việc (`CANCELLED`)."""
        task = self.get_task(task_id)
        task.cancel()
        return task

    def reopen_task(self, task_id: int) -> Task:
        """Mở lại công việc đã hoàn thành hoặc đã hủy về `TODO`."""
        task = self.get_task(task_id)
        task.reopen()
        return task

    def filter_tasks(self, task_filter: TaskFilter, *, sort_by: str = "priority") -> list[Task]:
        """Lọc toàn bộ công việc thỏa mãn `task_filter` và sắp xếp theo `sort_by`."""
        if not isinstance(task_filter, TaskFilter):
            raise TypeError("`task_filter` phải kế thừa từ TaskFilter.")
        matched = [task for task in self._tasks.values() if task_filter.matches(task)]
        return self._sort_tasks(matched, sort_by=sort_by)

    def list_tasks(self, *, sort_by: str = "id") -> list[Task]:
        """Trả về bản sao danh sách toàn bộ công việc đã sắp xếp."""
        return self._sort_tasks(list(self._tasks.values()), sort_by=sort_by)

    def summary(self) -> dict[TaskStatus, int]:
        """Thống kê số lượng công việc theo từng `TaskStatus`."""
        counts: dict[TaskStatus, int] = {status: 0 for status in TaskStatus}
        for task in self._tasks.values():
            counts[task.status] += 1
        return counts

    def count(self) -> int:
        return len(self._tasks)

    def _sort_tasks(self, tasks: list[Task], *, sort_by: str) -> list[Task]:
        key_funcs: dict[str, Any] = {
            "id": lambda t: t.task_id,
            "priority": lambda t: (-int(t.priority), t.due_date or date.max, t.task_id),
            "due_date": lambda t: (t.due_date is None, t.due_date or date.max, -int(t.priority), t.task_id),
            "status": lambda t: (_STATUS_SORT_ORDER[t.status], -int(t.priority), t.task_id),
            "title": lambda t: (t.title.lower(), t.task_id),
        }
        if sort_by not in key_funcs:
            valid = ", ".join(key_funcs.keys())
            raise ValueError(f"Tiêu chí sắp xếp không hỗ trợ: {sort_by!r}. Chọn một trong: {valid}.")
        return sorted(tasks, key=key_funcs[sort_by])

    def __len__(self) -> int:
        return len(self._tasks)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, tasks={len(self._tasks)})"
