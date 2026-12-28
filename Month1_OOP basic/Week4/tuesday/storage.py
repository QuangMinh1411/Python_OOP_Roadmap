"""Bài 1 — Hai kho lưu văn bản dùng chung ABC và Protocol.

Chạy trực tiếp file để xem demo. Kho mới trả None, còn kho đã lưu chuỗi
rỗng trả ''. Kho tệp dùng UTF-8 và yêu cầu thư mục cha đã tồn tại.
"""

from abc import ABC, abstractmethod
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Protocol


# Bước 1 — ABC quy định các phương thức mà lớp con cần triển khai.
class StorageBackend(ABC):
    """Giao diện lưu một chuỗi, dùng None để biểu diễn chưa có dữ liệu."""

    @abstractmethod
    def save(self, data: str) -> None:
        """Thay nội dung cũ bằng data."""
        ...

    @abstractmethod
    def load(self) -> str | None:
        """Đọc nội dung hiện tại mà không thay đổi dữ liệu."""
        ...


# Bước 2 — Thuộc tính đối tượng giữ trạng thái giữa các lần gọi.
class MemoryStorage(StorageBackend):
    def __init__(self) -> None:
        self._data: str | None = None

    def save(self, data: str) -> None:
        self._data = data

    def load(self) -> str | None:
        return self._data


# Bước 3 — Kho tệp có cùng giao diện, dữ liệu nằm ở đường dẫn đã chọn.
class LocalFileStorage(StorageBackend):
    def __init__(self, path: str | Path) -> None:
        self._path = Path(path)

    def save(self, data: str) -> None:
        # Giữ nguyên ký tự xuống dòng. Không trả số ký tự do write_text trả về.
        self._path.write_text(data, encoding="utf-8", newline="")

    def load(self) -> str | None:
        try:
            return self._path.read_text(encoding="utf-8", newline="")
        except FileNotFoundError:
            # Tệp chưa tồn tại khác với tệp có nội dung rỗng.
            return None


# Bước 4 — Protocol mô tả khả năng mà hàm preview cần sử dụng.
class ReadableStorage(Protocol):
    def load(self) -> str | None:
        ...


def preview(storage: ReadableStorage) -> str | None:
    """Chỉ cần đọc nên không yêu cầu đối tượng có save."""
    return storage.load()


class ReadOnlyDraft:
    """Đáp ứng ReadableStorage mà không kế thừa ABC hoặc Protocol."""

    def load(self) -> str:
        return "Bản nháp"


def demo_abc() -> None:
    """Quan sát lỗi lúc tạo đối tượng từ ABC và lớp con chưa đủ method."""
    class SaveOnlyStorage(StorageBackend):
        def save(self, data: str) -> None:
            print(f"Lớp nháp nhận {data!r}")

    class LoadOnlyStorage(StorageBackend):
        def load(self) -> str | None:
            return None

    # Định nghĩa các lớp trên vẫn hợp lệ. Lỗi xảy ra khi gọi tên lớp kèm ().
    # Các dòng type: ignore[abstract] dành cho việc thử lỗi có chủ đích với mypy.
    # Bắt riêng từng lỗi để có thể quan sát tiếp các trường hợp còn lại.
    try:
        StorageBackend()  # type: ignore[abstract]
    except TypeError as error:
        print(f"StorageBackend() — TypeError: {error}")

    try:
        SaveOnlyStorage()  # type: ignore[abstract]
    except TypeError as error:
        print(f"SaveOnlyStorage() — TypeError: {error}")

    try:
        LoadOnlyStorage()  # type: ignore[abstract]
    except TypeError as error:
        print(f"LoadOnlyStorage() — TypeError: {error}")

    # ABC kiểm tra phương thức trừu tượng, không kiểm chứng thuật toán.
    print(f"MemoryStorage thuộc ABC — {isinstance(MemoryStorage(), StorageBackend)}")


def demo_storage(storage: StorageBackend) -> None:
    """Cùng một chuỗi thao tác dành cho cả hai kho."""
    print(f"\nĐang thử {type(storage).__name__}")
    print(f"Chưa lưu — {preview(storage)!r} (mong đợi None)")
    storage.save("Học OOP")
    print(f"Sau khi lưu — {preview(storage)!r} (mong đợi 'Học OOP')")
    storage.save("")
    print(f"Lưu chuỗi rỗng — {preview(storage)!r} (mong đợi '')")


def main() -> None:
    demo_abc()
    print(f"\nProtocol với đối tượng chỉ đọc — {preview(ReadOnlyDraft())!r}")
    print("Type hints hỗ trợ kiểm tra tĩnh, không tự xác thực lúc chạy.")

    # Tệp demo được tạo trong thư mục tạm và được dọn khi thoát khối with.
    with TemporaryDirectory() as directory:
        storages: list[StorageBackend] = [
            MemoryStorage(),
            LocalFileStorage(Path(directory) / "note.txt"),
        ]
        for storage in storages:
            demo_storage(storage)


if __name__ == "__main__":
    main()
