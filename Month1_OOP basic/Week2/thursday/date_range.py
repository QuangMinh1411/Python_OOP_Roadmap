"""Bài thực hành Week 2 - Thursday: Lớp `DateRange` đảm bảo bất biến `start_date <= end_date`.

Tham chiếu:
- `Class.md` (Chương 2): Khởi tạo đầy đủ trạng thái hợp lệ trong `__init__`, dùng quy ước
  thuộc tính nội bộ `_start_date`, `_end_date` để bảo vệ trạng thái đối tượng.
- `when_to_use_object_oriented_programming.md` (Chương 5 - Mục 5.2 & 5.4):
  - Dùng `@property` kèm setter cho `start_date` và `end_date` để giữ giao diện truy cập
    trực tiếp kiểu Pythonic nhưng vẫn kiểm tra bất biến `start_date <= end_date` mọi lúc.
  - Dùng `@property` chỉ đọc (`duration`, `days`) để tính toán lười (lazy computation).
"""

from __future__ import annotations

from datetime import date, datetime, timedelta


def _validate_date(value: object, field_name: str) -> date:
    """Kiểm tra giá trị là `datetime.date` thuần túy (loại trừ `datetime.datetime`)."""
    # `datetime` là lớp con của `date` trong Python nên cần loại trừ tường minh
    # để tránh lỗi `TypeError` khi so sánh trực tiếp giữa `date` và `datetime`.
    if isinstance(value, datetime) or not isinstance(value, date):
        raise TypeError(
            f"{field_name} phải là kiểu datetime.date, nhận được: {type(value).__name__}"
        )
    return value


def _validate_range(start_date: date, end_date: date) -> None:
    """Đảm bảo bất biến `start_date <= end_date`."""
    if start_date > end_date:
        raise ValueError(
            f"start_date ({start_date.isoformat()}) không được lớn hơn "
            f"end_date ({end_date.isoformat()})."
        )


class DateRange:
    """Khoảng thời gian theo ngày, luôn đảm bảo `start_date <= end_date` ở mọi thời điểm."""

    def __init__(self, start_date: date, end_date: date) -> None:
        valid_start = _validate_date(start_date, "start_date")
        valid_end = _validate_date(end_date, "end_date")
        _validate_range(valid_start, valid_end)
        self._start_date = valid_start
        self._end_date = valid_end

    @property
    def start_date(self) -> date:
        """Ngày bắt đầu của khoảng thời gian."""
        return self._start_date

    @start_date.setter
    def start_date(self, value: date) -> None:
        valid_start = _validate_date(value, "start_date")
        _validate_range(valid_start, self._end_date)
        self._start_date = valid_start

    @property
    def end_date(self) -> date:
        """Ngày kết thúc của khoảng thời gian."""
        return self._end_date

    @end_date.setter
    def end_date(self, value: date) -> None:
        valid_end = _validate_date(value, "end_date")
        _validate_range(self._start_date, valid_end)
        self._end_date = valid_end

    @property
    def duration(self) -> timedelta:
        """Khoảng chênh lệch thời gian `end_date - start_date` (chỉ đọc)."""
        return self._end_date - self._start_date

    @property
    def days(self) -> int:
        """Số ngày chênh lệch `(end_date - start_date).days` (chỉ đọc, luôn >= 0)."""
        return self.duration.days

    def update(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> None:
        """Cập nhật đồng thời một hoặc cả hai mốc ngày một cách nguyên tử (atomic).

        Hữu ích khi dịch chuyển toàn bộ khoảng ngày sang khoảng mới không giao với khoảng cũ,
        nơi việc gán lẻ `start_date` hoặc `end_date` trước đều có thể vi phạm tạm thời.
        """
        new_start = (
            self._start_date
            if start_date is None
            else _validate_date(start_date, "start_date")
        )
        new_end = (
            self._end_date
            if end_date is None
            else _validate_date(end_date, "end_date")
        )
        _validate_range(new_start, new_end)
        self._start_date = new_start
        self._end_date = new_end

    def contains(self, target: date) -> bool:
        """Kiểm tra một ngày có nằm trong đoạn `[start_date, end_date]` hay không."""
        valid_target = _validate_date(target, "target")
        return self._start_date <= valid_target <= self._end_date

    def overlaps(self, other: DateRange) -> bool:
        """Kiểm tra hai khoảng ngày có giao nhau hay không."""
        if not isinstance(other, DateRange):
            raise TypeError(
                f"other phải là kiểu DateRange, nhận được: {type(other).__name__}"
            )
        return self._start_date <= other._end_date and other._start_date <= self._end_date

    def __contains__(self, target: object) -> bool:
        if isinstance(target, datetime) or not isinstance(target, date):
            return False
        return self._start_date <= target <= self._end_date

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DateRange):
            return NotImplemented
        return (self._start_date, self._end_date) == (other._start_date, other._end_date)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"start_date={self._start_date!r}, end_date={self._end_date!r})"
        )


if __name__ == "__main__":
    # 1. Khởi tạo hợp lệ (bao gồm trường hợp biên start_date == end_date)
    sprint = DateRange(date(2026, 12, 1), date(2026, 12, 14))
    assert sprint.start_date == date(2026, 12, 1)
    assert sprint.end_date == date(2026, 12, 14)
    assert sprint.days == 13
    assert sprint.duration == timedelta(days=13)
    assert date(2026, 12, 7) in sprint
    assert sprint.contains(date(2026, 12, 1))
    assert not sprint.contains(date(2026, 12, 15))

    one_day = DateRange(date(2026, 12, 16), date(2026, 12, 16))
    assert one_day.days == 0

    # 2. Từ chối khởi tạo sai bất biến hoặc sai kiểu
    try:
        DateRange(date(2026, 12, 20), date(2026, 12, 10))
        raise AssertionError("Phải ném ValueError khi start_date > end_date")
    except ValueError as exc:
        print(f"Khởi tạo sai thứ tự -> ValueError: {exc}")

    for bad_value in ("2026-12-01", datetime(2026, 12, 1, 8, 0), None):
        try:
            DateRange(bad_value, date(2026, 12, 10))  # type: ignore[arg-type]
            raise AssertionError("Phải ném TypeError với kiểu không hợp lệ")
        except TypeError as exc:
            print(f"Khởi tạo sai kiểu ({bad_value!r}) -> TypeError: {exc}")

    # 3. Cập nhật hợp lệ và từ chối cập nhật vi phạm (trạng thái cũ vẫn được giữ nguyên)
    sprint.start_date = date(2026, 12, 5)
    sprint.end_date = date(2026, 12, 20)
    assert sprint.days == 15

    try:
        sprint.start_date = date(2026, 12, 25)
        raise AssertionError("Phải ném ValueError khi cập nhật start_date > end_date")
    except ValueError as exc:
        print(f"Cập nhật start_date > end_date -> ValueError: {exc}")
    assert sprint.start_date == date(2026, 12, 5)

    try:
        sprint.end_date = date(2026, 12, 1)
        raise AssertionError("Phải ném ValueError khi cập nhật end_date < start_date")
    except ValueError as exc:
        print(f"Cập nhật end_date < start_date -> ValueError: {exc}")
    assert sprint.end_date == date(2026, 12, 20)

    # 4. Cập nhật đồng thời khi dịch chuyển toàn bộ khoảng sang tháng mới
    sprint.update(start_date=date(2027, 1, 1), end_date=date(2027, 1, 10))
    assert sprint == DateRange(date(2027, 1, 1), date(2027, 1, 10))

    try:
        sprint.update(start_date=date(2027, 2, 10), end_date=date(2027, 2, 1))
        raise AssertionError("Phải ném ValueError khi update cặp ngày sai thứ tự")
    except ValueError:
        pass
    assert sprint == DateRange(date(2027, 1, 1), date(2027, 1, 10))

    # 5. Kiểm tra overlaps và bảo vệ thuộc tính chỉ đọc / không cho xóa
    other = DateRange(date(2027, 1, 5), date(2027, 1, 15))
    disjoint = DateRange(date(2027, 1, 11), date(2027, 1, 20))
    assert sprint.overlaps(other)
    assert not sprint.overlaps(disjoint)

    try:
        del sprint.start_date
        raise AssertionError("Không được phép xóa start_date")
    except AttributeError:
        pass

    print(f"\nTất cả kiểm tra cho {sprint!r} đều đạt!")
