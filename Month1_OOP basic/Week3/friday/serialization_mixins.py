"""Bài 1. Kết hợp tuần tự hóa JSON và timestamp vào User và Order."""

import json
from datetime import datetime, timezone


class JsonSerializableMixin:
    """Mã hóa các trường mà lớp sử dụng chọn đưa vào JSON."""

    def to_dict(self) -> dict[str, object]:
        raise NotImplementedError("Subclasses must implement to_dict()")

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False)


class TimestampMixin:
    """Lưu thời điểm tạo và thời điểm cập nhật theo UTC."""

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.created_at = self.updated_at = datetime.now(timezone.utc)

    def touch(self) -> None:
        """Ghi lại thời điểm cập nhật sau khi dữ liệu thay đổi."""
        self.updated_at = datetime.now(timezone.utc)

    def _timestamp_fields(self) -> dict[str, str]:
        return {
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }


class User(JsonSerializableMixin, TimestampMixin):
    def __init__(self, name: str, email: str) -> None:
        super().__init__()
        self.name = name
        self.email = email

    def to_dict(self) -> dict[str, object]:
        return {"name": self.name, "email": self.email, **self._timestamp_fields()}


class Order(JsonSerializableMixin, TimestampMixin):
    def __init__(self, order_id: str, total_vnd: int) -> None:
        super().__init__()
        self.order_id = order_id
        self.total_vnd = total_vnd
        self.status = "pending"

    def to_dict(self) -> dict[str, object]:
        return {
            "order_id": self.order_id,
            "total_vnd": self.total_vnd,
            "status": self.status,
            **self._timestamp_fields(),
        }


def main() -> None:
    user = User("Nguyễn Lan", "lan@example.com")
    order = Order("ORD-001", 150_000)

    print("User:", user.to_json())
    print("Order before:", order.to_json())

    order.status = "paid"
    order.touch()
    print("Order after:", order.to_json())

    for model in (User, Order):
        print("MRO:", " -> ".join(cls.__name__ for cls in model.__mro__))


if __name__ == "__main__":
    main()
