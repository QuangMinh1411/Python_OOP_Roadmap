"""Bài thực hành Week 2 - Monday: Lớp `SecretVault` minh họa `_protected`, `__private` và Name Mangling.

Tham chiếu `Class.md` (Chương 2 - Mục 2.5, Mục 4.3 & Mục 6):
- Quy ước công khai (`name`): giao diện public cho bên ngoài tương tác.
- Quy ước nội bộ (`_name` - protected/non-public): không bị đổi tên, dựa trên kỷ luật
  *"We're all adults here"*.
- Hai dấu gạch dưới (`__name` - private): Python áp dụng **Name Mangling**, tự động đổi tên
  thành `_ClassName__name` nhằm tránh xung đột tên khi kế thừa, không phải cơ chế khóa
  bảo mật tuyệt đối.
"""

from __future__ import annotations


class SecretVault:
    """Két sắt lưu trữ bí mật minh họa 3 mức quy ước truy cập trong Python.

    Attributes:
        owner: Tên chủ sở hữu két sắt (public).
        _security_level: Cấp độ bảo mật nội bộ (`_protected`, quy ước non-public).
        _access_log: Nhật ký kiểm tra truy cập nội bộ (`_protected`).
        __pin_code: Mã PIN bí mật (`__private`, bị name mangling thành `_SecretVault__pin_code`).
        __secret_item: Vật phẩm/thông tin bí mật (`__private`, thành `_SecretVault__secret_item`).
    """

    def __init__(
        self,
        owner: str,
        pin_code: str,
        secret_item: str,
        security_level: int = 1,
    ) -> None:
        if not owner.strip():
            raise ValueError("Tên chủ sở hữu không được để trống.")
        if not pin_code:
            raise ValueError("Mã PIN không được để trống.")
        if security_level < 1:
            raise ValueError("Cấp độ bảo mật phải >= 1.")

        # 1. Public attribute: giữ nguyên tên trong `__dict__`
        self.owner: str = owner.strip()

        # 2. Protected (non-public) attributes: giữ nguyên tên `_...` trong `__dict__`
        self._security_level: int = security_level
        self._access_log: list[str] = []

        # 3. Private attributes: Python đổi tên thành `_SecretVault__...` (Name Mangling)
        self.__pin_code: str = pin_code
        self.__secret_item: str = secret_item

    def unlock_and_read(self, pin_code: str) -> str:
        """Kiểm tra mã PIN và trả về bí mật nếu hợp lệ."""
        if pin_code == self.__pin_code:
            self._access_log.append("SUCCESS: Mở két thành công")
            return self.__secret_item

        self._access_log.append("FAILED: Sai mã PIN")
        raise PermissionError("Mã PIN không chính xác!")

    def change_pin(self, old_pin: str, new_pin: str) -> None:
        """Đổi mã PIN khi xác thực đúng mã cũ."""
        if old_pin != self.__pin_code:
            self._access_log.append("FAILED: Đổi PIN thất bại")
            raise PermissionError("Mã PIN cũ không chính xác!")
        if not new_pin:
            raise ValueError("Mã PIN mới không được để trống.")

        self.__pin_code = new_pin
        self._access_log.append("SUCCESS: Đã cập nhật mã PIN")

    def get_access_log(self) -> list[str]:
        """Trả về bản sao nhật ký truy cập để tránh sửa trực tiếp danh sách nội bộ."""
        return list(self._access_log)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(owner={self.owner!r}, "
            f"_security_level={self._security_level!r})"
        )


class AdvancedVault(SecretVault):
    """Lớp con minh họa lý do tồn tại của Name Mangling: tránh đè thuộc tính `__private`."""

    def __init__(
        self,
        owner: str,
        pin_code: str,
        secret_item: str,
        master_pin: str,
    ) -> None:
        super().__init__(owner, pin_code, secret_item, security_level=3)
        # Dùng trùng tên `__pin_code` ở lớp con:
        # Python sẽ mangling thành `_AdvancedVault__pin_code`, không ghi đè `_SecretVault__pin_code`.
        self.__pin_code: str = master_pin

    def get_master_pin(self) -> str:
        return self.__pin_code


def inspect_vault_dict() -> None:
    """Tạo đối tượng `SecretVault` và kiểm tra chi tiết `__dict__` sau Name Mangling."""
    vault = SecretVault(
        owner="Minh Quang",
        pin_code="2468",
        secret_item="Khoa bi mat OOP",
        security_level=2,
    )

    print("=== 1. KIỂM TRA `vault.__dict__` NGAY SAU KHI KHỞI TẠO ===")
    for key, value in vault.__dict__.items():
        print(f"  {key:<28} -> {value!r}")

    expected_keys = {
        "owner",
        "_security_level",
        "_access_log",
        "_SecretVault__pin_code",
        "_SecretVault__secret_item",
    }
    assert set(vault.__dict__.keys()) == expected_keys

    # Kiểm chứng từng loại thuộc tính:
    # - Public & _protected giữ nguyên tên
    assert vault.owner == "Minh Quang"
    assert vault._security_level == 2
    assert "_security_level" in vault.__dict__

    # - __private KHÔNG tồn tại dưới tên gốc `__pin_code` ở bên ngoài lớp
    assert "__pin_code" not in vault.__dict__
    assert "__secret_item" not in vault.__dict__

    try:
        _ = vault.__pin_code  # type: ignore[attr-defined]
    except AttributeError as exc:
        print(f"\n=== 2. TRUY CẬP TRỰC TIẾP `vault.__pin_code` BỊ LỖI ===\n  AttributeError: {exc}")
    else:
        raise AssertionError("Lẽ ra truy cập `vault.__pin_code` phải ném ra AttributeError!")

    # - Name Mangling chỉ đổi tên chứ không khóa quyền truy cập tuyệt đối
    assert vault._SecretVault__pin_code == "2468"  # type: ignore[attr-defined]
    assert vault._SecretVault__secret_item == "Khoa bi mat OOP"  # type: ignore[attr-defined]
    print("\n=== 3. TRUY CẬP QUA TÊN ĐÃ MANGLED ===")
    print(f"  vault._SecretVault__pin_code    = {vault._SecretVault__pin_code!r}")  # type: ignore[attr-defined]
    print(f"  vault._SecretVault__secret_item = {vault._SecretVault__secret_item!r}")  # type: ignore[attr-defined]

    # - Gán `vault.__pin_code = ...` bên ngoài lớp chỉ tạo thuộc tính mới, không sửa thuộc tính gốc
    vault.__pin_code = "9999"  # type: ignore[attr-defined]
    assert vault.__dict__["__pin_code"] == "9999"
    assert vault.__dict__["_SecretVault__pin_code"] == "2468"
    assert vault.unlock_and_read("2468") == "Khoa bi mat OOP"
    print("\n=== 4. SAU KHI GÁN `vault.__pin_code = '9999'` TỪ BÊN NGOÀI ===")
    print(f"  Keys trong vault.__dict__: {list(vault.__dict__.keys())}")
    print("  -> PIN thật `_SecretVault__pin_code` vẫn là '2468' (không bị ghi đè).")

    # - Kiểm chứng với lớp con `AdvancedVault` (tránh xung đột tên khi kế thừa)
    adv_vault = AdvancedVault(
        owner="Lan Anh",
        pin_code="1111",
        secret_item="Tai lieu mat",
        master_pin="0000",
    )
    assert adv_vault.__dict__["_SecretVault__pin_code"] == "1111"
    assert adv_vault.__dict__["_AdvancedVault__pin_code"] == "0000"
    assert adv_vault.unlock_and_read("1111") == "Tai lieu mat"
    assert adv_vault.get_master_pin() == "0000"

    print("\n=== 5. KẾ THỪA `AdvancedVault` TRÁNH XUNG ĐỘT TÊN ===")
    for key, value in adv_vault.__dict__.items():
        print(f"  {key:<28} -> {value!r}")

    print("\nTất cả kiểm tra `assert` đều đạt!")


if __name__ == "__main__":
    inspect_vault_dict()
