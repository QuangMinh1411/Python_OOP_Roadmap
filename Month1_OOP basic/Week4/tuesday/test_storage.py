"""Kiểm tra các ca TC-01 đến TC-11 trong LEARNING_PLAN.md.

Dùng thư mục tạm và thư viện chuẩn unittest để cô lập dữ liệu thử.
"""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from storage import (
    LocalFileStorage,
    MemoryStorage,
    ReadOnlyDraft,
    StorageBackend,
    preview,
)


class StorageTests(unittest.TestCase):
    def setUp(self) -> None:
        self.directory = TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "note.txt"

    def make_storages(self) -> list[StorageBackend]:
        return [MemoryStorage(), LocalFileStorage(self.path)]

    def test_tc01_abstract_classes_cannot_be_instantiated(self) -> None:
        class SaveOnlyStorage(StorageBackend):
            def save(self, data: str) -> None:
                pass

        class LoadOnlyStorage(StorageBackend):
            def load(self) -> str | None:
                return None

        # Cố ý tạo lớp trừu tượng để kiểm tra ràng buộc của ABC.
        with self.assertRaises(TypeError):
            StorageBackend()  # type: ignore[abstract]
        with self.assertRaises(TypeError):
            SaveOnlyStorage()  # type: ignore[abstract]
        with self.assertRaises(TypeError):
            LoadOnlyStorage()  # type: ignore[abstract]

    def test_tc02_memory_state_is_independent(self) -> None:
        a = MemoryStorage()
        b = MemoryStorage()
        self.assertIsNone(a.load())
        a.save("Mèo")
        self.assertEqual(a.load(), "Mèo")
        self.assertEqual(a.load(), "Mèo")
        self.assertIsNone(b.load())
        a.save("")
        self.assertEqual(a.load(), "")

    def test_tc03_file_missing_saved_and_empty(self) -> None:
        storage = LocalFileStorage(self.path)
        self.assertIsNone(storage.load())
        self.assertFalse(self.path.exists())
        storage.save("Cà phê")
        self.assertEqual(self.path.read_bytes(), "Cà phê".encode("utf-8"))
        self.assertEqual(LocalFileStorage(str(self.path)).load(), "Cà phê")
        storage.save("")
        self.assertEqual(storage.load(), "")
        self.assertTrue(self.path.exists())

    def test_tc04_preview_accepts_read_only_object(self) -> None:
        self.assertEqual(preview(ReadOnlyDraft()), "Bản nháp")

    def test_tc05_concrete_storages_belong_to_abc(self) -> None:
        for storage in self.make_storages():
            with self.subTest(storage=type(storage).__name__):
                self.assertIsInstance(storage, StorageBackend)

    def test_tc06_save_overwrites_and_load_does_not_consume(self) -> None:
        for storage in self.make_storages():
            with self.subTest(storage=type(storage).__name__):
                self.assertIsNone(storage.load())
                self.assertIsNone(storage.save("abcdef"))
                self.assertIsNone(storage.save("Đ"))
                self.assertEqual(storage.load(), "Đ")
                self.assertEqual(storage.load(), "Đ")

    def test_tc07_empty_whitespace_and_unicode_round_trip(self) -> None:
        for storage in self.make_storages():
            for text in ("", "   ", "Hà Nội\nHuế", "Hà Nội\r\nHuế"):
                with self.subTest(storage=type(storage).__name__, text=text):
                    storage.save(text)
                    self.assertEqual(storage.load(), text)

    def test_tc08_new_objects_have_expected_lifetime(self) -> None:
        memory = MemoryStorage()
        file_storage = LocalFileStorage(self.path)
        memory.save("A")
        file_storage.save("B")
        self.assertIsNone(MemoryStorage().load())
        self.assertEqual(LocalFileStorage(self.path).load(), "B")
        self.assertEqual(memory.load(), "A")

    def test_tc09_preview_works_with_both_backends(self) -> None:
        for storage in self.make_storages():
            with self.subTest(storage=type(storage).__name__):
                storage.save("Chào")
                self.assertEqual(preview(storage), "Chào")
        self.assertEqual(preview(ReadOnlyDraft()), "Bản nháp")

    def test_tc10_invalid_utf8_is_reported_without_changing_file(self) -> None:
        self.path.write_bytes(b"\xff")
        with self.assertRaises(UnicodeDecodeError):
            LocalFileStorage(self.path).load()
        self.assertEqual(self.path.read_bytes(), b"\xff")

    def test_tc11_write_permission_error_is_propagated(self) -> None:
        storage = LocalFileStorage(self.path)
        storage.save("Nội dung cũ")
        with patch.object(Path, "write_text", side_effect=PermissionError):
            with self.assertRaises(PermissionError):
                storage.save("Nội dung mới")
        self.assertEqual(storage.load(), "Nội dung cũ")


if __name__ == "__main__":
    unittest.main()
