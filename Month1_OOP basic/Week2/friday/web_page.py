"""Bài thực hành Week 2 - Friday: Lớp `WebPage` tải nội dung lười (lazy) và cache bằng `_content`.

Tham chiếu `consider_property_instead_of_refactoring.md` (Chương 6 - Item 45):
- Dùng `@property` `content` để trì hoãn việc tải dữ liệu (giả lập `time.sleep(1)`) tới lúc
  thực sự cần đọc, sau đó lưu đệm vào thuộc tính nội bộ `_content` để các lần đọc sau trả
  về ngay lập tức mà không phá vỡ cú pháp truy cập thuộc tính (`page.content`).
- Dùng `@property` cho `url` kèm `@url.setter` để kiểm tra hợp lệ và tự động xóa cache
  `_content = None` khi đổi sang URL khác.
"""

from __future__ import annotations

import time


class WebPage:
    """Trang web tải nội dung giả lập mất 1 giây ở lần đầu và cache vào `_content`."""

    def __init__(self, url: str, delay_seconds: float = 1.0) -> None:
        if isinstance(delay_seconds, bool) or not isinstance(delay_seconds, (int, float)):
            raise TypeError(
                f"delay_seconds phải là kiểu số (int/float), nhận được: {type(delay_seconds).__name__}"
            )
        if delay_seconds < 0:
            raise ValueError(f"delay_seconds không được âm, nhận được: {delay_seconds!r}")

        self._delay_seconds: float = float(delay_seconds)
        self._content: str | None = None
        self._fetch_count: int = 0
        self.url = url

    @property
    def url(self) -> str:
        """Địa chỉ URL của trang web."""
        return self._url

    @url.setter
    def url(self, value: str) -> None:
        if not isinstance(value, str):
            raise TypeError(f"url phải là chuỗi (str), nhận được: {type(value).__name__}")
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("url không được để trống.")

        # Nếu đổi sang URL khác thì vô hiệu hóa cache cũ để tránh trả nhầm nội dung.
        if hasattr(self, "_url") and cleaned != self._url:
            self._content = None
        self._url = cleaned

    @property
    def content(self) -> str:
        """Nội dung trang web (chỉ đọc; tải lười lần đầu và cache vào `_content`)."""
        if self._content is None:
            self._content = self._fetch()
        return self._content

    @property
    def is_cached(self) -> bool:
        """Cho biết nội dung đã được lưu đệm trong `_content` hay chưa (chỉ đọc)."""
        return self._content is not None

    @property
    def fetch_count(self) -> int:
        """Số lần đã thực sự gọi tải nội dung (chỉ đọc, phục vụ kiểm chứng cache)."""
        return self._fetch_count

    def _fetch(self) -> str:
        """Giả lập tải nội dung từ mạng với độ trễ `delay_seconds` (mặc định 1 giây)."""
        time.sleep(self._delay_seconds)
        self._fetch_count += 1
        return f"<html><body><h1>{self._url}</h1><p>Fetched #{self._fetch_count}</p></body></html>"

    def refresh(self) -> None:
        """Xóa bộ nhớ đệm `_content` để lần truy cập `content` tiếp theo tải lại."""
        self._content = None

    def __repr__(self) -> str:
        return f"{type(self).__name__}(url={self._url!r}, is_cached={self.is_cached!r})"


if __name__ == "__main__":
    page = WebPage("https://python.org")

    # 1. Mới khởi tạo: chưa tải, _content đang là None
    assert not page.is_cached
    assert page._content is None
    assert page.fetch_count == 0

    # 2. Lần đầu truy cập page.content -> mất ~1 giây để tải và lưu vào _content
    start = time.perf_counter()
    first_content = page.content
    first_elapsed = time.perf_counter() - start
    print(f"Lần 1 đọc content: {first_elapsed:.3f}s | fetch_count={page.fetch_count}")
    assert first_elapsed >= 0.95
    assert page.is_cached
    assert page._content == first_content
    assert page.fetch_count == 1

    # 3. Lần sau truy cập page.content -> lấy từ _content ngay lập tức, không sleep lại
    start = time.perf_counter()
    second_content = page.content
    second_elapsed = time.perf_counter() - start
    print(f"Lần 2 đọc content (cache): {second_elapsed:.6f}s | fetch_count={page.fetch_count}")
    assert second_elapsed < 0.05
    assert second_content == first_content
    assert page.fetch_count == 1

    # 4. Gọi refresh() -> xóa cache _content, lần đọc tiếp theo tải lại (sleep 1s)
    page.refresh()
    assert not page.is_cached
    assert page._content is None

    start = time.perf_counter()
    refreshed_content = page.content
    refresh_elapsed = time.perf_counter() - start
    print(f"Sau refresh() đọc content: {refresh_elapsed:.3f}s | fetch_count={page.fetch_count}")
    assert refresh_elapsed >= 0.95
    assert page.fetch_count == 2
    assert "Fetched #2" in refreshed_content

    # 5. Đổi URL -> cache tự động bị xóa; truy cập lần sau tải nội dung của URL mới
    page.url = "https://docs.python.org"
    assert not page.is_cached
    assert "https://docs.python.org" in page.content
    assert page.fetch_count == 3

    # 6. Bảo vệ content chỉ đọc và kiểm tra url không hợp lệ
    try:
        page.content = "hacked"  # type: ignore[misc]
        raise AssertionError("Không được phép gán trực tiếp vào property chỉ đọc content")
    except AttributeError as exc:
        print(f"Thử gán page.content = ... -> AttributeError: {exc}")

    try:
        page.url = "   "
        raise AssertionError("Không được phép gán url rỗng")
    except ValueError as exc:
        print(f"Thử gán page.url = '   ' -> ValueError: {exc}")

    print(f"\nTất cả kiểm tra cho {page!r} đều đạt!")
