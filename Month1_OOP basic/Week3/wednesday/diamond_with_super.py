"""Bài 1: các lớp phối hợp qua super() để A.__init__ chỉ chạy một lần."""


class A:
    def __init__(self) -> None:
        print("A.__init__")
        self.a_init_count = getattr(self, "a_init_count", 0) + 1
        super().__init__()


class B(A):
    def __init__(self) -> None:
        print("B.__init__")
        super().__init__()


class C(A):
    def __init__(self) -> None:
        print("C.__init__")
        super().__init__()


class D(B, C):
    def __init__(self) -> None:
        print("D.__init__")
        super().__init__()


def main() -> None:
    print("MRO:", " -> ".join(cls.__name__ for cls in D.__mro__))
    instance = D()
    print(f"A.__init__ calls: {instance.a_init_count}")


if __name__ == "__main__":
    main()
