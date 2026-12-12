"""Giao diện trừu tượng `TaskFilter` và các bộ lọc tổ hợp logic (`&`, `|`, `~`).

Tách riêng mô-đun `base.py` (không phụ thuộc runtime vào `models/`) giúp đồ thị import
giữa `models/` và `filters/` hoàn toàn không có vòng lặp (acyclic).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..models.task import Task


class TaskFilter(ABC):
    """Giao diện trừu tượng cho mọi bộ lọc áp dụng lên `Task` (ISP / DIP / OCP / LSP)."""

    @abstractmethod
    def matches(self, task: Task) -> bool:
        """Trả về `True` nếu `task` thỏa mãn tiêu chí của bộ lọc."""

    def __and__(self, other: TaskFilter) -> TaskFilter:
        if not isinstance(other, TaskFilter):
            return NotImplemented
        return AndFilter(self, other)

    def __or__(self, other: TaskFilter) -> TaskFilter:
        if not isinstance(other, TaskFilter):
            return NotImplemented
        return OrFilter(self, other)

    def __invert__(self) -> TaskFilter:
        return NotFilter(self)


class AndFilter(TaskFilter):
    """Tổ hợp hai bộ lọc theo phép VÀ (AND)."""

    def __init__(self, left: TaskFilter, right: TaskFilter) -> None:
        self._left = left
        self._right = right

    def matches(self, task: Task) -> bool:
        return self._left.matches(task) and self._right.matches(task)


class OrFilter(TaskFilter):
    """Tổ hợp hai bộ lọc theo phép HOẶC (OR)."""

    def __init__(self, left: TaskFilter, right: TaskFilter) -> None:
        self._left = left
        self._right = right

    def matches(self, task: Task) -> bool:
        return self._left.matches(task) or self._right.matches(task)


class NotFilter(TaskFilter):
    """Phủ định kết quả của một bộ lọc (NOT)."""

    def __init__(self, inner: TaskFilter) -> None:
        self._inner = inner

    def matches(self, task: Task) -> bool:
        return not self._inner.matches(task)
