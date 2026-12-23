"""Bài 2: ba lớp phối hợp khởi tạo bằng super() và **kwargs."""


class Person:
    def __init__(self, *, name: str, **kwargs) -> None:
        print(f"Person: name={name!r}, kwargs={kwargs}")
        self.name = name
        super().__init__(**kwargs)


class EmailMixin:
    def __init__(self, *, email: str, **kwargs) -> None:
        print(f"EmailMixin: email={email!r}, kwargs={kwargs}")
        self.email = email
        super().__init__(**kwargs)


class Contact(Person, EmailMixin):
    def __init__(self, *, phone: str, **kwargs) -> None:
        print(f"Contact: phone={phone!r}, kwargs={kwargs}")
        self.phone = phone
        super().__init__(**kwargs)


def main() -> None:
    print("MRO:", " -> ".join(cls.__name__ for cls in Contact.__mro__))
    contact = Contact(name="Lan", email="lan@example.com", phone="0901234567")
    print(f"Contact: {contact.name}, {contact.email}, {contact.phone}")


if __name__ == "__main__":
    main()
