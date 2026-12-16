"""Bài thực hành Week 2 - Friday: Lớp `DatasetReport` dùng `functools.cached_property`.

Tham chiếu `consider_property_instead_of_refactoring.md` (Chương 6 - Item 45):
- Dùng `functools.cached_property` để tính toán lười (lazy) các thống kê tốn kém trên
  tập dữ liệu lớn (`total`, `mean`, `variance`, `std_dev`, `median`, `summary`) ở lần
  truy cập đầu tiên, sau đó lưu thẳng kết quả vào `instance.__dict__` cho các lần sau.
- Lưu trữ dữ liệu đầu vào dưới dạng `tuple[float, ...]` bất biến để tránh tình trạng danh
  sách gốc bị sửa ngầm khiến giá trị cache bị cũ (stale cache).
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from functools import cached_property
import math
import statistics
import time


def _to_finite_float(value: object) -> float:
    """Chuyển đổi và kiểm tra phần tử là số hữu hạn hợp lệ (loại trừ `bool`, `NaN`, `inf`)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(
            f"Mỗi phần tử trong dataset phải là số (int/float), nhận được: {type(value).__name__}"
        )
    numeric = float(value)
    if not math.isfinite(numeric):
        raise ValueError(f"Giá trị phải là số hữu hạn, nhận được: {value!r}")
    return numeric


@dataclass(frozen=True)
class DatasetSummary:
    """Bản tóm tắt thống kê bất biến của tập dữ liệu."""

    count: int
    total: float
    mean: float
    median: float
    min_value: float
    max_value: float
    variance: float
    std_dev: float


class DatasetReport:
    """Báo cáo thống kê trên tập dữ liệu số lớn với bộ nhớ đệm `functools.cached_property`."""

    def __init__(self, data: Iterable[int | float]) -> None:
        validated = [_to_finite_float(item) for item in data]
        if not validated:
            raise ValueError("Tập dữ liệu không được rỗng.")
        self._data: tuple[float, ...] = tuple(validated)
        self._compute_counts: dict[str, int] = {}

    def _record_compute(self, metric_name: str) -> None:
        """Ghi nhận số lần thực sự tính toán một chỉ số (phục vụ kiểm chứng cache)."""
        self._compute_counts[metric_name] = self._compute_counts.get(metric_name, 0) + 1

    @property
    def data(self) -> tuple[float, ...]:
        """Bản sao bất biến của tập dữ liệu đầu vào (chỉ đọc)."""
        return self._data

    @property
    def compute_counts(self) -> dict[str, int]:
        """Bản sao số lần tính toán thực tế của từng chỉ số (chỉ đọc)."""
        return dict(self._compute_counts)

    @cached_property
    def count(self) -> int:
        """Số lượng phần tử trong tập dữ liệu."""
        self._record_compute("count")
        return len(self._data)

    @cached_property
    def total(self) -> float:
        """Tổng các giá trị trong tập dữ liệu (dùng `math.fsum` hạn chế sai số dấu phẩy động)."""
        self._record_compute("total")
        return math.fsum(self._data)

    @cached_property
    def mean(self) -> float:
        """Giá trị trung bình cộng."""
        self._record_compute("mean")
        return self.total / self.count

    @cached_property
    def min_value(self) -> float:
        """Giá trị nhỏ nhất."""
        self._record_compute("min_value")
        return min(self._data)

    @cached_property
    def max_value(self) -> float:
        """Giá trị lớn nhất."""
        self._record_compute("max_value")
        return max(self._data)

    @cached_property
    def variance(self) -> float:
        """Phương sai tổng thể (population variance)."""
        self._record_compute("variance")
        avg = self.mean
        return math.fsum((x - avg) ** 2 for x in self._data) / self.count

    @cached_property
    def std_dev(self) -> float:
        """Độ lệch chuẩn tổng thể (population standard deviation)."""
        self._record_compute("std_dev")
        return math.sqrt(self.variance)

    @cached_property
    def median(self) -> float:
        """Trung vị (tốn chi phí sắp xếp O(n log n) ở lần tính đầu tiên)."""
        self._record_compute("median")
        return float(statistics.median(self._data))

    @cached_property
    def summary(self) -> DatasetSummary:
        """Tổng hợp toàn bộ chỉ số thống kê vào một `DatasetSummary` bất biến."""
        self._record_compute("summary")
        return DatasetSummary(
            count=self.count,
            total=self.total,
            mean=self.mean,
            median=self.median,
            min_value=self.min_value,
            max_value=self.max_value,
            variance=self.variance,
            std_dev=self.std_dev,
        )

    def __repr__(self) -> str:
        return f"{type(self).__name__}(count={len(self._data)})"


if __name__ == "__main__":
    # 1. Tạo danh sách lớn (1.000.000 phần tử)
    large_list = [((i * 37) % 10_000) / 10.0 for i in range(1_000_000)]
    report = DatasetReport(large_list)

    # Sửa danh sách gốc bên ngoài không ảnh hưởng tới report._data
    large_list.clear()
    assert len(report.data) == 1_000_000

    # Khi chưa truy cập, chưa có chỉ số nào được tính hoặc lưu trong __dict__
    assert report.compute_counts == {}
    assert "median" not in report.__dict__

    # 2. Lần đầu đọc `median` và `summary` -> tính toán thực sự và lưu cache vào __dict__
    start = time.perf_counter()
    first_median = report.median
    first_median_time = time.perf_counter() - start

    start = time.perf_counter()
    first_summary = report.summary
    first_summary_time = time.perf_counter() - start

    print(
        f"Lần 1 median = {first_median:.2f} ({first_median_time:.4f}s) | "
        f"summary ({first_summary_time:.4f}s)"
    )
    assert "median" in report.__dict__
    assert "summary" in report.__dict__

    # 3. Các lần truy cập tiếp theo đọc thẳng từ __dict__, không tính lại
    start = time.perf_counter()
    for _ in range(1_000):
        assert report.median == first_median
        assert report.summary == first_summary
        _ = report.mean
        _ = report.std_dev
    cached_loop_time = time.perf_counter() - start

    print(f"1.000 lần đọc lại từ cache: {cached_loop_time:.6f}s")
    print(f"Số lần tính thực tế: {report.compute_counts}")
    print(f"Báo cáo tóm tắt: {report.summary}")

    # Mỗi chỉ số chỉ được tính đúng 1 lần duy nhất
    for metric in (
        "count",
        "total",
        "mean",
        "min_value",
        "max_value",
        "variance",
        "std_dev",
        "median",
        "summary",
    ):
        assert report.compute_counts[metric] == 1

    # 4. Minh họa xóa cache một thuộc tính trong __dict__ -> lần đọc sau tính lại
    del report.median
    assert "median" not in report.__dict__
    assert report.median == first_median
    assert report.compute_counts["median"] == 2

    # 5. Kiểm tra dữ liệu đầu vào không hợp lệ
    for invalid_data, expected_exc in (
        ([], ValueError),
        ([1, 2, float("nan")], ValueError),
        ([1, True, 3], TypeError),
        ([1, "2", 3], TypeError),
    ):
        try:
            DatasetReport(invalid_data)
            raise AssertionError(f"Phải ném {expected_exc.__name__} với {invalid_data!r}")
        except expected_exc:
            pass

    print(f"\nTất cả kiểm tra cho {report!r} đều đạt!")
