"""Chạy thử ba kênh thông báo với một lỗi Email tạm thời."""

from notifications import (
    EmailNotification,
    Notification,
    PushNotification,
    SMSNotification,
    TemporaryDeliveryError,
)


class DemoDelivery:
    def __init__(self) -> None:
        self._email_failures_remaining = 1

    def send(self, channel: str, recipient: str, message: str) -> None:
        if channel == "Email" and self._email_failures_remaining > 0:
            self._email_failures_remaining -= 1
            error = f"[{channel}] {recipient} gặp lỗi tạm thời."
            print(error)
            raise TemporaryDeliveryError(error)

        print(f"[{channel}] Đã gửi đến {recipient}: {message}")


def main() -> None:
    demo = DemoDelivery()
    notifications: list[Notification] = [
        EmailNotification("lan@example.com", deliver=demo.send),
        SMSNotification("+84901234567", deliver=demo.send),
        PushNotification("device-123", deliver=demo.send),
    ]

    for notification in notifications:
        notification.send("Bạn có lịch họp lúc 9 giờ.")

    mro = " -> ".join(cls.__name__ for cls in EmailNotification.__mro__)
    print(f"\nMRO của EmailNotification: {mro}")


if __name__ == "__main__":
    main()
