"""Bài thực hành Week 2 - Monday: Lớp `UserAccount` ẩn mật khẩu dạng hash."""

from __future__ import annotations

import hashlib
import hmac
import os


class UserAccount:
    """Đại diện tài khoản người dùng với mật khẩu được băm (hash) kèm salt ngẫu nhiên.

    Mật khẩu gốc không bao giờ được lưu trữ; giá trị băm được ẩn trong thuộc tính
    private `__password_hash` và chỉ có thể kiểm tra thông qua `verify_password()`.
    """

    _HASH_ITERATIONS: int = 100_000
    _SALT_BYTES: int = 16

    def __init__(self, username: str, password: str) -> None:
        if not username.strip():
            raise ValueError("Tên đăng nhập không được để trống.")
        if not password:
            raise ValueError("Mật khẩu không được để trống.")

        self.username: str = username.strip()
        self.__salt: bytes = os.urandom(self._SALT_BYTES)
        self.__password_hash: bytes = self._hash_password(password, self.__salt)

    @classmethod
    def _hash_password(cls, password: str, salt: bytes) -> bytes:
        """Tạo mã băm PBKDF2-HMAC-SHA256 từ mật khẩu và salt."""
        return hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            cls._HASH_ITERATIONS,
        )

    def verify_password(self, password: str) -> bool:
        """Xác thực mật khẩu đầu vào bằng so sánh an toàn thời gian hằng."""
        if not password:
            return False
        candidate_hash = self._hash_password(password, self.__salt)
        return hmac.compare_digest(candidate_hash, self.__password_hash)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(username={self.username!r})"
