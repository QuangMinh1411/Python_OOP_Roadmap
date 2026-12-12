"""Giao diện dòng lệnh (CLI) cho ứng dụng Quản lý Todo List (`todo_app`)."""

from __future__ import annotations

from collections.abc import Callable
from functools import reduce
from operator import and_

from ..filters import (
    KeywordFilter,
    OverdueFilter,
    PriorityFilter,
    StatusFilter,
    TagFilter,
    TaskFilter,
)
from ..models import Priority, Task, TaskList, TaskStatus


class TodoCLI:
    """Lớp điều khiển vòng lặp tương tác dòng lệnh cho `TaskList`."""

    def __init__(
        self,
        task_list: TaskList | None = None,
        *,
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[[str], None] = print,
    ) -> None:
        self._task_list: TaskList = task_list if task_list is not None else TaskList()
        self._input: Callable[[str], str] = input_fn
        self._output: Callable[[str], None] = output_fn

    def run(self) -> None:
        """Chạy vòng lặp menu chính của ứng dụng CLI."""
        self._output(f"\nChào mừng đến với Ứng dụng Quản lý Todo List ({self._task_list.name})!")
        while True:
            self._show_menu()
            try:
                choice = self._input("Chọn chức năng (0-7): ").strip()
            except (EOFError, KeyboardInterrupt):
                self._output("\nĐã thoát ứng dụng. Hẹn gặp lại!")
                break

            if choice == "0":
                self._output("Đã thoát ứng dụng. Hẹn gặp lại!")
                break
            elif choice == "1":
                self._handle_list()
            elif choice == "2":
                self._handle_add()
            elif choice == "3":
                self._handle_change_status()
            elif choice == "4":
                self._handle_update()
            elif choice == "5":
                self._handle_filter()
            elif choice == "6":
                self._handle_summary()
            elif choice == "7":
                self._handle_delete()
            else:
                self._output("[!] Lựa chọn không hợp lệ. Vui lòng nhập số từ 0 đến 7.")

    def _show_menu(self) -> None:
        self._output(f"\n{'=' * 62}")
        self._output(f" {self._task_list.name.upper()} (Tổng số công việc: {self._task_list.count()})")
        self._output(f"{'=' * 62}")
        self._output(" 1. Xem tất cả công việc")
        self._output(" 2. Thêm công việc mới")
        self._output(" 3. Cập nhật trạng thái (bắt đầu / hoàn thành / hủy / mở lại)")
        self._output(" 4. Chỉnh sửa thông tin công việc")
        self._output(" 5. Lọc công việc (trạng thái, ưu tiên, từ khóa, nhãn, quá hạn)")
        self._output(" 6. Xem thống kê theo trạng thái")
        self._output(" 7. Xóa công việc")
        self._output(" 0. Thoát")
        self._output(f"{'-' * 62}")

    def _render_tasks(self, tasks: list[Task], heading: str) -> None:
        self._output(f"\n--- {heading} ({len(tasks)} công việc) ---")
        if not tasks:
            self._output("  (Danh sách trống)")
            return

        header = (
            f"{'ID':<4} | {'Trạng thái':<12} | {'Ưu tiên':<10} | "
            f"{'Hạn':<12} | {'Tiêu đề':<26} | {'Nhãn'}"
        )
        self._output(header)
        self._output("-" * max(len(header) + 12, 96))
        for task in tasks:
            due_text = task.due_date.isoformat() if task.due_date else "-"
            if task.is_overdue():
                due_text = f"{due_text}!"
            tags_text = ", ".join(task.tags) if task.tags else "-"
            self._output(
                f"{task.task_id:<4} | {task.status.label:<12} | {task.priority.label:<10} | "
                f"{due_text:<12} | {task.title:<26} | {tags_text}"
            )

    def _prompt_task_id(self, prompt: str) -> int | None:
        raw = self._input(prompt).strip()
        try:
            task_id = int(raw)
        except ValueError:
            self._output(f"[Lỗi] Mã công việc không hợp lệ: {raw!r}. Vui lòng nhập số nguyên dương.")
            return None
        if task_id <= 0:
            self._output("[Lỗi] Mã công việc phải lớn hơn 0.")
            return None
        return task_id

    def _handle_list(self) -> None:
        sort_by = (
            self._input("Sắp xếp theo (id/priority/due_date/status/title) [mặc định: priority]: ")
            .strip()
            .lower()
            or "priority"
        )
        try:
            tasks = self._task_list.list_tasks(sort_by=sort_by)
        except ValueError as err:
            self._output(f"[Lỗi] {err}")
            return
        self._render_tasks(tasks, f"Danh sách công việc (sắp xếp theo {sort_by})")

    def _handle_add(self) -> None:
        self._output("\n--- Thêm công việc mới ---")
        title = self._input("Tiêu đề (*): ")
        description = self._input("Mô tả (Enter để bỏ qua): ")
        raw_priority = self._input("Độ ưu tiên (low/medium/high/urgent hoặc 1-4) [medium]: ").strip()
        raw_due_date = self._input("Ngày hạn YYYY-MM-DD (Enter để bỏ qua): ").strip()
        raw_tags = self._input("Nhãn cách nhau bằng dấu phẩy (Enter để bỏ qua): ").strip()

        try:
            priority = Priority.from_str(raw_priority) if raw_priority else Priority.MEDIUM
            tags = [t for t in raw_tags.split(",") if t.strip()] if raw_tags else None
            task = self._task_list.add_task(
                title,
                description=description,
                priority=priority,
                due_date=raw_due_date or None,
                tags=tags,
            )
            self._output(f"[OK] Đã thêm công việc: {task}")
        except (TypeError, ValueError) as err:
            self._output(f"[Lỗi] {err}")

    def _handle_change_status(self) -> None:
        task_id = self._prompt_task_id("Nhập mã ID công việc: ")
        if task_id is None:
            return

        action = (
            self._input("Hành động (start / complete / cancel / reopen): ").strip().lower()
        )
        actions: dict[str, Callable[[int], Task]] = {
            "start": self._task_list.start_task,
            "complete": self._task_list.complete_task,
            "cancel": self._task_list.cancel_task,
            "reopen": self._task_list.reopen_task,
        }
        handler = actions.get(action)
        if handler is None:
            self._output("[Lỗi] Hành động không hợp lệ. Chọn: start, complete, cancel hoặc reopen.")
            return

        try:
            updated = handler(task_id)
            self._output(f"[OK] Đã cập nhật trạng thái: {updated}")
        except (LookupError, ValueError) as err:
            self._output(f"[Lỗi] {err}")

    def _handle_update(self) -> None:
        task_id = self._prompt_task_id("Nhập mã ID công việc cần sửa: ")
        if task_id is None:
            return

        try:
            existing = self._task_list.get_task(task_id)
        except LookupError as err:
            self._output(f"[Lỗi] {err}")
            return

        self._output(f"Công việc hiện tại: {existing}")
        self._output("(Nhấn Enter để giữ nguyên; nhập '-' ở Ngày hạn để xóa hạn)")

        new_title = self._input(f"Tiêu đề mới [{existing.title}]: ").strip() or None
        new_desc_raw = self._input(f"Mô tả mới [{existing.description or '-'}]: ")
        new_desc = new_desc_raw if new_desc_raw != "" else None
        raw_priority = self._input(
            f"Ưu tiên mới (low/medium/high/urgent) [{existing.priority.name.lower()}]: "
        ).strip()
        raw_due = self._input(
            f"Ngày hạn mới YYYY-MM-DD [{existing.due_date.isoformat() if existing.due_date else '-'}]: "
        ).strip()
        raw_tags = self._input(
            f"Nhãn mới (phân tách bằng ',') [{', '.join(existing.tags) or '-'}]: "
        ).strip()

        try:
            new_priority = Priority.from_str(raw_priority) if raw_priority else None
            clear_due = raw_due == "-"
            new_due = None if (not raw_due or clear_due) else raw_due
            new_tags = [t for t in raw_tags.split(",") if t.strip()] if raw_tags else None

            updated = self._task_list.update_task(
                task_id,
                title=new_title,
                description=new_desc,
                priority=new_priority,
                due_date=new_due,
                clear_due_date=clear_due,
                tags=new_tags,
            )
            self._output(f"[OK] Đã cập nhật: {updated}")
        except (LookupError, TypeError, ValueError) as err:
            self._output(f"[Lỗi] {err}")

    def _handle_filter(self) -> None:
        self._output("\n--- Bộ lọc tổ hợp (Enter để bỏ qua tiêu chí đó) ---")
        raw_status = self._input("Trạng thái (todo/in_progress/done/cancelled): ").strip()
        raw_min_prio = self._input("Ưu tiên tối thiểu (low/medium/high/urgent hoặc 1-4): ").strip()
        raw_keyword = self._input("Từ khóa (tìm trong tiêu đề, mô tả, nhãn): ").strip()
        raw_tag = self._input("Nhãn chính xác (tag): ").strip()
        raw_overdue = self._input("Chỉ xem công việc quá hạn? (y/n) [n]: ").strip().lower()

        criteria: list[TaskFilter] = []
        try:
            if raw_status:
                criteria.append(StatusFilter(TaskStatus.from_str(raw_status)))
            if raw_min_prio:
                criteria.append(PriorityFilter(min_priority=Priority.from_str(raw_min_prio)))
            if raw_keyword:
                criteria.append(KeywordFilter(raw_keyword))
            if raw_tag:
                criteria.append(TagFilter(raw_tag))
            if raw_overdue == "y":
                criteria.append(OverdueFilter())
        except ValueError as err:
            self._output(f"[Lỗi] {err}")
            return

        if not criteria:
            tasks = self._task_list.list_tasks(sort_by="priority")
            self._render_tasks(tasks, "Tất cả công việc (chưa chọn tiêu chí lọc)")
            return

        combined_filter = reduce(and_, criteria)
        matched = self._task_list.filter_tasks(combined_filter, sort_by="priority")
        self._render_tasks(matched, "Kết quả lọc công việc")

    def _handle_summary(self) -> None:
        counts = self._task_list.summary()
        overdue_count = len(self._task_list.filter_tasks(OverdueFilter()))
        self._output(f"\n--- Thống kê: {self._task_list.name} ---")
        for status in TaskStatus:
            self._output(f"  - {status.label:<12}: {counts[status]}")
        self._output(f"  - {'Quá hạn':<12}: {overdue_count}")
        self._output(f"  - {'Tổng cộng':<12}: {self._task_list.count()}")

    def _handle_delete(self) -> None:
        task_id = self._prompt_task_id("Nhập mã ID công việc cần xóa: ")
        if task_id is None:
            return

        try:
            existing = self._task_list.get_task(task_id)
        except LookupError as err:
            self._output(f"[Lỗi] {err}")
            return

        confirm = self._input(f"Xác nhận xóa #{existing.task_id} '{existing.title}'? (y/n): ").strip().lower()
        if confirm != "y":
            self._output("Đã hủy thao tác xóa.")
            return

        removed = self._task_list.remove_task(task_id)
        self._output(f"[OK] Đã xóa công việc: #{removed.task_id} '{removed.title}'")
