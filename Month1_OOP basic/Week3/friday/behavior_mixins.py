"""Bài 2. Tái sử dụng hành vi ghi log và so sánh."""

import logging
from functools import total_ordering
from types import NotImplementedType


class LoggerMixin:
    """Ghi thông điệp qua logger mang tên lớp thực tế của đối tượng."""

    def log(self, message: str, *, level: int = logging.INFO) -> None:
        cls = type(self)
        logger = logging.getLogger(f"{cls.__module__}.{cls.__qualname__}")
        logger.log(level, message)


@total_ordering
class ComparableMixin:
    """So sánh hai đối tượng cùng lớp dựa trên khóa do lớp đó cung cấp."""

    def _comparison_key(self) -> int:
        raise NotImplementedError("Subclasses must implement _comparison_key()")

    def __eq__(self, other: object) -> bool | NotImplementedType:
        if isinstance(other, ComparableMixin) and type(self) is type(other):
            return self._comparison_key() == other._comparison_key()
        return NotImplemented

    def __lt__(self, other: object) -> bool | NotImplementedType:
        if isinstance(other, ComparableMixin) and type(self) is type(other):
            return self._comparison_key() < other._comparison_key()
        return NotImplemented


class Parcel(LoggerMixin, ComparableMixin):
    def __init__(self, tracking_code: str, weight_grams: int) -> None:
        self.tracking_code = tracking_code
        self.weight_grams = weight_grams

    def _comparison_key(self) -> int:
        return self.weight_grams


class Video(LoggerMixin, ComparableMixin):
    def __init__(self, title: str, duration_seconds: int) -> None:
        self.title = title
        self.duration_seconds = duration_seconds

    def _comparison_key(self) -> int:
        return self.duration_seconds


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s | %(message)s")

    heavy = Parcel("P-002", 2_000)
    light = Parcel("P-001", 500)
    long = Video("Full lesson", 2_000)
    short = Video("Introduction", 90)

    heavy.log(f"Received parcel {heavy.tracking_code}")
    long.log(f"Uploaded video {long.title!r}")

    print("Parcels by weight:", [parcel.tracking_code for parcel in sorted([heavy, light])])
    print("Videos by duration:", [video.title for video in sorted([long, short])])
    print("Light parcel <= heavy parcel:", light <= heavy)
    print("Short video < long video:", short < long)
    print("Heavy parcel == long video:", heavy == long)


if __name__ == "__main__":
    main()
