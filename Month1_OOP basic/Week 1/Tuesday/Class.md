# Ghi chú học tập Chương 2: Đối tượng trong Python (Objects in Python)

> **Lưu ý về tài liệu nguồn:** Tài liệu nguồn cung cấp là bản trích xuất từ sách *Python Object-Oriented Programming (5th Edition)* (PacktPublishing) và **không có đánh số trang**. Do đó, các trích dẫn sẽ dẫn theo **số mục (Section)** và **số hình (Figure)**.
>
> **Các phần bị khuyết/cắt gọn trong bản trích xuất nguồn:**
> - Tiêu đề mục `2.2` và phần giải thích chi tiết cú pháp chú thích kiểu (Type hints).
> - Nội dung chi tiết của mục `2.3.2.1 Talking about yourself` (chỉ có tiêu đề).
> - Đoạn mã nguồn minh họa phương thức `__init__()` trong mục `2.3.3` (chỉ có phần thảo luận lỗi và kiểm tra bằng `mypy`).
> - Các mục `2.7` và `2.8` (liên quan đến `PyPI`, `pip`, `venv`, `absolute/relative imports` — các nội dung này chỉ xuất hiện tóm tắt ở phần mở đầu, mục `2.9 Recall` và `2.11 Summary`).
> - Các hình ảnh `Figure 2.1`, `Figure 2.2`, `Figure 2.3` đều **đọc được rõ ràng**.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### Nội dung giáo trình (Mở đầu Chương 2 & Mục 2.1)
Sau khi hoàn thành Chương 2, sinh viên cần nắm vững:
- Chú thích kiểu (Type hints) trong Python.
- Cách tạo lớp (Class) và khởi tạo đối tượng (Object instantiation) trong Python.
- Sử dụng kỹ thuật hợp thành (Composition) để xây dựng các đối tượng phức tạp hơn.
- Tổ chức các lớp vào các mô-đun (Modules) và gói (Packages).
- Truy cập thành viên lớp (Class members) một cách hợp lý, bảo vệ trạng thái nội bộ (Internal state) của đối tượng.
- Làm việc với các gói bên thứ ba từ kho lưu trữ Python Package Index (`PyPI`).
- Quản lý môi trường ảo (Virtual environments).

**Yêu cầu kỹ thuật (Mục 2.1):**
- Mã nguồn tham khảo nằm tại thư mục `ch_02` trong kho lưu trữ GitHub: `PacktPublishing/Python-Object-Oriented-Programming-5E`.
- Môi trường thử nghiệm (dẫn từ Mục 1.1): Python 3.12 / 3.13 và công cụ `uv`.

### Kiến thức bổ sung (Gợi ý từ giảng viên)
**Kiến thức tiên quyết cần có trước khi học chương này:**
1. Nắm vững các khái niệm thiết kế hướng đối tượng (OOD) cơ bản từ Chương 1: Đối tượng (Object), Lớp (Class), Thuộc tính (Attribute), Hành vi (Behavior), Đóng gói (Encapsulation) và sơ đồ lớp UML cơ bản.
2. Thành thạo cú pháp Python cơ bản: biến, hàm (`def`), kiểu dữ liệu dựng sẵn (`int`, `str`, `list`, `dict`, `tuple`), câu lệnh điều kiện và vòng lặp.

---

## 2. Các khái niệm quan trọng, định nghĩa chính xác

### Nội dung giáo trình
1. **Hai quy tắc cốt lõi của đối tượng trong Python (Mục 2.1 / phần đầu Chương 2):**
   - *Mọi thứ trong Python đều là đối tượng (Everything in Python is an object).* Python không có "kiểu nguyên thủy" (Primitive types) tách biệt như một số ngôn ngữ khác.
   - *Mọi đối tượng đều được định nghĩa bằng cách là một thực thể (Instance) của ít nhất một lớp (Class).*
2. **Biến (Variable) và Đối tượng (Object) (Figure 2.1):**
   - Biến trong Python không có kiểu dữ liệu riêng; nó chỉ là một cái tên (Name) tham chiếu đến một đối tượng. Kiểu (`type`), định danh (`id`), và giá trị băm (`hash`) thuộc về đối tượng, không thuộc về biến.
3. **Phương thức (Method) và tham số `self` (Mục 2.3.2):**
   - Phương thức là các hành vi (Behaviors) được định nghĩa bên trong lớp để thao tác trên thuộc tính của đối tượng.
   - Tham số `self` là tham số bắt buộc (đôi khi được gọi là biến thực thể - instance variable) đại diện cho chính đối tượng đang gọi phương thức.
4. **Hợp thành (Composition) vs. Tụ hợp (Aggregation) (Mục 2.4, Figure 2.2 & 2.3):**
   - **Hợp thành (Composition):** Mối quan hệ sở hữu chặt chẽ theo quy tắc *"đối tượng tổng hợp kiểm soát vòng đời của các thành phần"* (*"a composite controls the composition"*). Khi đối tượng cha (`Board`) không còn được sử dụng, các đối tượng con (`Position`) cũng không còn cần thiết. Biểu diễn trong UML bằng **hình thoi đặc (filled-in diamond)**.
   - **Tụ hợp (Aggregation):** Mối quan hệ lỏng lẻo hơn, đối tượng thành phần có thể tồn tại độc lập. Ví dụ: một quân cờ (`Piece`) có thể gắn với một vị trí (`Position`), nhưng khi bị ăn (captured), nó không còn vị trí nữa mà vẫn tồn tại. Biểu diễn trong UML bằng **hình thoi rỗng (open diamond)**.
5. **Kiểm soát truy cập (Access control) theo triết lý Python (Mục 2.5 & 2.9):**
   - Python không có từ khóa `private`, `protected`, hay `final`. Mọi phương thức và thuộc tính đều công khai (public) theo triết lý *"Chúng ta đều là người lớn ở đây"* (*"We're all adults here"*).
   - Quy ước đặt tên một dấu gạch dưới đơn (`_name`) để đánh dấu chi tiết cài đặt nội bộ (non-public), có thể thay đổi trong tương lai.
   - Tránh dùng hai dấu gạch dưới (`__name`) vì hiếm khi cần thiết và dễ gây nhầm lẫn.
6. **Mô-đun (Module) và Gói (Package) (Mục 2.6 & 2.9):**
   - **Mô-đun (Module):** Đơn giản là một tệp mã nguồn Python (`.py`).
   - **Gói (Package):** Cách nhóm các mô-đun ở cấp độ cao hơn để tổ chức mã nguồn lớn.
   - Python được gọi là ngôn ngữ *"đã kèm pin"* (*"batteries included"*) nhờ thư viện chuẩn (Standard library) đồ sộ.
7. **Hàm tạo (Constructor) vs. Hàm khởi tạo (Initializer) (Mục 2.9 & 2.11):**
   - Python phân biệt giữa hàm tạo (tạo đối tượng) và hàm khởi tạo (thiết lập thuộc tính ban đầu cho đối tượng bằng phương thức đặc biệt `__init__()`).

### Kiến thức bổ sung (Giảng viên làm rõ)
- **Constructor trong Python:** Thực chất là phương thức `__new__(cls, ...)`, chịu trách nhiệm cấp phát bộ nhớ và trả về một thực thể mới. Sau đó, Python tự động gọi `__init__(self, ...)` để khởi tạo trạng thái cho thực thể đó.
- **Name Mangling:** Cơ chế của dấu gạch dưới kép (`__attr`) trong Python tự động đổi tên thuộc tính thành `_ClassName__attr` nhằm tránh xung đột tên khi kế thừa, chứ không thực sự "khóa" quyền truy cập tuyệt đối.

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Cơ chế gán biến và tham chiếu đối tượng (Nội dung giáo trình - Figure 2.1)
Khi thực thi đoạn lệnh:
```python
a_string_variable = "Hello, world!"
a_string_variable = 42
```
1. **Bước 1:** Python tạo một đối tượng thuộc lớp `str` chứa `"Hello, world!"` (có `id`, `type=str`, `hash` riêng). Tên biến `a_string_variable` được gắn (bound) trỏ tới đối tượng này.
2. **Bước 2:** Python tạo một đối tượng mới thuộc lớp `int` chứa `42` (có `type=int`, `hash=42`). Tên biến `a_string_variable` được di chuyển sang trỏ tới đối tượng mới này.
*(Lưu ý từ giáo trình: Việc đặt tên `a_string_variable` rồi gán số nguyên là rất dễ gây hiểu nhầm cho người đọc mã).*

### 3.2. Vòng đời tạo và sử dụng một đối tượng từ lớp (Nội dung giáo trình - Mục 2.1, 2.3 & 2.9)
1. **Định nghĩa lớp:** Câu lệnh `class` tạo ra một đối tượng lớp (bản thân lớp này là thực thể của lớp `type`).
2. **Khởi tạo thực thể (Instantiation):** Khi gọi `Point()`, đối tượng lớp sẽ tạo ra một thực thể mới và gọi phương thức `__init__()` để thiết lập các thuộc tính ban đầu.
3. **Gọi phương thức:** Khi gọi `point1.move(3.0, 4.0)`, Python tự động truyền chính đối tượng `point1` vào tham số đầu tiên `self` của phương thức `move`.
4. **Kiểm tra kiểu tĩnh (Static type checking):** Công cụ như `mypy` (chạy qua `mypy src` hoặc `uvx tool run mypy src` - Mục 2.3.3) sẽ đọc các chú thích kiểu (`x: float`, `-> None`) để phát hiện lỗi kiểu dữ liệu trước khi chạy chương trình.

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Sơ đồ tham chiếu biến tới đối tượng (Chuyển thể từ Figure 2.1 - Giáo trình)

```mermaid
flowchart LR
    subgraph Step1["Bước 1: Gán chuỗi"]
        V1["Biến: a_string_variable"] --> O1["Đối tượng: 'Hello, world!'<br/>type = str<br/>id = 140214245924432<br/>hash = 8275030067265638305"]
    end
    subgraph Step2["Bước 2: Gán lại số nguyên"]
        V2["Biến: a_string_variable"] --> O2["Đối tượng: 42<br/>type = int<br/>id = 140214245924432<br/>hash = 42"]
    end
    Step1 --> Step2
```

### 4.2. Sơ đồ lớp bàn cờ vua: Hợp thành & Tụ hợp (Chuyển thể từ Figure 2.2 & 2.3 - Giáo trình)

```mermaid
classDiagram
    class Board {
        +positions: dict[tuple[str, int], Position]
    }
    class Position {
        +file: str
        +rank: str
        +piece: Piece
    }
    class Piece {
        +name: str
    }

    Board "1" *-- "64" Position : Composition (Hợp thành)
    Position "0,1" o-- "0,1" Piece : Aggregation (Tụ hợp)
```
*(Ghi chú: Trong Mermaid, `*--` biểu diễn hình thoi đặc - Composition, và `o--` biểu diễn hình thoi rỗng - Aggregation, khớp chính xác với Figure 2.3 của giáo trình).*

### 4.3. Bảng quy ước mức độ truy cập trong Python (Tổng hợp từ Mục 2.5 - Giáo trình)

| Quy ước đặt tên | Ý nghĩa trong Python | Khuyến nghị từ giáo trình |
| :--- | :--- | :--- |
| `name` (Không gạch dưới) | Công khai (Public interface) | Dùng cho các thuộc tính và phương thức mà đối tượng khác được phép tương tác. |
| `_name` (1 gạch dưới) | Nội bộ (Non-public) | **Nên dùng** để đánh dấu chi tiết cài đặt (implementation details) có thể thay đổi. |
| `__name` (2 gạch dưới) | Gợi ý mạnh về tính riêng tư (Name mangling) | **Không nên dùng** trong mã nguồn thông thường vì dễ gây rắc rối và hiểu nhầm. |

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### 5.1. Ví dụ từ giáo trình: Lớp `Point` (Mục 2.3.2.2)

```python
from __future__ import annotations
import math

class Point:
    def move(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def reset(self) -> None:
        self.move(0.0, 0.0)

    def calculate_distance(self, other: Point) -> float:
        return math.hypot(self.x - other.x, self.y - other.y)
```

**Giải thích từng phần:**
- `from __future__ import annotations`: Cho phép sử dụng tên lớp `Point` làm chú thích kiểu ngay bên trong chính định nghĩa của lớp `Point` (như `other: Point`).
- `def move(self, x: float, y: float) -> None:`: Phương thức nhận tọa độ `x`, `y` kiểu `float`, gán vào thuộc tính thực thể `self.x`, `self.y`. Vì không có lệnh `return`, Python ngầm trả về `None` (được chú thích bằng `-> None`).
- `def reset(self) -> None:`: Tái sử dụng phương thức `self.move(0.0, 0.0)` để đưa điểm về gốc tọa độ.
- `def calculate_distance(self, other: Point) -> float:`: Nhận một đối tượng `Point` khác và dùng `math.hypot` tính khoảng cách Euclid $\sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$.

**Kết quả mong đợi (Mục 2.3.2.2):**
```python
>>> point1 = Point()
>>> point1.reset()
>>> print(point1.calculate_distance(point1))
0.0
```

### 5.2. Ví dụ bổ sung (Giảng viên minh họa `__init__` được nhắc tới ở Mục 2.3.3 & 2.9)
*(Lưu ý: Đoạn code dưới đây là **kiến thức bổ sung**, không lấy nguyên văn từ giáo trình vì bản trích xuất bị khuyết đoạn code này).*

```python
from __future__ import annotations
import math

class Point:
    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        self.move(x, y)

    def move(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def calculate_distance(self, other: Point) -> float:
        return math.hypot(self.x - other.x, self.y - other.y)

p1 = Point(3.0, 4.0)
p2 = Point()  # Mặc định (0.0, 0.0)
print(p1.calculate_distance(p2))
```
**Kết quả mong đợi:**
```text
5.0
```

---

## 6. Các lỗi phổ biến và cách tránh

### Nội dung giáo trình
1. **Truy cập thuộc tính chưa được khởi tạo (`AttributeError`) (Mục 2.3.3):**
   - *Nguyên nhân:* Tạo đối tượng `p = Point()` nhưng chưa gọi `move()` hoặc `reset()`, sau đó truy cập `p.x` hoặc `p.y`.
   - *Cách tránh:* Luôn khai báo và khởi tạo mọi thuộc tính cần thiết bên trong phương thức `__init__()`, có thể cung cấp giá trị mặc định.
2. **Gán thuộc tính tùy tiện bên ngoài lớp (Mục 2.3.1):**
   - *Nguyên nhân:* Dùng dấu chấm `obj.new_attr = 5` trực tiếp trên đối tượng mà không khai báo trong lớp.
   - *Cách tránh:* Khai báo thuộc tính rõ ràng trong `__init__()` kèm chú thích kiểu (type hints) để người đọc và các công cụ như `mypy` có thể kiểm tra được.
3. **Lạm dụng dấu gạch dưới kép (`__attr`) để ép buộc `private` (Mục 2.5):**
   - *Nguyên nhân:* Thói quen từ Java/C++ muốn khóa chặt dữ liệu.
   - *Cách tránh:* Dùng dấu gạch dưới đơn (`_attr`) để quy ước nội bộ và tuân thủ nguyên lý đóng gói (Encapsulation) ở mức thiết kế.
4. **Tạo cấu trúc gói lồng nhau quá sâu hoặc phụ thuộc chằng chịt (Spaghetti code) (Mục 2.6 & 2.9):**
   - *Cách tránh:* Tuân thủ nguyên tắc *"phẳng tốt hơn lồng nhau"* (*"flat is better than nested"*) và thiết kế mỗi lớp độc lập, đóng gói gọn gàng như *"bánh ravioli"* thay vì rối rắm như *"mì spaghetti"*.

### Kiến thức bổ sung
5. **Quên tham số `self` khi định nghĩa phương thức:**
   - *Lỗi gặp phải:* `TypeError: method() takes 0 positional arguments but 1 was given`.
   - *Cách tránh:* Luôn đặt `self` làm tham số đầu tiên cho mọi phương thức thực thể (instance method).

---

## 7. So sánh các công nghệ hoặc phương pháp liên quan

### 7.1. Hợp thành (Composition) vs. Tụ hợp (Aggregation) (Nội dung giáo trình - Mục 2.4)

| Tiêu chí | Hợp thành (Composition) | Tụ hợp (Aggregation) |
| :--- | :--- | :--- |
| **Mức độ sở hữu** | Chặt chẽ (Phần tử con thuộc sở hữu hoàn toàn của phần tử cha). | Lỏng lẻo (Phần tử con chỉ liên kết tạm thời). |
| **Vòng đời (Lifecycle)** | Khi cha bị hủy, con cũng không còn ý nghĩa/bị hủy theo. | Con có thể tồn tại độc lập với cha. |
| **Ký hiệu UML** | Hình thoi đặc (`*--`). | Hình thoi rỗng (`o--`). |
| **Ví dụ giáo trình** | `Board` chứa 64 `Position`. | `Position` chứa 0 hoặc 1 `Piece`. |

### 7.2. Kiểm soát truy cập: Python vs. Java/C++ (Nội dung giáo trình - Mục 2.5)

| Tiêu chí | Python | Java / C++ |
| :--- | :--- | :--- |
| **Từ khóa truy cập** | Không có (`public`, `private`, `protected`, `final`). | Có đầy đủ các từ khóa kiểm soát nghiêm ngặt. |
| **Triết lý** | *"We're all adults here"* — dựa trên quy ước (`_name`). | Cưỡng chế ở mức trình biên dịch (Compiler-enforced). |
| **Đóng gói (Encapsulation)** | Đạt được nhờ thiết kế phương thức quản lý trạng thái tốt. | Đạt được nhờ kết hợp thiết kế và ẩn thông tin bắt buộc. |

---

## 8. 10 câu hỏi ôn tập kèm đáp án

1. **Câu 1 (Mục 2.1):** Hai quy tắc cốt lõi về đối tượng trong Python là gì?
   - *Đáp án:* (1) Mọi thứ trong Python đều là đối tượng; (2) Mọi đối tượng đều là thực thể của ít nhất một lớp.
2. **Câu 2 (Figure 2.1):** Trong Python, kiểu dữ liệu (`type`) thuộc về biến hay thuộc về đối tượng?
   - *Đáp án:* Thuộc về đối tượng. Biến chỉ là một cái tên tham chiếu đến đối tượng đó.
3. **Câu 3 (Mục 2.3):** Toán tử nào dùng để kiểm tra hai biến có đang trỏ tới cùng một đối tượng duy nhất trong bộ nhớ hay không?
   - *Đáp án:* Toán tử `is` (ví dụ: `a is b`).
4. **Câu 4 (Mục 2.3.2):** Nếu một phương thức trong Python không có câu lệnh `return` tường minh, nó trả về gì và nên chú thích kiểu (type hint) như thế nào?
   - *Đáp án:* Nó ngầm trả về đối tượng `None` và nên chú thích kiểu trả về là `-> None`.
5. **Câu 5 (Mục 2.3.3):** Ngoại lệ nào sẽ xảy ra nếu ta truy cập thuộc tính `self.x` trên một đối tượng chưa từng được gán giá trị cho `x`?
   - *Đáp án:* `AttributeError`.
6. **Câu 6 (Mục 2.3.3):** Công cụ nào được giáo trình đề cập để kiểm tra chú thích kiểu (type hints) tĩnh cho mã nguồn Python?
   - *Đáp án:* `mypy` (có thể chạy trực tiếp `mypy src` hoặc qua `uvx tool run mypy src`).
7. **Câu 7 (Mục 2.4):** Phân biệt ký hiệu UML của Hợp thành (Composition) và Tụ hợp (Aggregation).
   - *Đáp án:* Hợp thành dùng hình thoi đặc (filled-in diamond); Tụ hợp dùng hình thoi rỗng (open diamond).
8. **Câu 8 (Mục 2.5):** Tại sao giáo trình khuyên không nên dùng dấu gạch dưới kép (`__name`) trong mã nguồn của bạn?
   - *Đáp án:* Vì nó không thực sự đảm bảo tính riêng tư tuyệt đối, hiếm khi được dùng và thường gây ra rắc rối, nhầm lẫn khi bảo trì. Nên dùng một dấu gạch dưới (`_name`).
9. **Câu 9 (Mục 2.6):** Mô-đun (Module) trong Python thực chất là gì?
   - *Đáp án:* Một tệp mã nguồn Python (`.py`), không hơn không kém.
10. **Câu 10 (Mục 2.9):** Triết lý tổ chức gói (Package) được nhắc lại trong mục Recall của Chương 2 là gì?
    - *Đáp án:* *"Flat is better than nested"* (Cấu trúc phẳng tốt hơn là lồng nhau quá sâu).

---

## 9. 5 bài tập thực hành tăng dần độ khó

*(Các bài tập dưới đây là **kiến thức bổ sung** do giảng viên thiết kế dựa trên mục tiêu của Chương 2)*

1. **Bài 1 (Cơ bản - Khởi tạo & Type hints):** Tạo lớp `Rectangle` có phương thức `__init__(self, width: float, height: float) -> None`, phương thức `area() -> float` và `perimeter() -> float`. Chạy `mypy` để kiểm tra không có lỗi kiểu.
2. **Bài 2 (Trung bình - Tương tác giữa các đối tượng):** Mở rộng lớp `Point` trong Chương 2, thêm phương thức `midpoint(self, other: Point) -> Point` trả về một đối tượng `Point` mới là trung điểm của hai điểm. Viết lệnh `assert` để kiểm chứng.
3. **Bài 3 (Trung bình khá - Hợp thành / Composition):** Xây dựng lớp `LineSegment` được hợp thành từ 2 đối tượng `Point` (`start` và `end`). Cài đặt phương thức `length() -> float` gọi lại `calculate_distance()` của `Point`.
4. **Bài 4 (Khá - Quy ước đóng gói `_non_public`):** Xây dựng lớp `BankAccount` có thuộc tính nội bộ `_balance: float`. Cung cấp các phương thức công khai `deposit(amount: float)`, `withdraw(amount: float)` (kiểm tra không cho rút quá số dư) và `get_balance() -> float`.
5. **Bài 5 (Nâng cao - Tổ chức Module & Package):** Tách bài tập quản lý thư viện thành 1 package `library_app/` gồm: `book.py` (lớp `Book`), `member.py` (lớp `Member`), và `main.py` để nhập (import) và chạy thử nghiệm sự hợp tác giữa các đối tượng.

---

## 10. Mini Project áp dụng kiến thức của chương

*(Đề bài **kiến thức bổ sung** do giảng viên thiết kế tổng hợp toàn bộ kỹ năng Chương 2)*

### Tên dự án: Hệ thống quản lý Bàn cờ Vua cơ bản (Mini Chess Board Manager)

**Mục tiêu:** Hiện thực hóa mô hình thiết kế trong **Mục 2.4 (Figure 2.2 & Figure 2.3)** của giáo trình thành một gói (Package) Python hoàn chỉnh có kiểm tra kiểu bằng `mypy`.

**Cấu trúc thư mục (Package):**
```text
chess_app/
├── __init__.py
├── piece.py      # Định nghĩa lớp Piece
├── position.py   # Định nghĩa lớp Position (Tụ hợp với Piece)
├── board.py      # Định nghĩa lớp Board (Hợp thành 64 Position)
└── main.py       # Kịch bản chạy thử và kiểm thử bằng assert
```

**Yêu cầu chức năng:**
1. **`Piece` (`piece.py`):** Có thuộc tính `name: str` (ví dụ: `"White King"`, `"Black Queen"`) và `color: str`.
2. **`Position` (`position.py`):** Có `file: str` (`'a'` đến `'h'`), `rank: int` (`1` đến `8`), và `_piece: Piece | None = None`. Cung cấp phương thức `place_piece(piece: Piece)` và `remove_piece() -> Piece | None`.
3. **`Board` (`board.py`):** Trong `__init__()`, tự động tạo đủ 64 đối tượng `Position` lưu trong từ điển `positions: dict[tuple[str, int], Position]`. Cung cấp phương thức `move_piece(from_pos: tuple[str, int], to_pos: tuple[str, int]) -> None`.
4. **Kiểm tra chất lượng:**
   - Sử dụng đầy đủ chú thích kiểu (Type hints) và vượt qua kiểm tra `mypy`.
   - Thiết lập môi trường ảo (`venv` hoặc `uv`) để chạy dự án.
   - Viết ít nhất 3 câu lệnh `assert` trong `main.py` để xác nhận quân cờ đã di chuyển đúng vị trí và vị trí cũ đã trở thành trống (`None`).