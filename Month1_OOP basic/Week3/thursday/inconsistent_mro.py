"""Bài 2: tái hiện lỗi MRO mâu thuẫn và sửa thứ tự lớp cơ sở.

Chạy từ thư mục gốc:
    python "Month1_OOP basic/Week3/thursday/inconsistent_mro.py"
"""


class Root:
    def run(self, trace: list[str]) -> None:
        trace.append("Root")


class A(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("A")
        super().run(trace)


class B(Root):
    def run(self, trace: list[str]) -> None:
        trace.append("B")
        super().run(trace)


class Left(A, B):
    def run(self, trace: list[str]) -> None:
        trace.append("Left")
        super().run(trace)


class Right(B, A):
    pass


def demonstrate_conflict() -> None:
    print("Left MRO:", " -> ".join(cls.__name__ for cls in Left.__mro__))
    print("Right MRO:", " -> ".join(cls.__name__ for cls in Right.__mro__))
    try:
        # Left yêu cầu A trước B, Right yêu cầu B trước A.
        # Lỗi xảy ra ngay ở câu lệnh class, chưa cần tạo instance.
        class Broken(Left, Right):
            pass

    except TypeError as exc:
        assert "consistent method resolution order" in str(exc)
        print("Expected TypeError:", exc)
    else:
        raise AssertionError("Broken should fail during class creation")


# Tạo lớp mới để giữ lại Right làm ví dụ lỗi có thể chạy lại.
# Bản sửa thống nhất thứ tự A trước B với Left.
class RightFixed(A, B):
    def run(self, trace: list[str]) -> None:
        trace.append("RightFixed")
        super().run(trace)


class Fixed(Left, RightFixed):
    pass


def main() -> None:
    demonstrate_conflict()

    print("\nFixed.__mro__:", Fixed.__mro__)
    print("Fixed.mro():", Fixed.mro())
    print("Fixed MRO:", " -> ".join(cls.__name__ for cls in Fixed.__mro__))
    assert Fixed.__mro__ == (Fixed, Left, RightFixed, A, B, Root, object)
    assert Fixed.__mro__ == tuple(Fixed.mro())

    trace: list[str] = []
    Fixed().run(trace)
    print("Trace:", " -> ".join(trace))
    assert trace == ["Left", "RightFixed", "A", "B", "Root"]
    print("PASS: conflict reproduced; fixed MRO and call trace verified.")


if __name__ == "__main__":
    main()
