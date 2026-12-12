"""Các kiểu liệt kê (Enum) cho trạng thái và mức độ ưu tiên của công việc."""

from __future__ import annotations

from enum import Enum, IntEnum


class TaskStatus(str, Enum):
    """Trạng thái vòng đời của một công việc (`Task`)."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    CANCELLED = "cancelled"

    @property
    def label(self) -> str:
        """Nhãn hiển thị tiếng Việt cho trạng thái."""
        labels = {
            TaskStatus.TODO: "Cần làm",
            TaskStatus.IN_PROGRESS: "Đang làm",
            TaskStatus.DONE: "Hoàn thành",
            TaskStatus.CANCELLED: "Đã hủy",
        }
        return labels[self]

    @classmethod
    def from_str(cls, raw: str) -> TaskStatus:
        """Chuyển chuỗi đầu vào (không phân biệt hoa/thường) thành `TaskStatus`."""
        normalized = raw.strip().lower().replace("-", "_").replace(" ", "_")
        for member in cls:
            if normalized in (member.value, member.name.lower()):
                return member
        valid = ", ".join(m.value for m in cls)
        raise ValueError(f"Trạng thái không hợp lệ: {raw!r}. Chọn một trong: {valid}.")


class Priority(IntEnum):
    """Mức độ ưu tiên của công việc (giá trị số lớn hơn nghĩa là ưu tiên cao hơn)."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4

    @property
    def label(self) -> str:
        """Nhãn hiển thị tiếng Việt cho độ ưu tiên."""
        labels = {
            Priority.LOW: "Thấp",
            Priority.MEDIUM: "Trung bình",
            Priority.HIGH: "Cao",
            Priority.URGENT: "Khẩn cấp",
        }
        return labels[self]

    @classmethod
    def from_str(cls, raw: str) -> Priority:
        """Chuyển tên (`low`..`urgent`) hoặc số (`1`..`4`) thành `Priority`."""
        normalized = raw.strip().lower()
        for member in cls:
            if normalized in (member.name.lower(), str(member.value)):
                return member
        valid = ", ".join(f"{m.name.lower()}({m.value})" for m in cls)
        raise ValueError(f"Độ ưu tiên không hợp lệ: {raw!r}. Chọn một trong: {valid}.")
