# Ghi chú học tập Chương 5: Khi nào nên sử dụng Lập trình Hướng đối tượng (When to Use Object-Oriented Programming)

> **Lưu ý về tài liệu nguồn:** Tài liệu nguồn là bản trích xuất từ sách *Python Object-Oriented Programming (5th Edition)* (PacktPublishing) và **không có đánh số trang**. Các trích dẫn dưới đây được dẫn theo **số mục (Section)**.
>
> **Các phần bị khuyết/cắt gọn trong bản trích xuất nguồn:**
>
> * Không có hình ảnh minh họa (Figure) nào trong phần trích xuất Chương 5 (chỉ có mã QR Discord ở cuối chương).
> * **Mục 5.1:** Đoạn code minh họa 2 hàm thuần túy tính khoảng cách và chu vi đa giác bị khuyết; dòng code `pairs = zip(self.vertices, self.vertices[1:] + self.vertices[:` trong lớp `Polygon` bị cắt mất phần cuối dòng (`1])`).
> * **Mục 5.2 & 5.2.2:** Đoạn code lớp `Color_VP` bị cắt ngang ở phương thức `_set_name`; phần gọi hàm `property()`, ví dụ lớp `NorwegianBlue` (được nhắc tên ở Mục 5.2.3), và đoạn code minh họa cú pháp `@property` decorator ở Mục 5.2.2 đều bị khuyết.
> * **Mục 5.3:** Phần giải thích chi tiết và ví dụ mã nguồn về nguyên lý **DRY (Don't Repeat Yourself)** cũng như các đối tượng quản lý (manager objects) bị khuyết (chỉ xuất hiện ở Mở đầu, Mục 5.5 và Mục 5.6).

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### Nội dung giáo trình (Mở đầu Chương 5)

Sau khi hoàn thành Chương 5, sinh viên cần nắm vững cách áp dụng thực tế các nguyên lý OOP trong Python:

* Cách nhận diện đối tượng (How to recognize objects) trong bài toán thực tế.
* Hiểu sâu hơn về mối quan hệ giữa dữ liệu (Data) và hành vi (Behaviors) — khi nào nên dùng cấu trúc dữ liệu/hàm thông thường, khi nào nên tạo lớp (Class).
* Bọc hành vi vào dữ liệu bằng **thuộc tính (Properties)** trong Python.
* Áp dụng nguyên lý **Không lặp lại chính mình (Don't Repeat Yourself - DRY)** để tránh trùng lặp mã nguồn.
* Chuyển đổi từ các đoạn mã kịch bản dài (Scripts) sang hàm (Functions) và lớp (Classes) dễ bảo trì, dễ kiểm thử.

### Kiến thức bổ sung (Gợi ý từ giảng viên)

**Kiến thức tiên quyết cần có:**

1. Đã nắm vững cách tạo lớp, khởi tạo (`__init__`), kế thừa (Inheritance), hợp thành (Composition) và ngoại lệ (Exceptions) từ Chương 1 đến Chương 4.
2. Biết sử dụng các cấu trúc dữ liệu dựng sẵn của Python (`list`, `tuple`, `dict`, `set`) và hàm (`def`).

---

## 2. Các khái niệm quan trọng, định nghĩa chính xác

### Nội dung giáo trình

1. **Tiêu chuẩn nhận diện Đối tượng (Object) (Mục 5.1 & 5.4):**
   * Đối tượng là thực thể có **cả dữ liệu (Data) và hành vi (Behavior)**.
   * Nếu chỉ có dữ liệu: nên dùng cấu trúc dữ liệu dựng sẵn (`list`, `set`, `dict`, `tuple`).
   * Nếu chỉ có hành vi (không lưu trữ trạng thái): nên dùng hàm (Function) đơn giản.
   * Điểm tối ưu (sweet spot) của OOP là khi một tập hợp dữ liệu và các hàm xử lý chúng luôn đi cùng nhau và đủ phức tạp để cần đóng gói chung.

2. **Thuộc tính truy cập trực tiếp (Direct attribute access) (Mục 5.2 & 5.4):**
   * Theo triết lý Python (*"We're all adults here"*), không cần viết các phương thức `get_*()` và `set_*()` rườm rà ngay từ đầu. Cách làm chuẩn Python (Pythonic) là cho phép truy cập trực tiếp vào thuộc tính (ví dụ: `c.name = "red"`).

3. **Hàm `property()` (Mục 5.2):**
   * Là hàm dựng sẵn của Python dùng để tạo ra một đối tượng **ủy quyền (Proxy object)** giúp các phương thức (getter, setter, deleter) *trông giống như* thuộc tính thông thường khi truy cập.
   * Cho phép thêm logic kiểm tra tính hợp lệ (Validation), ghi nhật ký (Logging), hoặc tính toán mà **không làm thay đổi giao diện công khai (Public interface)** của lớp.

4. **Bộ trang trí (Decorators) (Mục 5.2.2):**
   * Cú pháp dùng để chỉnh sửa định nghĩa hàm hoặc lớp đứng ngay sau nó, giúp việc khai báo `property` trở nên gọn gàng và dễ đọc hơn.

5. **Tính toán sớm (Eager computation) vs. Tính toán lười (Lazy computation) (Mục 5.4):**
   * **Tính toán sớm (Eagerly):** Tính sẵn giá trị thuộc tính ngay trong quá trình khởi tạo `__init__()`.
   * **Tính toán lười (Lazily):** Dùng `property` để trì hoãn việc tính toán, chỉ thực hiện khi giá trị đó thực sự được yêu cầu.

6. **Nguyên lý DRY (Don't Repeat Yourself) (Mở đầu, Mục 5.5 & 5.6):**
   * Không sao chép và dán (copy-paste) mã nguồn trùng lặp; sử dụng kế thừa (Inheritance) hoặc hợp thành (Composition) để tái sử dụng logic duy nhất tại một nơi.

### Kiến thức bổ sung (Giảng viên làm rõ)

* **Descriptor Protocol:** Bên dưới, `property` trong Python thực chất là một *Data Descriptor* cài đặt các phương thức đặc biệt `__get__`, `__set__`, và `__delete__`.
* **Caching với Property:** Khi kết hợp tính toán lười (Lazy) với bộ nhớ đệm (Caching — lưu kết quả vào một biến `_cached_value`), chương trình vừa tiết kiệm tài nguyên lúc khởi tạo, vừa không phải tính lại nhiều lần khi truy cập lặp lại.

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Cơ chế hoạt động của `property()` Proxy (Nội dung giáo trình - Mục 5.2)

Khi một lớp định nghĩa thuộc tính bằng `property(fget, fset, fdel, doc)`:

1. **Bước 1 (Khai báo):** `property()` tạo ra một đối tượng proxy và gắn nó làm thành viên công khai (ví dụ: `name`) của lớp.
2. **Bước 2 (Đọc giá trị - `obj.name`):** Python phát hiện `name` là một `property`, tự động chuyển hướng yêu cầu sang gọi hàm `fget(obj)` (getter).
3. **Bước 3 (Gán giá trị - `obj.name = value`):** Python tự động chuyển hướng sang gọi hàm `fset(obj, value)` (setter). Tại đây có thể kiểm tra điều kiện và ném ra `ValueError` nếu dữ liệu không hợp lệ.
4. **Bước 4 (Xóa thuộc tính - `del obj.name`):** Nếu có định nghĩa `fdel`, Python gọi `fdel(obj)` (hiếm khi dùng trong thực tế).
5. **Bước 5 (Tài liệu hóa - Docstring):** Nếu không truyền tham số `doc`, `property` sẽ tự động sao chép docstring từ hàm getter (`fget`).

### 3.2. Quy trình tiến hóa mã nguồn: Script $\rightarrow$ Function $\rightarrow$ Class (Nội dung giáo trình - Mục 5.1 & 5.3)

1. **Giai đoạn 1 (Thử nghiệm nhanh):** Bắt đầu bằng các biến và cấu trúc dữ liệu dựng sẵn (ví dụ: `square = [(1,1), (1,2), (2,2), (2,1)]`).
2. **Giai đoạn 2 (Phân rã thành hàm):** Khi kịch bản (Script) dài ra, tách các tác vụ thành các hàm nhỏ để dễ đọc và kiểm thử.
3. **Giai đoạn 3 (Đóng gói thành lớp):** Khi nhận thấy một nhóm biến liên quan liên tục được truyền chung qua nhiều hàm khác nhau (ví dụ: `perimeter(polygon)`, `area(polygon)`, `point_in_polygon(polygon, x, y)`), lúc đó cần gom chúng lại thành một lớp (`Polygon`).

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Sơ đồ quyết định: Khi nào nên tạo Lớp (Class)? (Tổng hợp từ Mục 5.1 & 5.4)

```mermaid
flowchart TD
    A["Bắt đầu thiết kế thành phần phần mềm"] --> B{"Có lưu trữ dữ liệu<br/>(Trạng thái - State)?"}
    B -- "Không (Chỉ có hành vi)" --> C["Dùng Hàm (Function)"]
    B -- "Có" --> D{"Có hành vi (Behaviors)<br/>gắn liền với dữ liệu?"}
    D -- "Không (Chỉ có dữ liệu)" --> E["Dùng Cấu trúc dữ liệu dựng sẵn<br/>(list, tuple, dict, set)"]
    D -- "Có (Cả dữ liệu & hành vi)" --> F{"Logic phức tạp hoặc<br/>cần Kế thừa/Hợp thành?"}
    F -- "Đơn giản, nhỏ gọn" --> E
    F -- "Phức tạp, nhiều hàm dùng chung dữ liệu" --> G["Định nghĩa Lớp (Class)<br/>(Sweet spot của OOP)"]
```

### 4.2. Sơ đồ cơ chế Ủy quyền (Proxy) của `property` (Minh họa Mục 5.2)

```mermaid
sequenceDiagram
    participant Client as Mã nguồn gọi (Client)
    participant Proxy as Đối tượng property (c.name)
    participant Setter as _set_name(self, value)
    participant State as Trạng thái nội bộ (self._name)

    Client->>Proxy: c.name = "red"
    Proxy->>Setter: Chuyển hướng gọi _set_name("red")
    alt Tên hợp lệ (không rỗng)
        Setter->>State: Gán self._name = "red"
    else Tên rỗng ("")
        Setter-->>Client: Ném ngoại lệ ValueError
    end
```

### 4.3. Bảng quyết định chọn Thuộc tính, Property hay Phương thức (Tổng hợp từ Mục 5.2.3 & 5.4)

| Loại thành viên | Khi nào nên dùng? | Cách gọi | Ví dụ |
| :--- | :--- | :--- | :--- |
| **Thuộc tính thường (Attribute)** | Chỉ lưu trữ/đọc dữ liệu trực tiếp, không cần kiểm tra hay tính toán phụ. | `obj.attr` | `c.rgb_value` |
| **Thuộc tính `property`** | Cần kiểm tra hợp lệ (Validation), ghi log, hoặc tính toán lười (Lazy) nhưng vẫn muốn giao diện trông như dữ liệu (tên là **danh từ**). | `obj.prop` | `c.name` (có kiểm tra rỗng) |
| **Phương thức (Method)** | Thực hiện một **hành động** rõ rệt (tên là **động từ**), có thể nhận thêm tham số hoặc thay đổi trạng thái phức tạp. | `obj.do_action()` | `polygon.add_point(p)` |

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### 5.1. Ví dụ từ giáo trình: Mô hình hóa Đa giác `Point` & `Polygon` (Mục 5.1)

*(Ghi chú: Dòng `pairs = zip(...)` trong bản trích xuất bị cắt mất ký tự cuối `1])`, giảng viên đã khôi phục lại cho đúng cú pháp để chạy được).*

```python
from math import hypot

class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def distance(self, other: "Point") -> float:
        return hypot(self.x - other.x, self.y - other.y)

class Polygon:
    def __init__(self) -> None:
        self.vertices: list[Point] = []

    def add_point(self, point: Point) -> None:
        self.vertices.append(point)

    def perimeter(self) -> float:
        pairs = zip(self.vertices, self.vertices[1:] + self.vertices[:1])
        return sum(p1.distance(p2) for p1, p2 in pairs)
```

**Giải thích từng phần:**
* `Point`: Đóng gói tọa độ `(x, y)` và hành vi tính khoảng cách `distance()`.
* `Polygon`: Dùng kỹ thuật hợp thành (Composition) chứa danh sách các đỉnh `self.vertices: list[Point]`.
* `zip(self.vertices, self.vertices[1:] + self.vertices[:1])`: Ghép cặp từng đỉnh liên tiếp `(p0, p1), (p1, p2), ..., (pn, p0)` để khép kín chu vi đa giác, sau đó dùng `sum()` tính tổng khoảng cách.

**Kết quả mong đợi (Kiểm thử bổ sung):**
```python
>>> square = Polygon()
>>> for x, y in [(1, 1), (1, 2), (2, 2), (2, 1)]:
...     square.add_point(Point(x, y))
>>> square.perimeter()
4.0
```

### 5.2. Ví dụ từ giáo trình: So sánh `Color` (kiểu Java) vs `Color_Py` (kiểu Python) (Mục 5.2)

```python
# Cách viết Pythonic (Mục 5.2)
class Color_Py:
    def __init__(self, rgb_value: int, name: str) -> None:
        self.rgb_value = rgb_value
        self.name = name
```

**Kết quả mong đợi (Mục 5.2):**
```python
>>> c = Color_Py(0xff0000, "bright red")
>>> c.name
'bright red'
>>> c.name = "red"
>>> c.name
'red'
```

### 5.3. Ví dụ bổ sung (Giảng viên hoàn thiện `@property` được nhắc ở Mục 5.2.2)

*(Lưu ý: Đây là **kiến thức bổ sung**, không trích nguyên văn từ giáo trình vì bản trích xuất bị khuyết đoạn code decorator).*

```python
class ColorDecorator:
    def __init__(self, rgb_value: int, name: str) -> None:
        self.rgb_value = rgb_value
        self.name = name  # Tự động gọi @name.setter để kiểm tra hợp lệ!

    @property
    def name(self) -> str:
        """Tên của màu sắc."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value:
            raise ValueError(f"Invalid name {value!r}")
        self._name = value

c = ColorDecorator(0xff0000, "red")
print(c.name)        # Kết quả: red
# c.name = ""        # Sẽ ném ra: ValueError: Invalid name ''
```

---

## 6. Các lỗi phổ biến và cách tránh

### Nội dung giáo trình

1. **Viết getter/setter rườm rà theo thói quen Java/C++ (Mục 5.2):**
   * *Hậu quả:* Mã nguồn dài dòng (`c.set_name("red")`), không tự nhiên trong Python.
   * *Cách tránh:* Bắt đầu bằng thuộc tính truy cập trực tiếp (`c.name = "red"`). Chỉ chuyển sang dùng `@property` khi thực sự cần thêm logic kiểm tra hoặc tính toán.

2. **Thay đổi giao diện từ thuộc tính trực tiếp sang phương thức `set_*()` sau khi đã triển khai (Mục 5.2):**
   * *Hậu quả:* Phá vỡ toàn bộ mã nguồn của đồng đội/client đang gọi `c.name = ...`.
   * *Cách tránh:* Dùng `property()` để giữ nguyên cú pháp `c.name = ...` trong khi vẫn chèn được logic xử lý mới bên dưới.

3. **Lạm dụng lớp (Over-engineering) cho dữ liệu hoặc hàm đơn giản (Mục 5.1):**
   * *Hậu quả:* Tăng độ phức tạp không cần thiết.
   * *Cách tránh:* Tận dụng `list`, `dict`, `tuple` và hàm thuần túy cho đến khi thấy rõ nhu cầu đóng gói trạng thái và hành vi chung.

4. **Ghi đè `__init__()` ở lớp con với chữ ký (Signature) khác biệt quá lớn (Mục 5.1):**
   * *Hậu quả:* Bị các công cụ kiểm tra kiểu như **Pyright** cảnh báo lỗi vi phạm nguyên lý thay thế.

5. **Sao chép và dán (Copy-paste) mã nguồn thay vì tái cấu trúc (Mục 5.5):**
   * *Cách tránh:* Luôn tự hỏi có thể gom phần trùng lặp bằng Kế thừa (Inheritance), Hợp thành (Composition) hoặc tách hàm chung không (Nguyên lý DRY).

### Kiến thức bổ sung

6. **Đệ quy vô hạn (`RecursionError`) trong `@property`:**
   * *Nguyên nhân:* Bên trong getter `def name(self):` lại viết `return self.name` thay vì `return self._name`.
   * *Cách tránh:* Luôn lưu trữ giá trị thực trong thuộc tính nội bộ có dấu gạch dưới (`self._name`).

---

## 7. So sánh các công nghệ hoặc phương pháp liên quan

### 7.1. Getter/Setter truyền thống vs. Python `property` (Nội dung giáo trình - Mục 5.2)

| Tiêu chí | Getter / Setter truyền thống (`get_x`, `set_x`) | Python `property` (`@property`) |
| :--- | :--- | :--- |
| **Cú pháp truy cập** | `obj.set_name("red")`, `obj.get_name()` | `obj.name = "red"`, `obj.name` |
| **Tính tương thích ngược** | Phải viết sẵn từ đầu để tránh sửa mã client sau này. | Bắt đầu bằng thuộc tính thường, nâng cấp lên `property` không cần sửa mã client. |
| **Độ gọn gàng (Pythonic)** | Rườm rà, nhiều mã thừa (boilerplate). | Gọn gàng, tự nhiên, che mờ ranh giới giữa dữ liệu và hành vi. |

### 7.2. Tính toán sớm (Eager) vs. Tính toán lười (Lazy) (Nội dung giáo trình - Mục 5.4)

| Tiêu chí | Tính toán sớm (Eager - trong `__init__`) | Tính toán lười (Lazy - dùng `property`) |
| :--- | :--- | :--- |
| **Thời điểm tính toán** | Ngay khi khởi tạo đối tượng. | Chỉ khi thuộc tính được truy cập. |
| **Ưu điểm** | Truy cập nhiều lần rất nhanh (giá trị đã có sẵn). | Khởi tạo đối tượng nhanh; không tốn công tính nếu thuộc tính không bao giờ được dùng. |
| **Nhược điểm** | Lãng phí CPU nếu giá trị không được dùng; dễ bị cũ nếu dữ liệu gốc thay đổi. | Tốn chi phí tính lại mỗi lần gọi (trừ khi kết hợp thêm kỹ thuật caching). |

---

## 8. 10 câu hỏi ôn tập kèm đáp án

1. **Câu 1 (Mục 5.1):** Khi nào nên dùng cấu trúc dữ liệu dựng sẵn (`list`, `dict`), khi nào dùng hàm, và khi nào nên tạo lớp (`class`)?
   * *Đáp án:* Chỉ có dữ liệu $\rightarrow$ dùng cấu trúc dữ liệu dựng sẵn; chỉ có hành vi không trạng thái $\rightarrow$ dùng hàm; có cả dữ liệu và hành vi gắn kết đủ phức tạp $\rightarrow$ dùng lớp.
2. **Câu 2 (Mục 5.1):** Dấu hiệu nào cho thấy một chương trình viết bằng hàm và biến rời rạc nên được tái cấu trúc (refactor) thành lớp?
   * *Đáp án:* Khi bạn thấy mình liên tục phải truyền cùng một tập hợp các biến liên quan vào nhiều hàm khác nhau.
3. **Câu 3 (Mục 5.2):** Tại sao Python không khuyến khích viết sẵn các phương thức `get_*()` và `set_*()` cho mọi thuộc tính?
   * *Đáp án:* Vì Python không có biến `private` thực sự, không cần giao diện nhị phân cố định như C++/Java, và Python đã có `property()` để bổ sung logic sau này mà không làm vỡ giao diện.
4. **Câu 4 (Mục 5.2):** Hàm dựng sẵn `property()` có thể nhận tối đa bao nhiêu tham số? Đó là những tham số nào?
   * *Đáp án:* 4 tham số: hàm getter (`fget`), hàm setter (`fset`), hàm deleter (`fdel`), và chuỗi tài liệu (`doc`).
5. **Câu 5 (Mục 5.2):** Nếu không truyền tham số `doc` vào `property()`, docstring của property sẽ được lấy từ đâu?
   * *Đáp án:* Tự động sao chép từ docstring của tham số đầu tiên — hàm getter.
6. **Câu 6 (Mục 5.2.2):** Cách viết nào trong Python giúp định nghĩa `property` dễ đọc hơn so với việc gọi hàm `property()` thủ công?
   * *Đáp án:* Sử dụng cú pháp decorator (`@property`, `@<name>.setter`).
7. **Câu 7 (Mục 5.3):** Hai lý do chính khiến ta vẫn cần tái cấu trúc một đoạn script đang "chạy được" thành hàm và lớp là gì?
   * *Đáp án:* (1) Cần lý do/cơ sở để tin rằng nó hoạt động đúng (khả năng kiểm thử); (2) Cần khả năng thích nghi và bảo trì khi yêu cầu thay đổi.
8. **Câu 8 (Mục 5.4):** Phân biệt tính toán sớm (Eager) và tính toán lười (Lazy) cho thuộc tính dẫn xuất.
   * *Đáp án:* Eager tính ngay trong `__init__()`; Lazy dùng `property` để chỉ tính khi có yêu cầu truy cập.
9. **Câu 9 (Mục 5.5):** Theo gợi ý thực hành của giáo trình, nếu tên một phương thức không phải là động từ (không biểu thị hành động), ta nên cân nhắc làm gì?
   * *Đáp án:* Cân nhắc viết lại nó thành một `property`.
10. **Câu 10 (Mục 5.6):** Nguyên lý DRY là viết tắt của cụm từ gì và hai kỹ thuật OOP nào thường được dùng để đạt được DRY?
    * *Đáp án:* *Don't Repeat Yourself*. Hai kỹ thuật chính là Kế thừa (Inheritance) và Hợp thành (Composition).

---

## 9. 5 bài tập thực hành tăng dần độ khó

*(Các bài tập dưới đây là **kiến thức bổ sung** do giảng viên thiết kế bám sát mục tiêu Chương 5)*

1. **Bài 1 (Cơ bản - Property Validation):** Tạo lớp `Temperature` lưu nhiệt độ Celsius (`_celsius`). Dùng `@property` và `@celsius.setter` để đảm bảo nhiệt độ không bao giờ thấp hơn độ không tuyệt đối ($-273.15^\circ\text{C}$), nếu thấp hơn thì ném ra `ValueError`.
2. **Bài 2 (Trung bình - Computed/Lazy Property):** Mở rộng lớp `Temperature` ở Bài 1, thêm thuộc tính chỉ đọc (read-only property) `fahrenheit` tự động tính công thức $F = C \times 1.8 + 32$ mỗi khi được truy cập.
3. **Bài 3 (Trung bình khá - Refactor từ Script sang Class):** Cho danh sách các từ điển sản phẩm `[{'name': 'Pen', 'price': 5, 'qty': 10}, ...]`. Hãy viết lại thành hai lớp `Product` (có property `total_value`) và `Inventory` (quản lý danh sách sản phẩm và tính tổng giá trị kho).
4. **Bài 4 (Khá - Lazy Property có Caching):** Tạo lớp `WebPage` nhận `url: str`. Dùng `@property` tên `content` để giả lập tải dữ liệu (chỉ tải lần đầu tiên khi `self._content is None`, các lần sau trả về dữ liệu đã lưu đệm). Thêm phương thức `refresh()` để xóa bộ nhớ đệm.
5. **Bài 5 (Nâng cao - Áp dụng DRY):** Xây dựng 2 lớp `TextFileProcessor` và `CSVFileProcessor` cùng có quy trình: đọc tệp $\rightarrow$ xử lý nội dung $\rightarrow$ ghi kết quả. Hãy tái cấu trúc bằng một lớp cha chung (hoặc hợp thành) để loại bỏ hoàn toàn mã nguồn đọc/ghi bị lặp lại.

---

## 10. Mini Project áp dụng kiến thức của chương

*(Đề bài **kiến thức bổ sung** do giảng viên thiết kế tổng hợp kỹ năng Chương 5)*

### Tên dự án: Hệ thống Quản lý Đa giác & Hình học 2D (Smart Geometry Manager)

**Mục tiêu:** Mở rộng ví dụ `Point` và `Polygon` của **Mục 5.1**, kết hợp `@property` (validation + lazy computation) và nguyên lý **DRY**.

**Yêu cầu thiết kế:**
1. **Lớp `Point`:**
   * Lưu tọa độ `x: float`, `y: float` (truy cập trực tiếp theo kiểu Pythonic).
   * Phương thức `distance(other: Point) -> float`.
2. **Lớp `Polygon`:**
   * Lưu danh sách đỉnh `_vertices: list[Point]`.
   * `@property` `perimeter -> float`: Tính chu vi theo kiểu **Lazy** (kèm caching: chỉ tính lại khi danh sách đỉnh thay đổi qua `add_point()`).
   * `@property` `num_vertices -> int`: Thuộc tính chỉ đọc trả về số đỉnh.
   * Phương thức `add_point(point: Point) -> None`: Thêm đỉnh mới và vô hiệu hóa (invalidate) bộ nhớ đệm chu vi.
3. **Lớp con `RegularPolygon(Polygon)` (Áp dụng DRY):**
   * Nhận `num_sides: int` và `side_length: float`.
   * Dùng `@property` kiểm tra `num_sides >= 3` và `side_length > 0` (ném `ValueError` nếu sai).
   * Ghi đè `perimeter` để tính nhanh $n \times \text{side\_length}$ mà không cần lặp qua từng đỉnh.
4. **Kiểm thử:** Viết kịch bản chạy thử với `assert` kiểm chứng cả trường hợp hợp lệ, trường hợp ném `ValueError`, và kiểm chứng cơ chế caching của `perimeter`.