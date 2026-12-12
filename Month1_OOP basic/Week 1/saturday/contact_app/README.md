# Contact App — Ứng dụng CLI Quản lý Danh bạ (`Contact` & `ContactBook`)

Ứng dụng dòng lệnh (CLI) quản lý danh bạ cá nhân được thiết kế theo nguyên lý OOP Chương 2 (`Class.md`): khởi tạo đầy đủ thuộc tính trong `__init__()`, chú thích kiểu dữ liệu (type hints), quan hệ **Hợp thành (Composition)** giữa `ContactBook` và `Contact`, đóng gói trạng thái nội bộ theo quy ước `_non_public` và tổ chức mã nguồn phân tách rõ theo từng tầng trách nhiệm.

---

## 1. Cấu trúc dự án

```text
contact_app/
├── __init__.py              # Export công khai Contact, ContactBook, ContactBookCLI
├── main.py                  # Điểm vào (entry point) khởi chạy ứng dụng CLI
├── README.md                # Tài liệu đặc tả (Specifications) và quy tắc nghiệp vụ
├── models/                  # Tầng mô hình miền (Domain Models)
│   ├── __init__.py
│   ├── contact.py           # Thực thể Contact (dữ liệu, update, matches)
│   └── contact_book.py      # Lớp quản lý ContactBook (Composition chứa _contacts)
├── ui/                      # Tầng giao diện người dùng (Presentation)
│   ├── __init__.py
│   └── cli.py               # Giao diện dòng lệnh tương tác ContactBookCLI
└── utils/                   # Tầng tiện ích dùng chung
    ├── __init__.py
    └── validators.py        # Chuẩn hóa SĐT và kiểm tra hợp lệ dữ liệu đầu vào
```

---

## 2. Quy tắc nghiệp vụ (Business Rules)

### 2.1. Quy tắc dữ liệu cho `Contact` (`models/contact.py` & `utils/validators.py`)
| Mã | Quy tắc | Hành vi khi vi phạm |
| :--- | :--- | :--- |
| **BR-01** | **Tên liên hệ (`name`) bắt buộc:** Không được rỗng hoặc chỉ chứa khoảng trắng; khoảng trắng đầu/cuối được tự động cắt bỏ (`strip()`). | Ném `ValueError`. |
| **BR-02** | **Định dạng số điện thoại (`phone`):** Bắt buộc, chỉ được chứa chữ số, dấu `+` ở đầu (tùy chọn) và các ký tự phân tách hợp lệ (` `, `-`, `.`, `(`, `)`). Tổng số chữ số phải nằm trong khoảng **8 đến 15 chữ số**. | Ném `ValueError`. |
| **BR-03** | **Chuẩn hóa số điện thoại (`normalized_phone`):** Mọi thao tác so khớp/kiểm tra trùng lặp đều dựa trên phiên bản đã chuẩn hóa (giữ `+` đầu nếu có + toàn bộ chữ số, bỏ khoảng trắng/dấu gạch). Ví dụ: `0912-345-678` và `0912 345 678` được xem là **cùng một số**. | — |
| **BR-04** | **Email (`email`) tùy chọn:** Được phép để trống (`""`). Nếu có nhập, phải khớp định dạng cơ bản `local@domain.tld` (không chứa khoảng trắng). | Ném `ValueError`. |
| **BR-05** | **Nhóm (`group`) và Địa chỉ (`address`):** `address` tùy chọn (mặc định `""`). Nếu `group` để trống hoặc chỉ có khoảng trắng, tự động gán mặc định là `"Chung"`. | — |
| **BR-06** | **Cập nhật nguyên tử (`Contact.update`):** Tất cả các trường truyền vào đều được kiểm tra hợp lệ trước khi ghi đè; nếu bất kỳ trường nào lỗi, trạng thái hiện tại của `Contact` không bị thay đổi dở dang. | Ném `ValueError`, giữ nguyên dữ liệu cũ. |

### 2.2. Quy tắc quản lý cho `ContactBook` (`models/contact_book.py`)
| Mã | Quy tắc | Hành vi khi vi phạm |
| :--- | :--- | :--- |
| **BR-07** | **Tên sổ danh bạ (`title`):** Không được để trống (mặc định `"Danh bạ cá nhân"`). | Ném `ValueError`. |
| **BR-08** | **Ràng buộc kiểu khi thêm:** Chỉ chấp nhận đối tượng là thể hiện của lớp `Contact`. | Ném `TypeError`. |
| **BR-09** | **Số điện thoại là khóa duy nhất:** Không cho phép hai liên hệ trong cùng một `ContactBook` có cùng `normalized_phone` (áp dụng cho cả thao tác **thêm mới** và **cập nhật sang SĐT mới**). | Ném `ValueError`. |
| **BR-10** | **Tồn tại trước khi cập nhật/xóa:** Thao tác cập nhật hoặc xóa theo số điện thoại yêu cầu liên hệ phải tồn tại trong danh bạ. | Ném `LookupError`. |
| **BR-11** | **Bảo vệ đóng gói danh sách nội bộ:** Danh sách `_contacts` là nội bộ; các phương thức truy vấn (`list_contacts`, `search`, `filter_by_group`) luôn trả về danh sách mới, không cho phép bên ngoài làm biến đổi trực tiếp `_contacts`. | — |
| **BR-12** | **Tìm kiếm không phân biệt hoa/thường:** `search(keyword)` khớp chuỗi con (case-insensitive) trên `name`, `phone`, `normalized_phone`, `email`, `address` và `group`. Từ khóa rỗng trả về toàn bộ danh bạ. Kết quả luôn sắp xếp tăng dần theo `name`. | — |
| **BR-13** | **Lọc theo nhóm:** `filter_by_group(group)` so khớp chính xác tên nhóm (không phân biệt hoa/thường); nhóm rỗng trả về danh sách rỗng `[]`. | — |
| **BR-14** | **Tiêu chí sắp xếp hợp lệ:** `list_contacts(sort_by=...)` chỉ chấp nhận `'name'` (mặc định), `'phone'`, hoặc `'group'` (sắp theo nhóm rồi theo tên). | Ném `ValueError`. |

### 2.3. Quy tắc tương tác CLI (`ui/cli.py`)
- **BR-15 (Giữ nguyên giá trị khi cập nhật):** Ở màn hình cập nhật, nhấn `Enter` (để trống) cho trường nào sẽ giữ nguyên giá trị cũ của trường đó.
- **BR-16 (Xác nhận trước khi xóa):** Thao tác xóa liên hệ yêu cầu người dùng xác nhận tường minh `y`; mọi đầu vào khác sẽ hủy lệnh xóa.
- **BR-17 (Thoát an toàn):** Hỗ trợ thoát bằng lựa chọn `0`, `Ctrl+C` (`KeyboardInterrupt`) hoặc `EOF` (`EOFError`).

---

## 3. Đặc tả kỹ thuật (Specifications)

### 3.1. Mô hình lớp (UML Class Diagram)

```mermaid
classDiagram
    class Contact {
        +name: str
        +phone: str
        +email: str
        +address: str
        +group: str
        +normalized_phone: str
        +update(name, phone, email, address, group) None
        +matches(keyword: str) bool
    }

    class ContactBook {
        +title: str
        -_contacts: list~Contact~
        +add_contact(contact: Contact) None
        +find_by_phone(phone: str) Contact | None
        +search(keyword: str) list~Contact~
        +filter_by_group(group: str) list~Contact~
        +update_by_phone(phone: str, ...) Contact
        +remove_by_phone(phone: str) Contact
        +list_contacts(sort_by: str) list~Contact~
        +list_groups() list~str~
        +count() int
        +__len__() int
    }

    class ContactBookCLI {
        -_book: ContactBook
        -_input: Callable
        -_output: Callable
        +run() None
    }

    ContactBook "1" *-- "0..*" Contact : Composition
    ContactBookCLI "1" --> "1" ContactBook : Controls
```

### 3.2. Đặc tả chức năng CLI

| Phím | Chức năng | Đầu vào chính | Đầu ra |
| :---: | :--- | :--- | :--- |
| `1` | Xem tất cả liên hệ | Tiêu chí sắp xếp: `name` / `phone` / `group` (mặc định `name`) | Bảng danh sách liên hệ đánh STT |
| `2` | Thêm liên hệ mới | `name` (*), `phone` (*), `email`, `address`, `group` | Thông báo `[OK]` hoặc `[Lỗi]` |
| `3` | Tìm kiếm liên hệ | Từ khóa bất kỳ (tên, SĐT, email, địa chỉ, nhóm) | Bảng các liên hệ khớp từ khóa |
| `4` | Lọc liên hệ theo nhóm | Tên nhóm (có gợi ý danh sách nhóm hiện có) | Bảng các liên hệ thuộc nhóm |
| `5` | Cập nhật liên hệ | SĐT cần sửa + các trường mới (Enter để giữ nguyên) | Thông báo liên hệ sau cập nhật |
| `6` | Xóa liên hệ | SĐT cần xóa + xác nhận `y/n` | Thông báo đã xóa hoặc đã hủy |
| `0` | Thoát | — | Kết thúc vòng lặp CLI |

### 3.3. Yêu cầu môi trường & phạm vi lưu trữ
- **Phiên bản Python:** Python 3.10+ (sử dụng cú pháp union `X | None` và `from __future__ import annotations`).
- **Thư viện phụ thuộc:** Chỉ dùng thư viện chuẩn Python (`re`, `sys`, `pathlib`, `collections.abc`), không cần cài thêm gói bên thứ ba.
- **Lưu trữ:** Lưu trữ trong bộ nhớ (in-memory) trong phiên chạy hiện tại; dữ liệu sẽ được khởi tạo mới mỗi lần mở lại ứng dụng.

---

## 4. Cách chạy ứng dụng

Chạy trực tiếp từ thư mục gốc dự án:
```powershell
python "Month1_OOP basic\Week 1\saturday\contact_app\main.py"
```

Hoặc chạy theo dạng module từ thư mục `Month1_OOP basic/Week 1/saturday/`:
```powershell
python -m contact_app.main
```
