# Chương 14: Kế thừa – Tốt hay Xấu (Inheritance: For Better or for Worse)

> **Tài liệu nguồn:** *Fluent Python, 2nd Edition* – Chương 14 (Trang 487–515).  
> **Lưu ý về tính toàn vẹn nguồn:** Các trích dẫn, ví dụ và số trang dưới đây bám sát phần trích đoạn giáo trình được cung cấp. Một số mục trong giáo trình (như chi tiết các trang 489, 492, 503–506, 511–513 về *ThreadingMixIn/ForkingMixIn*, *Django Generic Views Mixins*, *Favor Object Composition*) không xuất hiện đầy đủ trong đoạn trích nguồn và sẽ được ghi chú rõ là **Kiến thức bổ sung (Ngoài đoạn trích)**.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### Mục tiêu học tập (Learning Objectives)
Sau khi hoàn thành chương này, sinh viên có thể:
1. Sử dụng đúng cách hàm tích hợp sẵn `super()` để ủy quyền lời gọi phương thức trong cả kế thừa đơn và đa kế thừa *(Mục "The super() Function", trang 488–490)*.
2. Giải thích tại sao việc kế thừa trực tiếp từ các kiểu dữ liệu dựng sẵn (built-in types) như `dict`, `list`, `str` trong CPython lại dễ gây lỗi và biết cách dùng các lớp thay thế trong module `collections` *(Mục "Subclassing Built-In Types Is Tricky", trang 490–493)*.
3. Hiểu và dự đoán được thứ tự phân giải phương thức (Method Resolution Order - MRO) thông qua thuộc tính `__mro__` khi giải quyết bài toán hình thoi (diamond problem) *(Mục "Multiple Inheritance and Method Resolution Order", trang 494–499)*.
4. Thiết kế và ứng dụng các lớp Mixin (mixin classes) tuân thủ cơ chế đa kế thừa hợp tác (cooperative multiple inheritance) *(Mục "Mixin Classes", trang 500–502)*.
5. Áp dụng các nguyên tắc thiết kế hướng đối tượng để hạn chế lạm dụng kế thừa, biết khi nào nên ưu tiên kết hợp đối tượng (composition) thay vì kế thừa (inheritance) *(Mục "Coping with Inheritance" & "Chapter Summary", trang 510–514)*.

### Kiến thức tiên quyết (Prerequisites)
* Nắm vững khái niệm cơ bản về lập trình hướng đối tượng (OOP): lớp (class), đối tượng (instance), kế thừa đơn (single inheritance) và ghi đè phương thức (method overriding) *(Trang 487)*.
* Hiểu cơ bản về Lớp cơ sở trừu tượng (Abstract Base Classes - ABCs) và giao thức tĩnh (Static Protocols) từ Chương 13 *(Trang 462–464)*.

---

## 2. Các khái niệm quan trọng và định nghĩa chính xác

| Khái niệm | Định nghĩa chính xác (theo giáo trình) | Nguồn (Trang) |
| :--- | :--- | :--- |
| **`super()`** | Hàm dựng sẵn (built-in function) trả về một đối tượng proxy động (dynamic proxy object) nhằm tìm kiếm một phương thức trong lớp cha tiếp theo theo MRO và ràng buộc (bind) nó với đối tượng hiện tại (`self`), giúp không cần truyền `self` tường minh. | 488–489 |
| **Liên kết muộn (Late binding)** | Quy tắc cơ bản của OOP: việc tìm kiếm phương thức phải luôn bắt đầu từ lớp thực tế của đối tượng nhận (`self`), ngay cả khi lời gọi xảy ra bên trong một phương thức được cài đặt ở lớp cha. | 491–492 |
| **Đa kế thừa (Multiple Inheritance)** | Khả năng một lớp có nhiều hơn một lớp cơ sở (base class). Python và C++ hỗ trợ tính năng này, trong khi Java và C# thì không. | 487 |
| **Bài toán hình thoi (Diamond Problem)** | Xung đột đặt tên tiềm ẩn trong đa kế thừa khi hai hoặc nhiều lớp cha cùng cài đặt một phương thức có cùng tên. | 494 |
| **MRO (Method Resolution Order)** | Thứ tự phân giải phương thức, được lưu trữ trong thuộc tính lớp `__mro__` dưới dạng một tuple chứa các tham chiếu từ lớp hiện tại đi dần lên đến lớp `object`. | 462, 495–496 |
| **Phương thức hợp tác (Cooperative method)** | Phương thức có gọi `super()` để chuyển tiếp luồng thực thi cho lớp tiếp theo trong MRO, giúp cơ chế đa kế thừa hợp tác (cooperative multiple inheritance) hoạt động chính xác. | 497 |
| **Lớp Mixin (Mixin Class)** | Một lớp được thiết kế để được kế thừa cùng với ít nhất một lớp khác trong cấu trúc đa kế thừa. Mixin không tự đứng độc lập làm lớp cơ sở duy nhất cho một lớp cụ thể mà chỉ bổ sung hoặc tùy biến hành vi. | 500 |

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Cơ chế lỗi khi kế thừa kiểu dữ liệu dựng sẵn (Built-in Types) trong CPython
*(Mục "Subclassing Built-In Types Is Tricky", trang 490–493)*
1. Trong CPython, các kiểu dựng sẵn (`dict`, `list`, `str`) được viết bằng ngôn ngữ C để tối ưu hiệu năng.
2. Các phương thức viết bằng C của lớp cha (ví dụ: `__init__`, `update`, `get`) thường gọi trực tiếp các hàm C nội bộ thay vì tìm kiếm phương thức theo đối tượng nhận `self` (vi phạm nguyên tắc late binding).
3. Do đó, khi bạn kế thừa từ `dict` và ghi đè `__setitem__`, toán tử gán `[]` sẽ gọi phương thức mới của bạn, nhưng `dict.__init__()` và `dict.update()` lại **bỏ qua** bản ghi đè đó.
4. **Giải pháp:** Thay vì kế thừa trực tiếp kiểu dựng sẵn, hãy kế thừa từ `UserDict`, `UserList`, `UserString` trong module `collections` (các lớp viết bằng Python, sử dụng composition bọc lấy kiểu dựng sẵn bên trong) *(Trang 493, 514)*.

### 3.2. Nguyên lý phối hợp giữa MRO và `super()` trong Đa kế thừa
*(Mục "Multiple Inheritance and Method Resolution Order", trang 495–498)*
Quá trình kích hoạt phương thức phụ thuộc vào 2 yếu tố:
* **Bước 1 (Xác định lộ trình):** Python dùng thuật toán C3 Linearization để tính toán tuple `__mro__` của lớp dựa trên đồ thị kế thừa và **thứ tự liệt kê các lớp cha** trong phần khai báo lớp (ví dụ: `Leaf(A, B)` khác với `Leaf(B, A)`).
* **Bước 2 (Thực thi theo chuỗi):** Khi một phương thức được gọi trên instance, Python tìm định nghĩa đầu tiên xuất hiện trong `__mro__`.
* **Bước 3 (Chuyển tiếp):** Với các phương thức thông thường ở đây, `super().method()` bắt đầu tìm **sau lớp định nghĩa phương thức đang chạy**, theo `__mro__` của lớp thực tế của instance. Python bỏ qua các lớp không định nghĩa `method`, rồi gọi bản cài đặt đầu tiên tìm thấy. Nếu phương thức đó không chuyển tiếp bằng `super()`, các phương thức phía sau không tự động chạy; phần code của bên gọi sau `super()` vẫn tiếp tục khi lời gọi trả về.

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Thuật toán C3 Linearization *(Trang 496)*
* MRO không đơn thuần là tìm kiếm theo chiều rộng (BFS) hay chiều sâu (DFS) — việc Hình 14-1 trông giống BFS chỉ là sự trùng hợp.
* Python sử dụng thuật toán **C3** (được giới thiệu từ Python 2.3) để đảm bảo tính đơn điệu và giữ nguyên thứ tự ưu tiên từ trái sang phải của các lớp cha.

### 4.2. Sơ đồ bài toán hình thoi và thứ tự kích hoạt (`Figure 14-1`, trang 494)

```mermaid
classDiagram
    class Root {
        +ping()
        +pong()
    }
    class A {
        +ping() [gọi super]
        +pong() [gọi super]
    }
    class B {
        +ping() [gọi super]
        +pong() [KHÔNG gọi super]
    }
    class Leaf {
        +ping() [gọi super]
    }
    Root <|-- A
    Root <|-- B
    A <|-- Leaf
    B <|-- Leaf
```

**Sơ đồ tuần tự kích hoạt phương thức trên `leaf1 = Leaf()`:**

```mermaid
sequenceDiagram
    participant Caller
    participant Leaf
    participant A
    participant B
    participant Root

    Note over Caller, Root: Trường hợp 1: leaf1.ping() (MRO: Leaf -> A -> B -> Root -> object)
    Caller->>Leaf: ping()
    Leaf->>A: super().ping()
    A->>B: super().ping()
    B->>Root: super().ping()
    Note right of Root: Hoàn tất chuỗi gọi!

    Note over Caller, Root: Trường hợp 2: leaf1.pong() (B.pong không hợp tác)
    Caller->>A: pong() (kế thừa từ A)
    A->>B: super().pong()
    Note right of B: Dừng tại B! Root.pong() KHÔNG được gọi.
```

### 4.3. Kiến trúc đa kế thừa thực tế trong `tkinter.Text` *(Trang 499, 508)*
```mermaid
flowchart LR
    Text --> Widget --> BaseWidget --> Misc --> Pack --> Place --> Grid --> XView --> YView --> object
```

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### Ví dụ 1: Lỗi bỏ qua bản ghi đè khi kế thừa `dict` *(Ví dụ 14-1, trang 490–491)*
```python
class DoppelDict(dict):
    def __setitem__(self, key, value):
        super().__setitem__(key, [value] * 2)  # (1)

dd = DoppelDict(one=1)       # (2)
print(dd)
dd['two'] = 2                # (3)
print(dd)
dd.update(three=3)           # (4)
print(dd)
```
* **Giải thích:**
  * `(1)` Ghi đè `__setitem__` để nhân đôi giá trị lưu trữ thành danh sách 2 phần tử.
  * `(2)` `__init__` của lớp C `dict` bỏ qua `__setitem__` của `DoppelDict`.
  * `(3)` Toán tử `[]` gọi đúng `__setitem__` đã ghi đè.
  * `(4)` Phương thức `update()` của `dict` cũng bỏ qua bản ghi đè.
* **Kết quả mong đợi:**
```text
{'one': 1}
{'one': 1, 'two': [2, 2]}
{'three': 3, 'one': 1, 'two': [2, 2]}
```

### Ví dụ 2: Tính động của `super()` với lớp không liên quan (`U`) *(Ví dụ 14-6, trang 497–498)*
> **Lưu ý:** Lớp `A` và `Root` được import từ `diamond.py` (Ví dụ 14-4, trang 494).

```python
class U:
    def ping(self):
        print(f'{self}.ping() in U')
        super().ping()  # Phụ thuộc vào MRO của lớp con thực tế!

class LeafUA(U, A):
    def ping(self):
        print(f'{self}.ping() in LeafUA')
        super().ping()
```
* **Kết quả mong đợi khi gọi `u = U(); u.ping()`:** Phát sinh lỗi `AttributeError: 'super' object has no attribute 'ping'` vì MRO của `U` chỉ là `(U, object)`.
* **Kết quả mong đợi khi gọi `leaf2 = LeafUA(); leaf2.ping()`:**
```text
<instance of LeafUA>.ping() in LeafUA
<instance of LeafUA>.ping() in U
<instance of LeafUA>.ping() in A
<instance of LeafUA>.ping() in Root
```

### Ví dụ 3: Xây dựng `UpperCaseMixin` *(Ví dụ 14-8 & 14-9, trang 500–501)*
```python
import collections

def _upper(key):
    try:
        return key.upper()
    except AttributeError:
        return key

class UpperCaseMixin:
    def __setitem__(self, key, item):
        super().__setitem__(_upper(key), item)
    def __getitem__(self, key):
        return super().__getitem__(_upper(key))
    def get(self, key, default=None):
        return super().get(_upper(key), default)
    def __contains__(self, key):
        return super().__contains__(_upper(key))

class UpperDict(UpperCaseMixin, collections.UserDict):
    """Dictionary không phân biệt hoa thường với khóa chuỗi."""
```
* **Giải thích:** `UpperCaseMixin` **phải đặt đầu tiên** trong danh sách lớp cha của `UpperDict` để các phương thức của nó đứng trước `UserDict` trong `__mro__` và có thể chặn, chuẩn hóa khóa trước khi gọi `super()`.

---

## 6. Các lỗi phổ biến và cách tránh

1. **Kế thừa trực tiếp từ `dict`, `list`, `str`** *(Trang 490–493)*:
   * *Hậu quả:* Các hàm nội bộ viết bằng C bỏ qua phương thức ghi đè.
   * *Cách tránh:* Kế thừa từ `collections.UserDict`, `collections.UserList`, `collections.UserString` hoặc các ABC trong `collections.abc`.
2. **Viết phương thức không hợp tác (Noncooperative method)** *(Trang 497)*:
   * *Hậu quả:* Quên gọi `super().m()` khiến các lớp đứng sau trong MRO không bao giờ được thực thi (ví dụ `B.pong()` chặn đứng `Root.pong()`).
   * *Cách tránh:* Mọi phương thức `m` ở lớp không phải gốc (nonroot) trong cây đa kế thừa đều nên gọi `super().m()` và có chữ ký hàm (signature) tương thích nhau.
3. **Đặt sai thứ tự Mixin khi khai báo lớp** *(Trang 498, 501)*:
   * *Hậu quả:* Khai báo `class UpperDict(UserDict, UpperCaseMixin)` khiến `UserDict` chặn toàn bộ lời gọi và `UpperCaseMixin` trở nên vô dụng.
   * *Cách tránh:* Luôn đặt Mixin ở **bên trái (đầu tiên)** trong tuple lớp cơ sở.
4. **Kế thừa từ lớp cụ thể (Concrete Classes) chứa trạng thái nội bộ** *(Trang 513)*:
   * *Hậu quả:* Ghi đè phương thức dễ làm hỏng trạng thái nội bộ (internal state) của lớp cha.
   * *Cách tránh:* Chỉ kế thừa từ các lớp được thiết kế để mở rộng (ABC hoặc Mixin).

---

## 7. So sánh các công nghệ / phương pháp liên quan

| Tiêu chí | Kế thừa (Inheritance) | Kết hợp (Composition) | Mixin (trong Python) |
| :--- | :--- | :--- | :--- |
| **Mối quan hệ** | *"Là một"* (*is-a*) | *"Có một"* (*has-a*) *(Bổ sung)* | *"Có khả năng / bổ sung"* *(Bổ sung)* |
| **Mức độ gắn kết** | Chặt chẽ (dễ hỏng nếu lớp cha đổi) | Lỏng lẻo, dễ bảo trì & đọc hiểu *(Trang 515)* | Trung bình (phụ thuộc vào signature của lớp anh em) |
| **Hỗ trợ ngôn ngữ** | Cú pháp sẵn có trong Python | Dùng thuộc tính instance để ủy quyền | Quy ước lập trình (khác với `module` ở Ruby hay `trait` ở Rust/C#/PHP) *(Trang 500)* |
| **Khuyến nghị giáo trình** | Tránh lạm dụng; ưu tiên dùng ABC cho giao diện *(Trang 510, 514)* | Ưu tiên hàng đầu khi chỉ muốn tái sử dụng code *(Trang 514–515)* | Dùng tường minh để tái sử dụng hành vi nhỏ gọn *(Trang 500, 511)* |

---

## 8. 10 câu hỏi ôn tập kèm đáp án

1. **Hàm `super()` trong Python 3 trả về gì?**  
   *Đáp án:* Trả về một đối tượng proxy động (dynamic proxy object) giúp tìm và gọi phương thức ở lớp tiếp theo trong `__mro__`, tự động ràng buộc `self`. *(Trang 489)*
2. **Tại sao `DoppelDict(one=1)` không nhân đôi giá trị của `'one'`?**  
   *Đáp án:* Vì `dict.__init__()` viết bằng C trong CPython bỏ qua phương thức `__setitem__` đã bị ghi đè ở lớp con. *(Trang 490–491)*
3. **Thay vì kế thừa `dict`, `list`, `str`, ta nên kế thừa từ các lớp nào?**  
   *Đáp án:* `UserDict`, `UserList`, `UserString` trong module `collections`. *(Trang 493)*
4. **Thuộc tính nào lưu giữ thứ tự phân giải phương thức của một lớp?**  
   *Đáp án:* `__mro__` (kiểu tuple). *(Trang 495–496)*
5. **Python sử dụng thuật toán gì để tính `__mro__`?**  
   *Đáp án:* Thuật toán C3 Linearization. *(Trang 496)*
6. **Trong `Leaf(A, B)` (Hình 14-1), tại sao `leaf1.pong()` không chạy đến `Root.pong()`?**  
   *Đáp án:* Vì `B.pong()` không gọi `super().pong()` (noncooperative method). *(Trang 496–497)*
7. **Thứ tự liệt kê lớp cha `Leaf(A, B)` và `Leaf(B, A)` có ảnh hưởng đến `__mro__` không?**  
   *Đáp án:* Có. `A` đứng trước `B` sẽ nằm trước `B` trong `__mro__`. *(Trang 496)*
8. **Chuyện gì xảy ra nếu khởi tạo trực tiếp `u = U()` và gọi `u.ping()` trong Ví dụ 14-6?**  
   *Đáp án:* Ném ra lỗi `AttributeError` vì `object` (lớp sau `U` trong `U.__mro__`) không có phương thức `ping`. *(Trang 498)*
9. **Tại sao `UpperCaseMixin` phải đứng trước `collections.UserDict` khi khai báo `UpperDict`?**  
   *Đáp án:* Để các phương thức của mixin được gọi trước trong MRO và có cơ hội chuyển khóa thành chữ hoa trước khi ủy quyền qua `super()`. *(Trang 501)*
10. **Giáo trình trích dẫn lời khuyên nào về việc sử dụng kế thừa nói chung?**  
    *Đáp án:* Tránh kế thừa nếu có thể; ưu tiên kết hợp đối tượng (composition) hơn kế thừa lớp (class inheritance) để code dễ đọc và dễ bảo trì hơn. *(Trang 514–515)*

---

## 9. 5 bài tập thực hành tăng dần độ khó *(Kiến thức bổ sung vận dụng giáo trình)*

1. **Cơ bản – Kiểm tra MRO:** Viết hàm `show_mro(cls)` in ra tên các lớp trong `__mro__` của `tkinter.Button`, `tkinter.Entry`, `tkinter.Text`. So sánh sự khác biệt về các Mixin `XView`, `YView`.
2. **Dễ – Sửa lỗi `DoppelDict`:** Sửa lại `DoppelDict` ở Ví dụ 14-1 bằng cách kế thừa `collections.UserDict` và kiểm chứng với cả `__init__`, `[]` và `update()`.
3. **Trung bình – Biến đổi bài toán hình thoi:** Tạo `class LeafBA(B, A)` từ Ví dụ 14-4. Dự đoán trước khi chạy kết quả của `LeafBA().ping()` và `LeafBA().pong()`.
4. **Khá – Viết Mixin mới:** Xây dựng `StripKeyMixin` tự động loại bỏ khoảng trắng thừa (`.strip()`) ở đầu/cuối khóa chuỗi, sau đó kết hợp cả `UpperCaseMixin`, `StripKeyMixin` và `collections.UserDict` thành `CleanDict`.
5. **Nâng cao – Chẩn đoán phương thức không hợp tác:** Cho một cây đa kế thừa 4 lớp trong đó 1 lớp ở giữa không gọi `super()`. Hãy viết test case phát hiện lỗi và tái cấu trúc (refactor) để mọi lớp đều hợp tác.

---

## 10. Mini Project áp dụng kiến thức của chương *(Kiến thức bổ sung)*

### Đề tài: Hệ thống cấu hình đa năng bằng Mixin (`SmartConfig`)
**Mô tả:** Xây dựng một lớp quản lý cấu hình ứng dụng kế thừa từ `collections.UserDict` và kết hợp ít nhất 2 lớp Mixin độc lập:
1. `CaseInsensitiveMixin`: Chuẩn hóa mọi khóa cấu hình thành chữ hoa (dựa trên ý tưởng `UpperCaseMixin` trang 500).
2. `ReadOnlyMixin`: Ngăn chặn việc ghi đè các khóa đã tồn tại bằng cách ném ra `KeyError` hoặc `TypeError` khi gọi `__setitem__` với khóa đã có sẵn.
3. **Yêu cầu kỹ thuật:**
   * Mọi Mixin đều phải gọi `super()` (cooperative methods).
   * In ra `SmartConfig.__mro__` và giải thích rõ thứ tự thực thi khi gán `cfg['host'] = 'localhost'` và `cfg['HOST'] = '127.0.0.1'`.
   * Viết ít nhất 3 unit test chứng minh thứ tự đặt Mixin (`(ReadOnlyMixin, CaseInsensitiveMixin, UserDict)` so với `(CaseInsensitiveMixin, ReadOnlyMixin, UserDict)`) tạo ra sự khác biệt về hành vi.

---

## 11. Thực hành: kiểm tra MRO cho 3 đồ thị kế thừa phức tạp

*Kiến thức bổ sung vận dụng: các ví dụ tự xây dựng trong [mro_examples.py](mro_examples.py), nối tiếp bài hình thoi ở thư mục `wednesday`.*

### 11.1. Cách chạy và đọc kết quả

Chạy từ thư mục gốc dự án:

```powershell
python "Month1_OOP basic/Week3/thursday/mro_examples.py"
```

Script in trực tiếp cả `ClassName.__mro__` và `ClassName.mro()`, sau đó in tên lớp rút gọn và dấu vết gọi `run()`. Các `assert` đối chiếu MRO và dấu vết thực tế với kết quả dự đoán cho cả 3 ví dụ.

| Cách kiểm tra | Kiểu kết quả | Ý nghĩa trong các ví dụ này |
| :--- | :--- | :--- |
| `ClassName.__mro__` | `tuple` chứa các đối tượng lớp | MRO đã lưu trên lớp, dùng khi tra cứu phương thức |
| `ClassName.mro()` | `list` chứa các đối tượng lớp | Tính và trả về tuyến tính hóa MRO theo cơ chế mặc định của `type` |
| `ClassName.__mro__ == tuple(ClassName.mro())` | `bool` | `True` cho cả 3 lớp được kiểm tra |

Ví dụ với `Diamond` (lược tiền tố module để dễ đọc):

```text
Diamond.__mro__: (Diamond, Left, Right, Root, object)
Diamond.mro():  [Diamond, Left, Right, Root, object]
```

Các tên trong kết quả thật có dạng `<class '__main__.Diamond'>`. Cả hai API chỉ cho biết thứ tự tra cứu; chúng **không gọi** `run()`.

**Quy tắc C3 dùng để giải thích:**

```text
L(C) = [C] + merge(L(B1), ..., L(Bn), [B1, ..., Bn])
```

`B1, ..., Bn` là các lớp cơ sở trực tiếp theo thứ tự khai báo. Khi merge, xét phần tử đầu của từng danh sách từ trái sang phải: chỉ chọn phần tử không xuất hiện trong **phần đuôi** của bất kỳ danh sách nào. Sau đó loại nó khỏi đầu các danh sách và lặp lại. Quy tắc này giữ thứ tự các lớp cơ sở và thứ tự đã thiết lập trong MRO của chúng; tổ tiên chung chỉ xuất hiện một lần. Nếu không chọn được ứng viên hợp lệ, Python báo `TypeError` ngay khi tạo lớp.

### 11.2. Cây 1 — Hình thoi hợp tác và thứ tự trở về

Khai báo: `Left(Root)`, `Right(Root)`, `Diamond(Left, Right)`; `Root` kế thừa ngầm từ `object`.

```mermaid
classDiagram
    Root <|-- Left
    Root <|-- Right
    Left <|-- Diamond
    Right <|-- Diamond
```

```text
MRO: Diamond -> Left -> Right -> Root -> object
Trace:
Diamond: enter -> Left: enter -> Right: enter -> Root
-> Right: exit -> Left: exit -> Diamond: exit
```

1. `Diamond().run(trace)` tìm thấy `Diamond.run` trước tiên.
2. `super()` trong `Diamond` chuyển đến `Left.run`.
3. `super()` trong `Left` chuyển đến **`Right.run`**, dù `Right` không phải cha trực tiếp của `Left`. C3 trì hoãn `Root` vì nó còn nằm trong phần đuôi của MRO nhánh `Right`.
4. `Right.run` chuyển đến `Root.run`. `Root` kết thúc chuỗi vì `object` không có `run()`.
5. Khi `Root.run` trả về, các dòng sau `super()` chạy theo thứ tự ngược: `Right`, `Left`, `Diamond`. `Root.run` chỉ chạy một lần.

### 11.3. Cây 2 — Hai hình thoi đan nhau

Khai báo thêm: `Third(Root)`, `BranchLeft(Left, Right)`, `BranchRight(Right, Third)`, `Nested(BranchLeft, BranchRight)`.

```mermaid
classDiagram
    Root <|-- Left
    Root <|-- Right
    Root <|-- Third
    Left <|-- BranchLeft
    Right <|-- BranchLeft
    Right <|-- BranchRight
    Third <|-- BranchRight
    BranchLeft <|-- Nested
    BranchRight <|-- Nested
```

```text
MRO: Nested -> BranchLeft -> Left -> BranchRight -> Right -> Third -> Root -> object
Trace:
Nested: enter -> BranchLeft: enter -> Left: enter
-> BranchRight: enter -> Right: enter -> Third: enter -> Root
-> Third: exit -> Right: exit -> BranchRight: exit
-> Left: exit -> BranchLeft: exit -> Nested: exit
```

Các danh sách cần merge sau `Nested` là:

```text
[BranchLeft, Left, Right, Root, object]
[BranchRight, Right, Third, Root, object]
[BranchLeft, BranchRight]
```

1. Chọn `BranchLeft`, rồi `Left` vì cả hai chưa xuất hiện trong phần đuôi của danh sách nào.
2. Chưa thể chọn `Right`: nó còn ở phần đuôi của danh sách bắt đầu bằng `BranchRight`. Vì vậy phải chọn **`BranchRight` trước `Right`**.
3. Tiếp theo chọn `Right`, rồi `Third`. `Root` phải đợi `Third` vì nó vẫn nằm trong phần đuôi của nhánh này.
4. Cuối cùng chọn `Root`, `object`.

Vì vậy, cùng đoạn `super().run(trace)` trong `Left.run` chuyển đến `Right` với instance `Diamond`, nhưng chuyển đến **`BranchRight`** với instance `Nested`. `super()` phụ thuộc vào MRO của lớp thực tế của `self`; nó không cố định vào cha trực tiếp của `Left`.

### 11.4. Cây 3 — Mixin không có phương thức và lớp ngắt chuỗi

Khai báo: `AuditMixin(Root)`, `StopMixin(Root)`, `Handler(Root)`, `LabelMixin` kế thừa ngầm từ `object`, và `Pipeline(AuditMixin, LabelMixin, StopMixin, Handler)`.

```mermaid
classDiagram
    object <|-- Root
    object <|-- LabelMixin
    Root <|-- AuditMixin
    Root <|-- StopMixin
    Root <|-- Handler
    AuditMixin <|-- Pipeline
    LabelMixin <|-- Pipeline
    StopMixin <|-- Pipeline
    Handler <|-- Pipeline
```

```text
MRO: Pipeline -> AuditMixin -> LabelMixin -> StopMixin -> Handler -> Root -> object
Trace: AuditMixin: enter -> StopMixin: stop -> AuditMixin: exit
```

1. `Pipeline` không định nghĩa `run`; lời gọi `Pipeline().run(trace)` tìm thấy `AuditMixin.run`.
2. `super()` trong `AuditMixin` tìm tiếp sau `AuditMixin`. `LabelMixin` chỉ có thuộc tính `label`, không có `run`, nên bị bỏ qua khi tìm phương thức này.
3. Tìm thấy và gọi `StopMixin.run`. Phương thức này cố ý không gọi `super()`, nên `Handler.run` và `Root.run` không chạy, dù các lớp đó vẫn có trong MRO.
4. `StopMixin.run` trả về bình thường; `AuditMixin` vẫn ghi `exit`. Ngắt chuỗi chuyển tiếp không đồng nghĩa với thoát toàn bộ chương trình.

Để chuỗi chạy qua `Handler` đến `Root`, thay thân `StopMixin.run` bằng đoạn sau rồi cập nhật trace dự đoán tương ứng nếu sửa script:

```python
def run(self, trace: list[str]) -> None:
    trace.append("StopMixin: enter")
    super().run(trace)
    trace.append("StopMixin: exit")
```

### 11.5. Đối chiếu kết quả

| Lớp kiểm tra | Thứ tự bắt đầu thực thi `run()` | Điểm cần nhớ |
| :--- | :--- | :--- |
| `Diamond` | `Diamond → Left → Right → Root` | Tổ tiên chung chỉ chạy một lần trong chuỗi hợp tác này |
| `Nested` | `Nested → BranchLeft → Left → BranchRight → Right → Third → Root` | C3 giữ các ràng buộc thứ tự giữa nhiều nhánh |
| `Pipeline` | `AuditMixin → StopMixin` | Tra cứu bỏ qua lớp thiếu phương thức; thiếu `super()` làm ngắt chuyển tiếp |

Khi dự đoán kết quả, hãy viết MRO trước, tìm lớp đầu tiên định nghĩa phương thức, rồi lần theo từng lời gọi `super()`. Tách riêng các dòng trước và sau `super()` để thấy cả thứ tự đi vào lẫn thứ tự trở về.

---

## 12. Bài 2 — Gây lỗi MRO không nhất quán và khắc phục

*Ví dụ bổ sung tự xây dựng. Script đầy đủ: [inconsistent_mro.py](inconsistent_mro.py).*

### 12.1. Tạo hai ràng buộc thứ tự mâu thuẫn

```python
class Root:
    pass

class A(Root):
    pass

class B(Root):
    pass

class Left(A, B):
    pass

class Right(B, A):
    pass

try:
    class Broken(Left, Right):
        pass
except TypeError as exc:
    print(type(exc).__name__ + ":", exc)
```

Kết quả (cách xuống dòng có thể khác giữa các phiên bản Python):

```text
TypeError: Cannot create a consistent method resolution order (MRO) for bases A, B
```

`Left` và `Right` đều hợp lệ khi đứng riêng:

```text
Left.__mro__:  Left -> A -> B -> Root -> object
Right.__mro__: Right -> B -> A -> Root -> object
```

Nhưng `Broken` phải giữ cả hai ràng buộc:

| Nhánh | Ràng buộc cần giữ |
| :--- | :--- |
| `Left(A, B)` | `A` phải đứng trước `B` |
| `Right(B, A)` | `B` phải đứng trước `A` |

Không có một thứ tự tuyến tính nào thỏa mãn cả hai. Python phát sinh lỗi **ngay lúc thực thi câu lệnh `class Broken`**, trước khi có instance; lớp `Broken` không được tạo thành công.

Theo C3, sau khi chọn `Left` rồi `Right`, các danh sách còn phải hợp nhất là:

```text
[A, B, Root, object]
[B, A, Root, object]
```

Không thể chọn `A` vì nó ở phần đuôi của danh sách thứ hai; không thể chọn `B` vì nó ở phần đuôi của danh sách thứ nhất. C3 không còn ứng viên hợp lệ và báo `TypeError`.

### 12.2. Khắc phục bằng cách thống nhất thứ tự lớp cơ sở

Nếu thiết kế mong muốn `A` có ưu tiên trước `B`, đổi nhánh phải sang `(A, B)`. Ví dụ dùng tên mới `RightFixed` để giữ lại nhánh lỗi cho việc đối chiếu:

```python
class RightFixed(A, B):
    pass

class Fixed(Left, RightFixed):
    pass

print(Fixed.__mro__)
print(Fixed.mro())
assert Fixed.__mro__ == tuple(Fixed.mro())
```

MRO sau khi sửa:

```text
Fixed -> Left -> RightFixed -> A -> B -> Root -> object
```

C3 chọn `Left` trước, nhưng trì hoãn `A` vì nó vẫn nằm trong phần đuôi của MRO nhánh `RightFixed`. Sau `RightFixed`, có thể chọn lần lượt `A`, `B`, `Root`, `object` mà không vi phạm ràng buộc nào.

Trong script đầy đủ, `Left`, `RightFixed`, `A`, `B` định nghĩa `run()` có gọi `super()`, còn `Root.run()` là điểm kết thúc. `Fixed` không định nghĩa `run()`, nên lời gọi `Fixed().run(trace)` đi theo:

```text
Left -> RightFixed -> A -> B -> Root
```

Đổi thành `Broken(Right, Left)` vẫn để lại mâu thuẫn `A trước B` và `B trước A`. Thêm `super()` vào các phương thức cũng không sửa được lỗi tạo lớp. Cần sửa quan hệ/thứ tự kế thừa theo thiết kế mong muốn; nếu hai nhánh buộc phải giữ thứ tự trái ngược, nên kết hợp chúng bằng composition thay vì đa kế thừa.

### 12.3. Chạy kiểm chứng

```powershell
python "Month1_OOP basic/Week3/thursday/inconsistent_mro.py"
```

Script bắt lỗi dự kiến để tiếp tục chạy, kiểm chứng chính xác MRO đã sửa và trace bằng `assert`, rồi in:

```text
PASS: conflict reproduced; fixed MRO and call trace verified.
```
