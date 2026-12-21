"""Bài 2: mở rộng list bằng phương thức tìm liên hệ theo tên.

Tham chiếu when_objects_are_alike.md, phần Extending built-ins.
"""


class ContactList(list["Contact"]):
    """Danh sách liên hệ, kế thừa append(), extend(), chỉ mục và vòng lặp."""

    def search(self, keyword: str) -> list["Contact"]:
        """Trả danh sách mới chứa liên hệ có tên chứa keyword.

        Không phân biệt hoa/thường, giữ nguyên thứ tự và danh sách gốc.
        Từ khóa rỗng khớp mọi liên hệ (theo quy tắc chuỗi con của Python).
        """
        normalized_keyword = keyword.casefold()
        return [
            contact
            for contact in self
            if normalized_keyword in contact.name.casefold()
        ]


class Contact:
    """Liên hệ tự đăng ký vào danh sách dùng chung như ví dụ trong bài học."""

    all_contacts = ContactList()

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email
        # Ghi qua tên lớp để dùng chung danh sách cho mọi liên hệ.
        Contact.all_contacts.append(self)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, email={self.email!r})"


def main() -> None:
    john_a = Contact("John A", "johna@example.net")
    john_b = Contact("John B", "johnb@example.net")
    Contact("Lan Anh", "lananh@example.net")

    print("Tìm 'john' trong danh sách dùng chung:")
    print(Contact.all_contacts.search("john"))

    # Không cần viết lại __init__(), append(), extend() hay __getitem__().
    favorites = ContactList([john_a])
    favorites.append(john_b)
    print("Liên hệ yêu thích đầu tiên:", favorites[0])
    print("Tìm 'John B':", favorites.search("John B"))
    print("Không tìm thấy:", favorites.search("Mai"))


if __name__ == "__main__":
    main()
