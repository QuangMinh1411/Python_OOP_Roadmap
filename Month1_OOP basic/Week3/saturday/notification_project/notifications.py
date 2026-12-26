"""Các kênh thông báo và cơ chế thử lại khi gặp lỗi tạm thời."""

from abc import ABC, abstractmethod
from collections.abc import Callable


class TemporaryDeliveryError(Exception):
    """Lỗi gửi tạm thời có thể thử lại."""


class RetryMixin:
    MAX_ATTEMPTS = 3

    def send(self, message: str) -> None:
        for attempt in range(1, self.MAX_ATTEMPTS + 1):
            try:
                super().send(message)
            except TemporaryDeliveryError:
                if attempt == self.MAX_ATTEMPTS:
                    raise
            else:
                return


class Notification(ABC):
    def __init__(
        self,
        recipient: str,
        *,
        deliver: Callable[[str, str, str], None],
    ) -> None:
        self.recipient = recipient
        self._deliver = deliver

    def send(self, message: str) -> None:
        if not message.strip():
            raise ValueError("Nội dung thông báo không được để trống.")
        self._send_once(message)

    @abstractmethod
    def _send_once(self, message: str) -> None:
        """Gửi một lần qua kênh của lớp con."""


class EmailNotification(RetryMixin, Notification):
    def _send_once(self, message: str) -> None:
        self._deliver("Email", self.recipient, message)


class SMSNotification(RetryMixin, Notification):
    def _send_once(self, message: str) -> None:
        self._deliver("SMS", self.recipient, message)


class PushNotification(RetryMixin, Notification):
    def _send_once(self, message: str) -> None:
        self._deliver("Push", self.recipient, message)
