"""Hệ thống bộ lọc công việc theo Specification Pattern (`TaskFilter`).

Áp dụng nguyên lý SOLID (`OOP Design.md` - Mục 1.6):
- **ISP & DIP:** `TaskList.filter_tasks()` chỉ phụ thuộc giao diện nhỏ gọn `TaskFilter.matches(task)`.
- **OCP:** Mở rộng tiêu chí lọc mới hoặc tổ hợp bộ lọc bằng `&` (AND), `|` (OR), `~` (NOT)
  mà không phải sửa mã nguồn của `TaskList`.
- **LSP:** Mọi bộ lọc con và bộ lọc tổ hợp đều thay thế hoàn toàn được cho `TaskFilter`.
"""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date

from ..models.enums import Priority, TaskStatus
from ..models.task import Task
from ..utils.validators import normalize_tag, parse_due_date
from .base import TaskFilter


class StatusFilter(TaskFilter):
    """Lọc công việc thuộc một hoặc nhiều trạng thái chỉ định."""

    def __init__(self, *statuses: TaskStatus) -> None:
        if not statuses:
            raise ValueError("Cần chỉ định ít nhất một trạng thái cho StatusFilter.")
        for status in statuses:
            if not isinstance(status, TaskStatus):
                raise TypeError("Mỗi trạng thái phải thuộc enum TaskStatus.")
        self._statuses: frozenset[TaskStatus] = frozenset(statuses)

    def matches(self, task: Task) -> bool:
        return task.status in self._statuses


class PriorityFilter(TaskFilter):
    """Lọc công việc theo mức ưu tiên tối thiểu (`min_priority`) hoặc tập mức ưu tiên cụ thể."""

    def __init__(
        self,
        *,
        min_priority: Priority | None = None,
        exact_priorities: Iterable[Priority] | None = None,
    ) -> None:
        if min_priority is None and exact_priorities is None:
            raise ValueError("Cần truyền `min_priority` hoặc `exact_priorities`.")
        if min_priority is not None and not isinstance(min_priority, Priority):
            raise TypeError("`min_priority` phải thuộc enum Priority.")

        exact_set: frozenset[Priority] | None = None
        if exact_priorities is not None:
            items = list(exact_priorities)
            if not items:
                raise ValueError("`exact_priorities` không được rỗng.")
            for p in items:
                if not isinstance(p, Priority):
                    raise TypeError("Mỗi phần tử trong `exact_priorities` phải thuộc enum Priority.")
            exact_set = frozenset(items)

        self._min_priority: Priority | None = min_priority
        self._exact_priorities: frozenset[Priority] | None = exact_set

    def matches(self, task: Task) -> bool:
        if self._min_priority is not None and task.priority < self._min_priority:
            return False
        if self._exact_priorities is not None and task.priority not in self._exact_priorities:
            return False
        return True


class KeywordFilter(TaskFilter):
    """Lọc công việc theo từ khóa (không phân biệt hoa/thường) trên tiêu đề, mô tả và nhãn."""

    def __init__(self, keyword: str) -> None:
        self._query: str = keyword.strip().lower()

    def matches(self, task: Task) -> bool:
        if not self._query:
            return True
        if self._query in task.title.lower() or self._query in task.description.lower():
            return True
        return any(self._query in tag for tag in task.tags)


class TagFilter(TaskFilter):
    """Lọc công việc có gắn một nhãn cụ thể (không phân biệt hoa/thường)."""

    def __init__(self, tag: str) -> None:
        self._tag: str = normalize_tag(tag)

    def matches(self, task: Task) -> bool:
        return self._tag in task.tags


class OverdueFilter(TaskFilter):
    """Lọc các công việc đang quá hạn so với `reference_date` (mặc định là hôm nay)."""

    def __init__(self, reference_date: date | None = None) -> None:
        self._reference_date: date | None = reference_date

    def matches(self, task: Task) -> bool:
        return task.is_overdue(self._reference_date)


class DueBeforeFilter(TaskFilter):
    """Lọc công việc có ngày hạn nằm trước (hoặc đúng bằng) `deadline`."""

    def __init__(self, deadline: date | str, *, inclusive: bool = True) -> None:
        parsed = parse_due_date(deadline)
        if parsed is None:
            raise ValueError("Ngày mốc `deadline` không được để trống.")
        self._deadline: date = parsed
        self._inclusive: bool = inclusive

    def matches(self, task: Task) -> bool:
        if task.due_date is None:
            return False
        if self._inclusive:
            return task.due_date <= self._deadline
        return task.due_date < self._deadline
