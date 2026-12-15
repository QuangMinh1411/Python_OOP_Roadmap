# Chương 6: Metaclasses and Attributes (Siêu lớp và Thuộc tính)

> **Lưu ý về tài liệu nguồn (*Effective Python* - Brett Slatkin):**
> Trong bản trích xuất nguồn được cung cấp, nội dung chi tiết của Chương 6 bị khuyết một số đoạn (cụ thể chỉ có phần mở đầu Chương 6, trích đoạn Item 44/45, Item 46, câu mở đầu Item 47 và một ví dụ của Item 48). Các Item 49, 50, 51 và số trang tham chiếu được xác định qua phần **Index (Mục lục)**. Vì vậy, tài liệu này phân biệt rõ:
> * **[Nguồn giáo trình]**: Nội dung, định nghĩa và đoạn code xuất hiện nguyên bản trong tài liệu nguồn.
> * **[Kiến thức bổ sung]**: Phần giải thích nguyên lý, ví dụ minh họa, bài tập do giảng viên biên soạn để đảm bảo tính trọn vẹn cho bài học.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### Mục tiêu học tập
Sau khi hoàn thành chương này, sinh viên cần nắm vững:
* Cách thiết kế giao diện lớp (class interface) bằng thuộc tính công khai (public attributes) thay vì lạm dụng hàm getter/setter kiểu Java/C++ *(Nguồn: Item 44, tr. 181–185)*.
* Sử dụng `@property` để thêm logic kiểm tra hoặc tính toán động khi truy cập thuộc tính mà không làm vỡ giao diện cũ *(Nguồn: Item 44–45, tr. 182–189)*.
* Hiểu và triển khai giao thức mô tả (descriptor protocol) để tái sử dụng logic `@property` trên nhiều thuộc tính và nhiều lớp không liên quan *(Nguồn: Item 46, tr. 190–195)*.
* Nắm được cơ chế hook thuộc tính động (`__getattr__`, `__getattribute__`, `__setattr__`) *(Nguồn: Item 47, tr. 195–201)*.
* Hiểu cách can thiệp vào quá trình định nghĩa lớp (class statement) bằng siêu lớp (metaclasses), đăng ký lớp, chú thích thuộc tính bằng `__set_name__` và sử dụng class decorators *(Nguồn: Mở đầu Chương 6 & Index, tr. 201–224)*.

### Kiến thức tiên quyết **[Kiến thức bổ sung]**
* **Lập trình hướng đối tượng (OOP) trong Python** (Chương 5): Khái niệm lớp (class), đối tượng (object), kế thừa (inheritance), và `super()`.
* **Decorators** (Chương 3, Item 26): Hiểu cách cú pháp `@decorator` hoạt động.
* **Quản lý bộ nhớ và tham chiếu yếu**: Khái niệm về `WeakKeyDictionary` trong module `weakref` *(được nhắc đến ở Item 46, tr. 194)*.

---

## 2. Các khái niệm quan trọng, định nghĩa chính xác

| Khái niệm | Định nghĩa / Mô tả | Nguồn dẫn |
| :--- | :--- | :--- |
| **Metaclass (Siêu lớp)** | Là một cơ chế cho phép bạn chặn (intercept) câu lệnh `class` của Python và cung cấp hành vi đặc biệt mỗi khi một lớp được định nghĩa. | Mở đầu Chương 6 |
| **Rule of least surprise (Nguyên tắc ít gây bất ngờ nhất)** | Cách sử dụng các cơ chế động (metaclasses, dynamic attributes) sao cho hành vi của chương trình không trở nên kỳ quặc hoặc ngoài dự đoán của người dùng. | Preface & Index (tr. 181), Item 44 |
| **`@property` decorator** | Công cụ tích hợp sẵn (built-in) cho phép định nghĩa các hành vi đặc biệt (như setter/getter) khi truy cập thuộc tính trên đối tượng. | Item 44, "Things to Remember" |
| **Descriptor (Bộ mô tả)** | Một lớp triển khai giao thức mô tả (descriptor protocol) thông qua các phương thức `__get__` và `__set__`, cho phép tái sử dụng logic và kiểm tra hợp lệ (validation) của `@property`. | Item 46 (tr. 190–195) |
| **Lazy Attributes (Thuộc tính lười)** | Các thuộc tính được xử lý động khi truy cập thông qua các object hook (`__getattr__`, `__getattribute__`, `__setattr__`). | Item 47 (tr. 195–201) |
| **`WeakKeyDictionary`** | **[Kiến thức bổ sung]** Một loại từ điển từ module `weakref` giữ tham chiếu yếu (weak reference) tới các key. Khi đối tượng (key) không còn được tham chiếu ở nơi khác, nó sẽ tự động bị xóa khỏi dictionary để tránh rò rỉ bộ nhớ (memory leak). | Item 46 ("Things to Remember") |

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Cơ chế `@property` **[Nguồn giáo trình: Item 44]**
1. Đối tượng có thuộc tính lưu trữ nội bộ (ví dụ: `_voltage`).
2. Phương thức được đánh dấu `@property` đóng vai trò **getter**, trả về giá trị khi người dùng đọc thuộc tính (`obj.voltage`).
3. Phương thức được đánh dấu `@voltage.setter` đóng vai trò **setter**, được Python tự động kích hoạt khi người dùng gán giá trị (`obj.voltage = 10`). Trong setter, bạn có thể cập nhật các thuộc tính phụ thuộc khác (như `self.current = self._voltage / self.ohms`).

### 3.2. Cơ chế Descriptor Protocol **[Nguồn giáo trình: Item 46 & Kiến thức bổ sung]**
1. **[Nguồn giáo trình]** Một lớp `Grade` định nghĩa `__get__(self, instance, instance_type)` và `__set__(self, instance, value)` được gán làm thuộc tính lớp (class attribute) của lớp `Exam` (ví dụ: `math_grade = Grade()`).
2. **[Kiến thức bổ sung]** Khi bạn thực hiện `exam.math_grade = 90`:
   * Python kiểm tra `Exam.__dict__['math_grade']` và thấy nó là một descriptor có phương thức `__set__`.
   * Python chuyển hướng phép gán thành lời gọi: `Exam.__dict__['math_grade'].__set__(exam, 90)`.
3. **[Kiến thức bổ sung]** Khi bạn đọc `exam.math_grade`:
   * Python chuyển hướng thành lời gọi: `Exam.__dict__['math_grade'].__get__(exam, Exam)`.

### 3.3. Cơ chế Metaclass kiểm tra lớp con **[Nguồn giáo trình: tr. 201–208 & Kiến thức bổ sung]**
Khi Python thực thi một câu lệnh `class Line(Polygon):`, trình thông dịch sẽ:
1. Chạy toàn bộ phần thân (body) của lớp `Line` (in `Before sides`, gán `sides = 2`, in `After sides`).
2. Ngay sau khi kết thúc thân lớp, cơ chế validation (trong metaclass hoặc `__init_subclass__`) được kích hoạt.
3. Nếu điều kiện không thỏa mãn (ví dụ `sides < 3`), ngoại lệ `ValueError: Polygons need 3+ sides` được ném ra ngay lập tức, khiến chương trình thậm chí không thể khởi chạy tiếp.

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### Sơ đồ 1: Quá trình Python xử lý câu lệnh định nghĩa lớp `Line(Polygon)` **[Nguồn giáo trình & Kiến thức bổ sung]**

```mermaid
flowchart TD
    A[Bắt đầu: Before class] --> B[Thực thi thân class Line]
    B --> C[Before sides -> sides = 2 -> After sides]
    C --> D{Kiểm tra lớp con / Validation}
    D -->|sides >= 3| E[Định nghĩa lớp thành công]
    D -->|sides < 3| F[Ném ValueError: Polygons need 3+ sides]
    F --> G[Chương trình dừng ngay khi định nghĩa lớp]
```

### Sơ đồ 2: Luồng truy cập thuộc tính với Descriptor (`Grade` & `Exam`) **[Nguồn giáo trình: Item 46 & Kiến thức bổ sung]**

```mermaid
sequenceDiagram
    participant User as Người dùng (Caller)
    participant Inst as instance (exam)
    participant Cls as Exam Class
    participant Desc as Grade Descriptor

    User->>Inst: exam.math_grade = 95
    Inst->>Cls: Tìm 'math_grade' trong class attributes
    Cls-->>Inst: Tìm thấy instance của Grade (có __set__)
    Inst->>Desc: Grade.__set__(exam, 95)
    Desc->>Desc: Kiểm tra 0 <= value <= 100 & lưu vào WeakKeyDictionary
    Desc-->>User: Hoàn tất phép gán
```

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### Ví dụ 1: Sử dụng `@property` đúng cách **[Nguồn giáo trình: Item 44]**
```python
class VoltageResistance(Resistor):
    def __init__(self, ohms):
        super().__init__(ohms)
        self._voltage = 0

    @property
    def voltage(self):
        return self._voltage

    @voltage.setter
    def voltage(self, voltage):
        self._voltage = voltage
        self.current = self._voltage / self.ohms
```
* **Giải thích:**
  * Kế thừa từ `Resistor` (lớp cha không hiển thị đầy đủ trong đoạn trích nguồn).
  * Thuộc tính bảo vệ `_voltage` lưu trữ giá trị thực.
  * Khi gán `voltage`, phương thức setter tự động tính toán lại `self.current` theo định luật Ohm ($I = U / R$).
* **Kết quả mong đợi:** Thuộc tính `current` luôn đồng bộ với `voltage` mỗi khi `voltage` thay đổi mà người gọi không cần gọi hàm setter riêng biệt.

### Ví dụ 2: Kiểm tra lớp con ngay khi định nghĩa lớp **[Nguồn giáo trình: Chương 6]**
```python
print('Before class')
class Line(Polygon):
    print('Before sides')
    sides = 2
    print('After sides')
print('After class')
```
* **Kết quả mong đợi (trích nguyên văn từ giáo trình):**
```text
Before class
Before sides
After sides
Traceback ...
ValueError: Polygons need 3+ sides
```
* **Giải thích:** Dòng `After class` không bao giờ được in ra vì lỗi `ValueError` bị ném ngay khi Python vừa đọc xong phần thân của lớp `Line`.

### Ví dụ 3: Triển khai hoàn chỉnh Descriptor `Grade` **[Kiến thức bổ sung - dựa trên khung code Item 46]**
*Lưu ý: Trong tài liệu nguồn, thân hàm `__get__` và `__set__` của `Grade` bị rút gọn bằng dấu `...`.*
```python
from weakref import WeakKeyDictionary

class Grade:
    def __init__(self):
        self._values = WeakKeyDictionary()

    def __get__(self, instance, instance_type):
        if instance is None:
            return self
        return self._values.get(instance, 0)

    def __set__(self, instance, value):
        if not (0 <= value <= 100):
            raise ValueError('Grade must be between 0 and 100')
        self._values[instance] = value

class Exam:
    math_grade = Grade()
    writing_grade = Grade()

exam = Exam()
exam.math_grade = 95
print(exam.math_grade)
```
* **Kết quả mong đợi:** `95`. Nếu gán `exam.math_grade = 105`, chương trình ném ra `ValueError`.

---

## 6. Các lỗi phổ biến và cách tránh

1. **Gây hiệu ứng phụ (side effects) kỳ quặc trong `@property` getter** *(Nguồn: Item 44)*:
   * *Lỗi:* Trong ví dụ `MysteriousResistor`, tác giả gán `self.voltage = self._ohms * self.current` ngay bên trong `@property def ohms(self)`. Điều này vi phạm nguyên tắc ít gây bất ngờ nhất (*rule of least surprise*).
   * *Cách tránh:* Getter chỉ nên trả về giá trị và phải chạy nhanh. Không thay đổi thuộc tính khác bên trong getter; nếu công việc chậm hoặc có I/O, hãy dùng phương thức bình thường (normal method).
2. **Rò rỉ bộ nhớ (Memory Leak) khi viết Descriptor** *(Nguồn: Item 46, "Things to Remember")*:
   * *Lỗi:* Dùng một `dict` thông thường trong descriptor để lưu giá trị cho từng `instance`. Vì descriptor là thuộc tính lớp (tồn tại suốt vòng đời chương trình), dictionary này sẽ giữ tham chiếu mãi mãi đến mọi `instance`, khiến trình dọn rác (GC) không thể thu hồi bộ nhớ.
   * *Cách tránh:* Sử dụng `WeakKeyDictionary` từ module `weakref`.
3. **Lạm dụng `@property` khi cần tái sử dụng** *(Nguồn: Item 45–46)*:
   * *Lỗi:* Viết lặp đi lặp lại cùng một logic kiểm tra hợp lệ (ví dụ: điểm từ 0 đến 100) cho nhiều thuộc tính bằng `@property`.
   * *Cách tránh:* Đóng gói logic đó vào một lớp **Descriptor**.

---

## 7. So sánh các công nghệ hoặc phương pháp liên quan

| Tiêu chí | Plain Attributes (Thuộc tính thường) | `@property` | Descriptor |
| :--- | :--- | :--- | :--- |
| **Mục đích chính** | Giao diện lớp mặc định, đơn giản | Thêm logic validation/tính toán động mà không đổi API | Tái sử dụng logic `@property` |
| **Khả năng tái sử dụng** | Không áp dụng | Kém (chỉ chia sẻ được qua kế thừa lớp con - subclasses) | Cao (dùng cho nhiều thuộc tính và các lớp không liên quan) |
| **Hiệu năng** | Nhanh nhất | Phụ thuộc logic (phải đảm bảo chạy nhanh) | Tốn thêm chi phí lookup giao thức mô tả |
| **Nguồn dẫn** | Item 44 | Item 44, Item 45 (tr. 182–189) | Item 46 (tr. 190–195) |

---

## 8. 10 câu hỏi ôn tập kèm đáp án

1. **Hỏi:** Tại sao trong Python nên ưu tiên thuộc tính công khai (public attributes) thay vì viết getter/setter ngay từ đầu? *(Item 44)*
   * **Đáp:** Vì Python có `@property`, cho phép bạn chuyển đổi một thuộc tính thông thường thành thuộc tính có logic đặc biệt sau này mà không làm hỏng mã nguồn của người gọi.
2. **Hỏi:** Điều gì xảy ra nếu bạn gán giá trị cho một thuộc tính khác bên trong phương thức getter của `@property`? *(Item 44)*
   * **Đáp:** Nó tạo ra hành vi cực kỳ kỳ quặc, khó dự đoán và vi phạm *rule of least surprise*.
3. **Hỏi:** Khi nào bạn NÊN dùng một phương thức bình thường (normal method) thay vì `@property`? *(Item 44)*
   * **Đáp:** Khi tác vụ chậm, phức tạp, liên quan đến I/O hoặc gây ra các hiệu ứng phụ (side effects).
4. **Hỏi:** Hạn chế lớn nhất của `@property` là gì? *(Item 44, Item 46)*
   * **Đáp:** Các phương thức của nó không thể tái sử dụng cho nhiều thuộc tính trong cùng một lớp hoặc giữa các lớp không có quan hệ kế thừa.
5. **Hỏi:** Giao thức mô tả (descriptor protocol) trong đoạn trích nguồn bao gồm hai phương thức chính nào? *(Item 46)*
   * **Đáp:** `__get__(self, instance, instance_type)` và `__set__(self, instance, value)`.
6. **Hỏi:** Lớp nào được khuyến nghị sử dụng để tránh rò rỉ bộ nhớ khi triển khai descriptor? *(Item 46)*
   * **Đáp:** `WeakKeyDictionary` (từ module `weakref`).
7. **Hỏi:** Metaclass cho phép lập trình viên can thiệp vào câu lệnh nào của Python? *(Mở đầu Chương 6)*
   * **Đáp:** Câu lệnh `class` (cho phép chặn và cung cấp hành vi đặc biệt mỗi khi một lớp được định nghĩa).
8. **Hỏi:** Khi định nghĩa lớp `Line(Polygon)` với `sides = 2`, lỗi `ValueError` được ném ra vào thời điểm nào? *(Chương 6)*
   * **Đáp:** Ngay lập tức sau khi thân của câu lệnh `class` thực thi xong (trước khi chương trình chạy tiếp).
9. **Hỏi:** Theo phần Index, Item 47 nói về việc dùng 3 phương thức đặc biệt nào cho lazy attributes? *(Index, tr. 195–201)*
   * **Đáp:** `__getattr__`, `__getattribute__`, và `__setattr__`.
10. **Hỏi:** Theo phần Index, phương thức nào được dùng ở tr. 214–218 để chú thích (annotate) thuộc tính? *(Index)*
    * **Đáp:** `__set_name__`.

---

## 9. 5 bài tập thực hành tăng dần độ khó **[Kiến thức bổ sung]**

1. **Mức 1 (Dễ):** Tạo lớp `Rectangle` với hai thuộc tính công khai `width`, `height`. Dùng `@property` để tạo thuộc tính chỉ đọc (read-only) `area` trả về diện tích.
2. **Mức 2 (Trung bình):** Mở rộng `Rectangle` ở bài 1 bằng `@width.setter` và `@height.setter` sao cho nếu gán số âm hoặc 0 sẽ ném ra `ValueError`.
3. **Mức 3 (Khá):** Viết một Descriptor tên là `PositiveNumber` sử dụng `WeakKeyDictionary`. Áp dụng nó cho `width` và `height` của `Rectangle` và `radius` của lớp `Circle`.
4. **Mức 4 (Khó):** Cải tiến `PositiveNumber` ở bài 3 bằng cách triển khai phương thức `__set_name__(self, owner, name)` để tự động lưu tên thuộc tính và báo lỗi rõ ràng (ví dụ: `"width must be positive"`).
5. **Mức 5 (Rất khó):** Viết một lớp cha `Polygon` sử dụng `__init_subclass__` (hoặc metaclass) để đảm bảo mọi lớp con khi định nghĩa đều phải có thuộc tính `sides >= 3`, nếu không sẽ ném `ValueError` ngay khi định nghĩa lớp.

---

## 10. Mini Project áp dụng kiến thức của chương **[Kiến thức bổ sung]**

### Đề tài: Hệ thống kiểm soát mô hình dữ liệu (Lightweight ORM Model Validator)
* **Mục tiêu:** Xây dựng một framework nhỏ cho phép định nghĩa các bảng dữ liệu (như `Student`, `Course`) với kiểm tra kiểu dữ liệu và ràng buộc tự động.
* **Yêu cầu kỹ thuật:**
  1. Tạo các Descriptor: `IntegerField(min_val, max_val)` và `StringField(max_length)` sử dụng `WeakKeyDictionary`.
  2. Sử dụng `__set_name__` để mỗi Field tự biết tên thuộc tính của nó trong lớp.
  3. Tạo lớp cơ sở `Model` có khả năng kiểm tra tính hợp lệ khi định nghĩa lớp con (ví dụ: mỗi lớp con bắt buộc phải có thuộc tính `table_name`).
  4. Áp dụng `@property` để cung cấp thuộc tính `summary` tóm tắt bản ghi.