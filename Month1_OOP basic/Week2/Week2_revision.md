# 🎯 Tổng kết kiến thức Tuần 2

Bản tổng kết dưới đây hệ thống lại toàn bộ trọng tâm Tuần 2 theo hướng **so sánh nhanh – code chuẩn – bẫy cần tránh**, bám sát tài liệu *Object Oriented Design Python Programming* và bổ sung chi tiết thực chiến cho `cached_property`.

---

## 1. Triết lý "We are all consenting adults" & Quy ước `_` / `__`

Trong Python, không có từ khóa khóa quyền truy cập như `private`, `protected`, `public` hay `final` — mọi thuộc tính và phương thức đều công khai vì ai cũng có thể đọc mã nguồn, thể hiện tinh thần *"We're all adults here"*. Thay vì cưỡng chế bằng cú pháp, Python dùng quy ước dấu gạch dưới để vạch rõ ranh giới **public API** và **phần triển khai nội bộ**:

| Quy ước | Tên gọi & Cơ chế | Tác động thực tế | Khuyến nghị dùng |
| :--- | :--- | :--- | :--- |
| `_name` | **Non-public** (quy ước nội bộ) | Trình thông dịch không chặn; linter cảnh báo; mang thông điệp *"suy nghĩ ba lần trước khi truy cập trực tiếp"* | **Nên dùng** để đánh dấu thuộc tính/hàm nội bộ dễ thay đổi; nên kèm chú thích trong docstring |
| `__name` | **Name mangling** (đổi tên ngầm) | Python ngầm thêm tiền tố `_<classname>` vào tên; vẫn truy cập được từ ngoài nếu cố tình gõ đúng tên đã đổi, không tạo tính riêng tư tuyệt đối | **Hạn chế / tránh dùng** trong code thông thường vì hiếm khi cần và dễ gây nhầm lẫn |
| `__name__` | **Special / Dunder methods** (`__init__`, `__repr__`, `__len__`, `__call__`) | Trình thông dịch xử lý theo cơ chế riêng | **Không tự đặt tên mới** dạng này (tránh đụng tính năng Python tương lai); ưu tiên gọi hàm built-in như `len(obj)` thay vì `obj.__len__()` vì nhanh và rõ hơn |

**Cốt lõi thiết kế:** Đóng gói (encapsulation) không nằm ở việc giấu dữ liệu sau từ khóa `private`, mà nằm ở việc đảm bảo mọi **thay đổi trạng thái** của đối tượng đều đi qua các phương thức của chính lớp đó, giữ public interface đơn giản và ổn định.

---

## 2. `@property`, `setter`, `deleter` — Giữ API gọn gàng khi thêm validation

Ở nhiều ngôn ngữ khác, lập trình viên có thói quen bọc mọi trường dữ liệu bằng `get_name()` / `set_name()` ngay từ đầu — lối viết được tài liệu ví là *"viết C++ bằng giọng Python"*. Python ưu tiên truy cập trực tiếp (`c.name`, `c.name = "red"`).

Khi cần thêm validation hoặc tính toán mà không làm hỏng mã nguồn của người dùng đang gọi `c.name`, `property()` (tạo một **property descriptor**) sẽ ngầm điều hướng thao tác đọc/gán (`=`, `:=`)/xóa (`del`) vào các phương thức cùng tên.

**Quy tắc chọn giữa Attribute, Method và Property:**
* **Attribute thường (danh từ/tính từ):** Mặc định cho dữ liệu, khởi tạo ngay trong `__init__()` (tính toán sớm / *eager*).
* **Method (động từ):** Dùng cho hành động thực sự làm điều gì đó hoặc làm thay đổi trạng thái đối tượng khác.
* **Property (danh từ/tính từ):** Chỉ dùng khi thao tác đọc/gán/xóa cần logic kèm theo như validation, ghi log, proxy sang hệ thống khác, tính toán suy dẫn (như `AverageList.average`, `StockM.middle`), hoặc tính toán trì hoãn (*lazy*).

**Code mẫu chuẩn hóa (gộp validation cho cả khởi tạo và gán):**

```python
class Color:
    def __init__(self, rgb_value: int, name: str) -> None:
        self.rgb_value = rgb_value
        self.name = name  # Đi qua @name.setter thay vì lặp lại câu lệnh if

    @property
    def name(self) -> str:
        """Tên hiển thị của màu sắc."""  # Decorator sao chép docstring từ getter
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError(f"Invalid name {value!r}")
        self._name = cleaned

    @name.deleter
    def name(self) -> None:
        print(f"Deleting color name: {self._name!r}")
        del self._name
```

**Ba lỗi thực chiến cần tránh:**
* **Đệ quy vô hạn (`RecursionError`):** Bên trong `@name.setter` hoặc `@property`, tuyệt đối thao tác trên biến nội bộ `self._name`, không viết `self.name = value` hoặc `return self.name`.
* **Lặp logic kiểm tra ở `__init__`:** Ở bản `Color_VP` trong tài liệu, lệnh `if not name` bị viết lặp lại ở cả `__init__` lẫn setter. Gán `self.name = name` ngay trong `__init__` (như code mẫu trên) giúp dồn validation về một nơi duy nhất.
* **Hiểu lầm về bảo mật / read-only:** Dù có `@property`, người gọi vẫn có thể sửa thẳng `c._name = ""` (phá vỡ hợp đồng giao diện thì tự chịu trách nhiệm); và một property không có setter (chỉ đọc) vẫn đổi giá trị nếu dữ liệu gốc mà nó tính toán bị thay đổi. Nếu một thuộc tính có thể bị xóa và chỉ tồn tại một phần vòng đời (như `NorwegianBlue`), bạn có thể khai báo type hint `self._state: str` trong `__init__` mà chưa gán giá trị để hỗ trợ `mypy`.

---

## 3. Duy trì Class Invariants & Dùng `cached_property`

### Duy trì Class Invariants (Tính bất biến trạng thái)
Dù cụm từ *"class invariants"* không xuất hiện nguyên văn trong tài liệu, các kỹ thuật cốt lõi đảm bảo đối tượng luôn ở trạng thái hợp lệ được thể hiện rất rõ:
* **Khởi tạo đầy đủ trong `__init__()`:** Yêu cầu đủ tham số bắt buộc (như `Point(x, y)` sẽ báo `TypeError` nếu thiếu tọa độ) và khởi tạo mọi thuộc tính tại một nơi duy nhất để cả người đọc lẫn `mypy` dễ kiểm soát.
* **Kiểm tra tại mọi cửa ngõ thay đổi trạng thái:** Đặt ràng buộc và ném `ValueError` / `TypeError` trong setter (như kiểm tra chuỗi rỗng) hoặc phương thức cập nhật dữ liệu.
* **Kiểm tra ràng buộc chéo nhiều trường:** Dùng `pydantic.dataclass` với `@field_validator` (chế độ `before` để làm sạch dữ liệu thô, chế độ `after` mặc định sau khi ép kiểu) kết hợp kiểm tra tổng thể model sau khi validate từng trường để giữ tính nhất quán toàn cục.
* **Ưu tiên dữ liệu bất biến khi phù hợp:** Với đối tượng dữ liệu không cần thay đổi, `NamedTuple` (nhanh hơn frozen `dataclass` khoảng 5%) hoặc frozen `dataclass` giúp ngăn việc gán thêm thuộc tính tùy tiện ngoài khai báo.
* **Giữ hợp đồng kế thừa (Liskov Substitution):** Lớp con phải tuân thủ cùng giao diện/chữ ký của lớp cha; dùng `mypy` hoặc `pyright` để phát hiện sớm sai lệch.

### Tối ưu tính toán đắt tiền: Từ `@property` đến `cached_property`
Tài liệu giới thiệu 3 cách tránh tính toán lặp lại (**không** nhắc trực tiếp tên `functools.cached_property`):
* **Lazy caching thủ công qua `@property` + biến `_content`:** Ví dụ `WebPage.content` chỉ tải trang lần đầu (~0.5 giây), những lần sau trả ngay từ RAM (~0.004 ms).
* **`@functools.lru_cache(maxsize)`:** Lưu kết quả của hàm tốn chi phí (như `binom(52, 6)`), tự loại bỏ mục ít dùng gần đây nhất.
* **Eager precomputation bằng `__post_init__()`:** Phù hợp trong `dataclass` khi giá trị rất đắt để tính nhưng hầu như lúc nào cũng cần dùng tới.

*(Bổ sung từ thư viện chuẩn Python)* **`@functools.cached_property`** chính là bản tự động hóa gọn gàng cho mẫu `WebPage`:

```python
from functools import cached_property
from urllib.request import urlopen

class WebPage:
    def __init__(self, url: str) -> None:
        self.url = url

    @cached_property
    def content(self) -> bytes:
        print("Retrieving New Page...")
        with urlopen(self.url) as response:
            return response.read()
```

Lần đầu truy cập `page.content`, hàm sẽ chạy và ghi kết quả thẳng vào `page.__dict__["content"]`. Từ lần thứ hai trở đi, Python đọc trực tiếp giá trị từ `__dict__` mà không gọi lại hàm tính toán nữa.

**Những lưu ý quan trọng khi dùng `cached_property`:**
* **Nguy cơ cache lỗi thời (*stale cache*):** Nếu dữ liệu nguồn trên đối tượng thay đổi (ví dụ `page.url = "https://..."`), giá trị cũ trong cache **không tự cập nhật**. Chỉ nên dùng khi dữ liệu nguồn bất biến, hoặc chủ động làm mới bằng `del page.content`.
* **Khác `@property` ở khả năng gán đè:** `cached_property` là *non-data descriptor*, nên không đi kèm `@setter`/`@deleter` như `@property` và người ngoài có thể gán đè trực tiếp `page.content = b"..."`.
* **Yêu cầu `__dict__` ghi được:** Cần chú ý nếu lớp dùng `__slots__` (mà không khai báo `'__dict__'`) hoặc `@dataclass(frozen=True)`, vì `cached_property` cần ghi kết quả vào `instance.__dict__`.
* **Đa luồng (Concurrency):** Trong chương trình chạy nhiều luồng, cần cân nhắc khả năng hai luồng cùng kiểm tra thấy chưa có cache và tính toán trùng lặp.

---

## Thử thách tự kiểm tra nhanh (Checklist Tuần 2)

Bạn có thể tự nhẩm câu trả lời cho 3 tình huống nhỏ này để chắc chắn mình đã nắm vững:
1. Nếu một lớp `Rectangle` có `width`, `height` (cho phép sửa qua setter) và `area` — nên dùng `@cached_property` hay `@property` thường cho `area`? Vì sao?
2. Khi viết class `BankAccount`, tại sao gán `self.balance = initial_balance` trong `__init__` lại an toàn và dễ bảo trì hơn `self._balance = initial_balance`?
3. Vì sao bạn nên tránh đặt tên `_balance` thành `__balance` trừ khi thật sự có lý do về xung đột tên khi kế thừa?