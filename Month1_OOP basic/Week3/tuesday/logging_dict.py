"""Bài 2: kế thừa dict và ghi đè __setitem__ để ghi log phép gán."""

import logging


logger = logging.getLogger(__name__)


class LoggingDict(dict):
    """Ghi log mức INFO khi gán bằng cú pháp data[key] = value."""

    def __setitem__(self, key: object, value: object) -> None:
        # Kiểm tra sự tồn tại của khóa, không dựa vào giá trị cũ đúng/sai.
        is_update = key in self
        old_value = self.get(key)

        # Gọi lớp cha để lưu dữ liệu; self[key] = value ở đây sẽ gây đệ quy.
        super().__setitem__(key, value)

        # Chỉ ghi log sau khi phép gán thành công.
        if is_update:
            logger.info("SỬA key=%r: %r -> %r", key, old_value, value)
        else:
            logger.info("THÊM key=%r: %r", key, value)


def main() -> None:
    # Cấu hình tại điểm chạy chương trình, không cấu hình khi import module.
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

    contacts = LoggingDict()
    contacts["Lan"] = "lan@example.net"
    contacts["Minh"] = "minh@example.net"
    contacts["Lan"] = "lan.new@example.net"
    print("Danh bạ sau khi cập nhật:", contacts)
    print("Email của Lan:", contacts["Lan"])


if __name__ == "__main__":
    main()
