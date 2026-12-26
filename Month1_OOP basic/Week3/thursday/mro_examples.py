"""Kiểm tra __mro__, mro() và lời gọi super() cho ba đồ thị kế thừa.

Chạy từ thư mục gốc dự án:
    python "Month1_OOP basic/Week3/thursday/mro_examples.py"
"""


class Root:
    def run(self, trace: list[str]) -> None:
        trace.append("Root")
        # Điểm kết thúc: object không định nghĩa run().


# Cây 1: hình thoi; mỗi lớp ghi lại lúc vào và lúc trở về từ super().
class Left(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("Left: enter")
        super().run(trace)
        trace.append("Left: exit")


class Right(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("Right: enter")
        super().run(trace)
        trace.append("Right: exit")


class Diamond(Left, Right):
    def run(self, trace: list[str]) -> None:
        trace.append("Diamond: enter")
        super().run(trace)
        trace.append("Diamond: exit")


# Cây 2: hai hình thoi đan nhau, dùng lại Left và Right từ cây 1.
class Third(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("Third: enter")
        super().run(trace)
        trace.append("Third: exit")


class BranchLeft(Left, Right):
    def run(self, trace: list[str]) -> None:
        trace.append("BranchLeft: enter")
        super().run(trace)
        trace.append("BranchLeft: exit")


class BranchRight(Right, Third):
    def run(self, trace: list[str]) -> None:
        trace.append("BranchRight: enter")
        super().run(trace)
        trace.append("BranchRight: exit")


class Nested(BranchLeft, BranchRight):
    def run(self, trace: list[str]) -> None:
        trace.append("Nested: enter")
        super().run(trace)
        trace.append("Nested: exit")


# Cây 3: bỏ qua lớp không có run(), dừng ở lớp không gọi super().
class AuditMixin(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("AuditMixin: enter")
        super().run(trace)
        trace.append("AuditMixin: exit")


class LabelMixin:
    label = "demo"  # Không định nghĩa run().


class StopMixin(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("StopMixin: stop")
        # Cố ý không gọi super().run(trace) để minh họa chuỗi bị ngắt.


class Handler(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("Handler: enter")
        super().run(trace)
        trace.append("Handler: exit")


class Pipeline(AuditMixin, LabelMixin, StopMixin, Handler):
    pass


def show_mro(cls: type[Root]) -> None:
    """In cả giá trị gốc và tên rút gọn để dễ đối chiếu."""
    print(f"\n=== {cls.__name__} ===")
    print("__mro__ (tuple):", cls.__mro__)
    print("mro()   (list): ", cls.mro())
    print("MRO:", " -> ".join(base.__name__ for base in cls.__mro__))
    assert isinstance(cls.__mro__, tuple)
    assert isinstance(cls.mro(), list)
    assert cls.__mro__ == tuple(cls.mro())


def check_example(
    cls: type[Root], expected_mro: tuple[type, ...], expected_trace: list[str]
) -> None:
    show_mro(cls)
    assert cls.__mro__ == expected_mro, f"Sai MRO của {cls.__name__}"
    trace: list[str] = []
    cls().run(trace)
    print("Trace:", " -> ".join(trace))
    assert trace == expected_trace, f"Sai thứ tự gọi của {cls.__name__}"


def main() -> None:
    check_example(
        Diamond,
        (Diamond, Left, Right, Root, object),
        [
            "Diamond: enter", "Left: enter", "Right: enter", "Root",
            "Right: exit", "Left: exit", "Diamond: exit",
        ],
    )
    check_example(
        Nested,
        (Nested, BranchLeft, Left, BranchRight, Right, Third, Root, object),
        [
            "Nested: enter", "BranchLeft: enter", "Left: enter",
            "BranchRight: enter", "Right: enter", "Third: enter", "Root",
            "Third: exit", "Right: exit", "BranchRight: exit",
            "Left: exit", "BranchLeft: exit", "Nested: exit",
        ],
    )
    check_example(
        Pipeline,
        (Pipeline, AuditMixin, LabelMixin, StopMixin, Handler, Root, object),
        ["AuditMixin: enter", "StopMixin: stop", "AuditMixin: exit"],
    )
    print("\nPASS: all 3 MROs and call traces match.")


if __name__ == "__main__":
    main()
