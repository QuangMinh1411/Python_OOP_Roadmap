"""Bài 1: gọi trực tiếp lớp cha khiến A.__init__ chạy hai lần."""


class A:
    def __init__(self) -> None:
        print("A.__init__")
        self.a_init_count = getattr(self, "a_init_count", 0) + 1


class B(A):
    def __init__(self) -> None:
        print("B.__init__")
        A.__init__(self)


class C(A):
    def __init__(self) -> None:
        print("C.__init__")
        A.__init__(self)


class D(B, C):
    def __init__(self) -> None:
        print("D.__init__")
        B.__init__(self)
        C.__init__(self)


def main() -> None:
    print("MRO:", " -> ".join(cls.__name__ for cls in D.__mro__))
    instance = D()
    print(f"A.__init__ calls: {instance.a_init_count}")


if __name__ == "__main__":
    main()
