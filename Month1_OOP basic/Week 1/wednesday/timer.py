"""Thực hành Chương 7 (Class_Object OOP.md): Lớp Timer hỗ trợ Method Chaining.

Áp dụng:
- Trả về `self` từ `start()`, `stop()`, `reset()` để cho phép gọi nối tiếp (method chaining).
- Dùng `time.perf_counter()` để đo thời gian chính xác, đơn điệu (monotonic).
- Quy ước thuộc tính nội bộ `_non_public`, `@property`, và `type(self).__name__` trong `__repr__`.
"""

from __future__ import annotations

import time


class Timer:
    """Bộ đếm thời gian hỗ trợ start(), stop(), elapsed() và method chaining."""

    def __init__(self) -> None:
        self._start_time: float | None = None
        self._elapsed: float = 0.0

    @property
    def is_running(self) -> bool:
        """Trả về True nếu bộ đếm thời gian đang chạy."""
        return self._start_time is not None

    def start(self) -> Timer:
        """Bắt đầu (hoặc tiếp tục) đo thời gian và trả về `self` để hỗ trợ chaining.

        Raises:
            RuntimeError: Nếu Timer đang chạy.
        """
        if self._start_time is not None:
            raise RuntimeError("Timer đang chạy. Hãy gọi stop() trước khi start() lại.")
        self._start_time = time.perf_counter()
        return self

    def stop(self) -> Timer:
        """Dừng đo thời gian, cộng dồn vào tổng thời gian và trả về `self`.

        Raises:
            RuntimeError: Nếu Timer chưa được khởi chạy.
        """
        if self._start_time is None:
            raise RuntimeError("Timer chưa chạy. Hãy gọi start() trước khi stop().")
        self._elapsed += time.perf_counter() - self._start_time
        self._start_time = None
        return self

    def reset(self) -> Timer:
        """Đặt lại bộ đếm về 0.0 giây và trả về `self` để hỗ trợ chaining."""
        self._start_time = None
        self._elapsed = 0.0
        return self

    def elapsed(self) -> float:
        """Trả về tổng thời gian đã trôi qua (tính bằng giây).

        Nếu Timer đang chạy, trả về thời gian tính tới thời điểm hiện tại.
        """
        if self._start_time is not None:
            return self._elapsed + (time.perf_counter() - self._start_time)
        return self._elapsed

    def __repr__(self) -> str:
        state = "running" if self.is_running else "stopped"
        return f"{type(self).__name__}(state={state!r}, elapsed={self.elapsed():.6f}s)"


if __name__ == "__main__":
    # 1. Khởi tạo và chạy ngay nhờ method chaining: Timer().start()
    timer = Timer().start()
    assert timer.is_running
    time.sleep(0.05)

    # 2. Kiểm tra elapsed() khi đang chạy và dừng kèm chaining: stop().elapsed()
    mid_elapsed = timer.elapsed()
    assert mid_elapsed >= 0.04
    total_elapsed = timer.stop().elapsed()
    assert not timer.is_running
    assert total_elapsed >= mid_elapsed
    print(f"Lần đo 1: {timer} (mid={mid_elapsed:.4f}s, total={total_elapsed:.4f}s)")

    # 3. Kiểm tra chaining một dòng: start().stop().elapsed()
    instant_elapsed = Timer().start().stop().elapsed()
    assert instant_elapsed >= 0.0
    print(f"Chaining một dòng Timer().start().stop().elapsed(): {instant_elapsed:.6f}s")

    # 4. Kiểm tra trả về chính xác cùng một đối tượng `self`
    chained = timer.reset().start()
    assert chained is timer
    time.sleep(0.03)
    stopped = timer.stop()
    assert stopped is timer
    assert timer.elapsed() >= 0.02
    print(f"Sau reset().start() -> sleep(0.03) -> stop(): {timer}")

    # 5. Kiểm tra tạm dừng & chạy tiếp (cộng dồn thời gian)
    first_part = timer.elapsed()
    timer.start()
    time.sleep(0.03)
    resumed_total = timer.stop().elapsed()
    assert resumed_total > first_part
    print(f"Sau khi chạy tiếp thêm 0.03s: {resumed_total:.4f}s (ban đầu: {first_part:.4f}s)")

    # 6. Kiểm tra xử lý lỗi trạng thái không hợp lệ
    for case_name, action in [
        ("Gọi stop() khi chưa chạy", lambda: Timer().stop()),
        ("Gọi start() 2 lần liên tiếp", lambda: Timer().start().start()),
    ]:
        try:
            action()
            raise AssertionError(f"Mong đợi RuntimeError cho trường hợp: {case_name}")
        except RuntimeError as err:
            print(f"[OK] {case_name} -> RuntimeError: {err}")

    print("\nTất cả kiểm thử cho Timer đều đạt!")
