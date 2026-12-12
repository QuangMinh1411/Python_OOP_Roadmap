"""Mô-đun định nghĩa thực thể `Task` đại diện cho một công việc trong Todo List."""

from __future__ import annotations

from collections.abc import Iterable
from datetime import date, datetime

from ..utils.validators import (
    normalize_tag,
    normalize_tags,
    parse_due_date,
    validate_non_empty_text,
    validate_task_id,
)
from .enums import Priority, TaskStatus


class Task:
    """Đại diện cho một công việc có trạng thái, độ ưu tiên, hạn hoàn thành và nhãn.

    Đóng gói vòng đời trạng thái (`_status`, `_completed_at`) bằng quy ước `_non_public`
    (`Class.md` - Mục 2.5): mọi chuyển đổi trạng thái phải đi qua `start()`, `complete()`,
    `cancel()`, `reopen()` để đảm bảo quy tắc nghiệp vụ luôn nhất quán.
    """

    def __init__(
        self,
        task_id: int,
        title: str,
        *,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        due_date: date | str | None = None,
        tags: Iterable[str] | None = None,
    ) -> None:
        if not isinstance(priority, Priority):
            raise TypeError("`priority` phải là một giá trị thuộc enum Priority.")

        self._task_id: int = validate_task_id(task_id)
        self.title: str = validate_non_empty_text(title, "Tiêu đề công việc")
        self.description: str = description.strip()
        self.priority: Priority = priority
        self.due_date: date | None = parse_due_date(due_date)
        self._tags: set[str] = normalize_tags(tags)
        self._status: TaskStatus = TaskStatus.TODO
        self._created_at: datetime = datetime.now()
        self._completed_at: datetime | None = None

    @property
    def task_id(self) -> int:
        return self._task_id

    @property
    def status(self) -> TaskStatus:
        return self._status

    @property
    def tags(self) -> tuple[str, ...]:
        """Trả về tuple bất biến các nhãn đã sắp xếp để bảo vệ `_tags` nội bộ."""
        return tuple(sorted(self._tags))

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def completed_at(self) -> datetime | None:
        return self._completed_at

    def is_overdue(self, reference_date: date | None = None) -> bool:
        """Trả về `True` nếu công việc quá hạn và chưa ở trạng thái kết thúc."""
        if self.due_date is None:
            return False
        if self._status in (TaskStatus.DONE, TaskStatus.CANCELLED):
            return False
        today = reference_date if reference_date is not None else date.today()
        return self.due_date < today

    def start(self) -> None:
        """Chuyển công việc từ `TODO` sang `IN_PROGRESS`."""
        if self._status is not TaskStatus.TODO:
            raise ValueError(
                f"Chỉ có thể bắt đầu công việc ở trạng thái '{TaskStatus.TODO.value}' "
                f"(hiện tại: '{self._status.value}')."
            )
        self._status = TaskStatus.IN_PROGRESS

    def complete(self) -> None:
        """Đánh dấu công việc hoàn thành (`DONE`) từ `TODO` hoặc `IN_PROGRESS`."""
        if self._status not in (TaskStatus.TODO, TaskStatus.IN_PROGRESS):
            raise ValueError(
                f"Không thể hoàn thành công việc ở trạng thái '{self._status.value}'."
            )
        self._status = TaskStatus.DONE
        self._completed_at = datetime.now()

    def cancel(self) -> None:
        """Hủy công việc (`CANCELLED`) từ `TODO` hoặc `IN_PROGRESS`."""
        if self._status not in (TaskStatus.TODO, TaskStatus.IN_PROGRESS):
            raise ValueError(
                f"Không thể hủy công việc ở trạng thái '{self._status.value}'."
            )
        self._status = TaskStatus.CANCELLED
        self._completed_at = None

    def reopen(self) -> None:
        """Mở lại công việc đã hoàn thành hoặc đã hủy về trạng thái `TODO`."""
        if self._status not in (TaskStatus.DONE, TaskStatus.CANCELLED):
            raise ValueError(
                f"Chỉ có thể mở lại công việc ở trạng thái 'done' hoặc 'cancelled' "
                f"(hiện tại: '{self._status.value}')."
            )
        self._status = TaskStatus.TODO
        self._completed_at = None

    def update(
        self,
        *,
        title: str | None = None,
        description: str | None = None,
        priority: Priority | None = None,
        due_date: date | str | None = None,
        clear_due_date: bool = False,
        tags: Iterable[str] | None = None,
    ) -> None:
        """Cập nhật nguyên tử các thuộc tính công việc (kiểm tra toàn bộ trước khi ghi)."""
        new_title = (
            validate_non_empty_text(title, "Tiêu đề công việc")
            if title is not None
            else self.title
        )
        new_description = description.strip() if description is not None else self.description

        if priority is not None:
            if not isinstance(priority, Priority):
                raise TypeError("`priority` phải là một giá trị thuộc enum Priority.")
            new_priority = priority
        else:
            new_priority = self.priority

        if clear_due_date:
            new_due_date: date | None = None
        elif due_date is not None:
            new_due_date = parse_due_date(due_date)
        else:
            new_due_date = self.due_date

        new_tags = normalize_tags(tags) if tags is not None else self._tags

        self.title = new_title
        self.description = new_description
        self.priority = new_priority
        self.due_date = new_due_date
        self._tags = new_tags

    def add_tag(self, tag: str) -> None:
        """Thêm một nhãn mới vào công việc."""
        self._tags.add(normalize_tag(tag))

    def remove_tag(self, tag: str) -> None:
        """Xóa một nhãn khỏi công việc (ném `LookupError` nếu nhãn không tồn tại)."""
        cleaned = normalize_tag(tag)
        if cleaned not in self._tags:
            raise LookupError(f"Công việc #{self._task_id} không có nhãn '{cleaned}'.")
        self._tags.remove(cleaned)

    def __str__(self) -> str:
        due_str = self.due_date.isoformat() if self.due_date else "Không hạn"
        tags_str = f" [{', '.join(self.tags)}]" if self._tags else ""
        return (
            f"#{self._task_id} [{self._status.label} | {self.priority.label}] "
            f"{self.title} (Hạn: {due_str}){tags_str}"
        )

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(task_id={self._task_id}, title={self.title!r}, "
            f"priority={self.priority.name}, status={self._status.name}, "
            f"due_date={self.due_date!r}, tags={self.tags!r})"
        )
