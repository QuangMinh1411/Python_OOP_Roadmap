# Bài thực hành Monday: Kế thừa

Dựa trên phần kế thừa và đa hình trong [When Objects Are Alike](../when_objects_are_alike.md).

## Bài 1: Vehicle → Car, Motorcycle

```text
Vehicle
├── Car
└── Motorcycle
```

| Lớp | Thuộc tính | Hành vi |
| --- | --- | --- |
| `Vehicle` | `brand`, `model`, `year`, `is_running` | `start()`, `stop()`, `get_info()` |
| `Car` | Kế thừa thuộc tính chung, thêm `number_of_doors` | Thêm `open_trunk()`, ghi đè `get_info()` |
| `Motorcycle` | Kế thừa thuộc tính chung, thêm `engine_capacity` (cc), `kickstand_down` | Thêm `lower_kickstand()`, ghi đè `start()` và `get_info()` |

`super().__init__(...)` gọi phần khởi tạo của `Vehicle`, giúp hai lớp con có đầy đủ thuộc tính chung mà không sao chép mã. Mỗi đối tượng có trạng thái riêng.

`get_info()` ở lớp con dùng `super().get_info()` rồi bổ sung thông tin. Vòng lặp trong `main()` minh họa đa hình: cùng một lời gọi phương thức nhưng kết quả phụ thuộc vào lớp thực tế của đối tượng.

Trong mô phỏng, xe máy chỉ hạ chân chống khi động cơ đã tắt; khởi động sẽ tự thu chân chống. Các phương thức trả chuỗi để người gọi quyết định cách hiển thị; `main()` in kết quả ra màn hình.

Chạy từ thư mục gốc dự án:

```powershell
python "Month1_OOP basic/Week3/monday/vehicle.py"
```

## Bài 2: ContactList kế thừa list

Trong [contact_list.py](contact_list.py), `ContactList(list["Contact"])` kế thừa các thao tác có sẵn của `list` như khởi tạo từ iterable, `append()`, `extend()`, `len()`, truy cập chỉ mục và duyệt bằng `for`.

Phương thức bổ sung `search(keyword)` tìm chuỗi con trong **tên** liên hệ, không phân biệt hoa/thường nhờ `casefold()`. Kết quả là một `list[Contact]` mới, giữ thứ tự và các đối tượng liên hệ gốc. Không có kết quả thì trả `[]`; từ khóa rỗng trả tất cả liên hệ. Tìm kiếm vẫn phân biệt dấu tiếng Việt.

`Contact(name, email)` tự thêm đối tượng vào biến lớp `Contact.all_contacts`, một `ContactList` dùng chung. Có thể tạo một `ContactList` riêng để quản lý nhóm liên hệ khác.

```python
from contact_list import Contact, ContactList

contacts = ContactList([
    Contact("John A", "johna@example.net"),
    Contact("John B", "johnb@example.net"),
    Contact("Lan Anh", "lananh@example.net"),
])
print([contact.name for contact in contacts.search("john")])
# ['John A', 'John B']
```

Chạy ví dụ từ thư mục gốc dự án:

```powershell
python "Month1_OOP basic/Week3/monday/contact_list.py"
```
