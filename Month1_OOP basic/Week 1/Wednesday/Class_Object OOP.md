# Chương 7: Lớp và Lập trình Hướng đối tượng (Classes and Object-Oriented Programming)

> **Tài liệu nguồn:** *Python Distilled* (David Beazley) — Chương 7 (tr. 153–223).
> **Lưu ý về tính toàn vẹn của bản trích xuất nguồn:** Trong bản trích xuất tài liệu được cung cấp, một số đoạn nội dung và ví dụ mã nguồn chi tiết ở các mục (như phần thân Mục 7.14 *A Word about Design Patterns*, một phần mã nguồn của Mục 7.4, 7.6, 7.8, 7.12, 7.18, 7.20, 7.23, 7.28, 7.31) bị lược bỏ/không hiển thị đầy đủ. Những chỗ bị khuyết sẽ được ghi chú rõ ràng. Các phần phân tích mở rộng, bài tập và mini project không nằm trong giáo trình sẽ được gắn nhãn **`[Kiến thức bổ sung]`**.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### 1.1. Mục tiêu học tập
Sau khi hoàn thành chương này, sinh viên có thể:
* Hiểu và vận dụng cấu trúc `class` để tạo ra các kiểu đối tượng mới theo hướng tiếp cận từ trên xuống (top-down): từ kỹ thuật sử dụng mức cao đến cơ chế nội bộ mức thấp *(Mở đầu Chương 7, tr. 153)*.
* Phân biệt và sử dụng thành thạo phương thức thực thể (instance method), phương thức lớp (class method), phương thức tĩnh (static method) và thuộc tính quản lý (property) *(Mục 7.2, 7.12, 7.13, 7.17)*.
* Thiết kế mối quan hệ giữa các lớp bằng kế thừa (inheritance), hợp thành (composition), ủy quyền (delegation) hoặc sử dụng hàm đơn giản thay cho lớp khi cần thiết *(Mục 7.7–7.9, 7.26)*.
* Nắm vững thứ tự phân giải phương thức (Method Resolution Order - MRO), đa kế thừa hợp tác (cooperative multiple inheritance), lớp cơ sở trừu tượng (Abstract Base Classes - ABC) và lớp trộn (mixins) *(Mục 7.18–7.19)*.
* Hiểu vòng đời đối tượng, quản lý bộ nhớ, tham chiếu yếu (weak references), `__dict__`, `__slots__`, bộ mô tả (descriptors), decorator cho lớp (class decorators), `__init_subclass__` và siêu lớp (metaclasses) *(Mục 7.21–7.32)*.

### 1.2. Kiến thức tiên quyết
* **`[Giáo trình]`** Kiến thức cơ bản về đối tượng (objects), kiểu (types), phương thức đặc biệt (special/magic methods) và các giao thức (protocols) ở **Chương 4** *(Mục 7.6, tr. 159)*.
* **`[Giáo trình]`** Kiến thức về hàm (functions), phạm vi biến (scoping rules), và decorator ở **Chương 5**.
* **`[Kiến thức bổ sung]`** Hiểu cơ bản về kiểu dữ liệu tích hợp sẵn (`list`, `dict`, `tuple`, `str`), cơ chế ngoại lệ (`try-except`, `raise`) và tư duy lập trình hướng thủ tục.

---

## 2. Các khái niệm quan trọng và định nghĩa chính xác

| Khái niệm | Định nghĩa chính xác theo giáo trình | Tham chiếu |
| :--- | :--- | :--- |
| **Đối tượng (Object)** & **Thực thể (Instance)** | Mọi dữ liệu có trạng thái (state) và các phương thức (methods) thao tác trên trạng thái đó. Một đối tượng thuộc về một kiểu (type) gọi là một thực thể (instance) của kiểu đó. | Mục 7.1, tr. 153–154 |
| **Lớp (Class)** | Bản thiết kế (blueprint) được định nghĩa bằng câu lệnh `class`, chứa tập hợp các hàm đóng vai trò là phương thức (methods) cho các thực thể được tạo sau này. Bản thân câu lệnh `class` không tự tạo ra thực thể nào. | Mục 7.2, tr. 154 |
| **Phương thức thực thể (Instance Method)** | Hàm định nghĩa bên trong lớp, nhận chính thực thể đang thao tác làm tham số đầu tiên (theo quy ước đặt tên là `self`). | Mục 7.2, tr. 154 |
| **Phương thức đặc biệt (Special / Magic Method)** | Các phương thức có dấu gạch dưới kép (như `__init__`, `__repr__`) mang ý nghĩa đặc biệt đối với trình thông dịch (interpreter runtime). | Mục 7.2, tr. 154–155 |
| **Phương thức gắn kết (Bound Method)** | Một đối tượng chứa cả thực thể (`self`) và hàm cài đặt phương thức. Khi gọi, nó tự động truyền thực thể gắn kèm làm tham số đầu tiên. | Mục 7.4, tr. 158; Mục 7.17, tr. 183 |
| **Kế thừa (Inheritance)** | Cơ chế tạo lớp mới (derived/child/subclass) chuyên biệt hóa hoặc thay đổi hành vi của lớp hiện có (base/super/parent class). Mặc định mọi lớp đều kế thừa từ `object`. | Mục 7.7, tr. 160 |
| **Hợp thành (Composition)** | Kỹ thuật xây dựng lớp mới bằng cách chứa một đối tượng khác như một thành phần nội bộ thay vì kế thừa từ nó. | Mục 7.8, tr. 163–166 *(và Mục 1.16)* |
| **Gắn kết động (Dynamic Binding)** & **Duck Typing** | Cơ chế tìm kiếm thuộc tính tại thời điểm chạy (runtime) mà không phụ thuộc kiểu của biến. Nếu đối tượng có thuộc tính/phương thức cần thiết thì nó hoạt động ("đi như vịt, kêu như vịt thì là vịt"). | Mục 7.10, tr. 167 |
| **Thuộc tính quản lý (Property)** | Một loại thuộc tính đặc biệt chặn (intercept) thao tác truy cập thuộc tính và xử lý thông qua các phương thức do người dùng định nghĩa (`@property`, `@x.setter`). | Mục 7.17, tr. 180 |
| **Lớp cơ sở trừu tượng (Abstract Base Class - ABC)** | Lớp không thể khởi tạo trực tiếp, dùng để định nghĩa giao diện (interface) và bắt buộc lớp con phải cài đặt các phương thức trừu tượng (báo `TypeError` ngay khi khởi tạo nếu thiếu). | Mục 7.18, tr. 186–187 |
| **Thứ tự phân giải phương thức (MRO)** | Danh sách thứ tự các lớp được Python kiểm tra khi tìm kiếm thuộc tính/phương thức, được tính bằng thuật toán **C3 linearization**. | Mục 7.19, tr. 190 |
| **Tham chiếu yếu (Weak Reference)** | Tham chiếu đến một đối tượng thông qua module `weakref` nhưng **không làm tăng** bộ đếm tham chiếu (reference count) của đối tượng đó. | Mục 7.24, tr. 204 |
| **Bộ mô tả (Descriptor)** | Đối tượng ở mức lớp quản lý việc truy cập thuộc tính thông qua các phương thức `__get__()`, `__set__()`, và `__delete__()`. `property` thực chất được cài đặt dựa trên descriptor. | Mục 7.28, tr. 211 |
| **Siêu lớp (Metaclass)** | Lớp của một lớp (mặc định là `type`), kiểm soát quá trình tạo ra đối tượng lớp thông qua `__prepare__()`, `__new__()`, `__init__()`, và `__call__()`. | Mục 7.31, tr. 217–219 |

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Quy trình định nghĩa một lớp (Class Definition Process) *(Mục 7.29, tr. 215; Mục 7.31, tr. 219)*
1. **Chuẩn bị không gian tên (Namespace):** Trình thông dịch gọi `metaclass.__prepare__()` để tạo một dictionary mới làm không gian tên cục bộ cho lớp.
2. **Thực thi thân lớp:** Toàn bộ mã trong thân lệnh `class` được thực thi như một script bình thường bên trong không gian tên đó.
3. **Tạo đối tượng lớp:** Gọi `metaclass.__new__()` để tạo đối tượng lớp; không gian tên ở bước 2 trở thành thuộc tính `__dict__` của lớp.
4. **Khởi tạo lớp và giám sát kế thừa:** Gọi `metaclass.__init__()` và nếu lớp cha có định nghĩa `__init_subclass__(cls)`, phương thức này sẽ tự động chạy để giám sát/tùy biến lớp con *(Mục 7.22, tr. 197)*.

### 3.2. Quy trình khởi tạo thực thể (Instantiation) *(Mục 7.3, tr. 155; Mục 7.23, tr. 199; Mục 7.24, tr. 205)*
Khi gọi `a = Account('Guido', 1000.0)`:
1. Lớp `Account` được gọi như một hàm (thông qua `type.__call__`).
2. Phương thức `__new__(cls, ...)` được gọi để cấp phát và tạo ra một thực thể rỗng mới (có thể tùy biến để caching như lớp `Date` ở *Mục 7.24, tr. 205*).
3. Thực thể mới (`self`) cùng các đối số được truyền vào `Account.__init__(a, 'Guido', 1000.0)`.
4. Bên trong `__init__()`, các thuộc tính được gán vào `self` và lưu trữ trong `a.__dict__` (hoặc cấu trúc mảng nếu dùng `__slots__`).

### 3.3. Quy trình tra cứu thuộc tính (Attribute Lookup) *(Mục 7.25, tr. 206–207; Mục 7.28, tr. 213)*
Khi truy cập `obj.attr`:
1. Trình thông dịch gọi `__getattribute__()`.
2. **Ưu tiên 1 (Data Descriptors):** Kiểm tra lớp của `obj` và chuỗi `__mro__` xem có descriptor nào cài đặt `__set__()` (như `@property` có setter hoặc `Typed` descriptor) trùng tên `attr` không. Nếu có, ưu tiên chạy descriptor này **ngay cả khi** `attr` có mặt trong `obj.__dict__` *(Mục 7.28, tr. 213)*.
3. **Ưu tiên 2 (Instance Dictionary):** Tìm trong `obj.__dict__` (nếu không dùng `__slots__`).
4. **Ưu tiên 3 (Class & MRO):** Tìm trong `__dict__` của từng lớp theo thứ tự trong `cls.__mro__`. Nếu tìm thấy hàm, descriptor của hàm sẽ tự động bọc nó thành một **bound method** *(Mục 7.17, tr. 183)*.
5. **Ưu tiên 4 (Fallback):** Nếu không tìm thấy, gọi `__getattr__(self, name)` (mặc định ném `AttributeError`, nhưng có thể ghi đè để làm Proxy/Delegation ở *Mục 7.26, tr. 209*).

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Thuật toán C3 Linearization cho MRO *(Mục 7.19, tr. 190–191)*
Python sử dụng **C3 linearization** (không phải DFS hay BFS đơn thuần) để tạo `__mro__` thỏa mãn 2 quy tắc cốt lõi:
1. Lớp con luôn đứng trước tất cả các lớp cha của nó.
2. Nếu một lớp có nhiều lớp cha, thứ tự kiểm tra các lớp cha phải giữ đúng thứ tự viết trong danh sách kế thừa.
* Nếu không thể tạo thứ tự nhất quán (ví dụ: `class Y(X)` rồi `class Z(X, Y)`), Python sẽ từ chối và ném `TypeError`.

### 4.2. Sơ đồ Mermaid: Kiến trúc đối tượng, MRO và Luồng tra cứu thuộc tính

```mermaid
flowchart TD
    Start["Truy cập: obj.attr"] --> GA["Gọi __getattribute__(obj, 'attr')"]
    GA --> CheckDataDesc{"Có Data Descriptor<br/>(có __set__) trong MRO?"}
    CheckDataDesc -- "Có" --> RunDataDesc["Thực thi Descriptor.__get__()"]
    CheckDataDesc -- "Không" --> CheckInstDict{"Có trong obj.__dict__<br/>(hoặc __slots__)?"}
    CheckInstDict -- "Có" --> ReturnInst["Trả về giá trị từ Instance"]
    CheckInstDict -- "Không" --> CheckMRO["Duyệt cls.__mro__<br/>(theo C3 Linearization)"]
    CheckMRO --> FoundInClass{"Tìm thấy trong<br/>Class.__dict__?"}
    FoundInClass -- "Có (là hàm/non-data desc)" --> BindMethod["Gọi __get__() -> Tạo Bound Method<br/>(nếu là instance method)"]
    FoundInClass -- "Có (là giá trị thường)" --> ReturnClassAttr["Trả về Class Variable"]
    FoundInClass -- "Không tìm thấy" --> Fallback["Gọi __getattr__(obj, 'attr')"]
    Fallback --> RaiseErr["Mặc định: ném AttributeError<br/>(hoặc ủy quyền nếu là Proxy)"]
```

### 4.3. Sơ đồ Mermaid: Chuỗi MRO của Đa kế thừa hợp tác (Cooperative Multiple Inheritance) *(Mục 7.19, tr. 191)*

```mermaid
graph LR
    A["AnnoyingLoudCyclist"] -->|super()| B["AnnoyingMixin"]
    B -->|super()| C["LoudMixin"]
    C -->|super()| D["Cyclist"]
    D -->|super()| E["object"]
    style A fill:#e1f5fe,stroke:#0288d1
    style B fill:#fff3e0,stroke:#f57c00
    style C fill:#fff3e0,stroke:#f57c00
    style D fill:#e8f5e9,stroke:#388e3c
    style E fill:#f3e5f5,stroke:#7b1fa2
```

### 4.4. Bảng thuộc tính nội bộ của Lớp và Thực thể *(Mục 7.32, Bảng 7.1 & 7.2, tr. 222–223)*

**Bảng 7.1: Các thuộc tính của đối tượng kiểu `cls`**
| Thuộc tính | Mô tả |
| :--- | :--- |
| `cls.__name__` | Tên ngắn của lớp |
| `cls.__module__` | Tên module nơi lớp được định nghĩa |
| `cls.__qualname__` | Tên đầy đủ (qualified name), hữu ích với lớp lồng nhau |
| `cls.__bases__` | Tuple chứa các lớp cha trực tiếp (chỉ mang tính thông tin) |
| `cls.__mro__` | Tuple chứa thứ tự phân giải phương thức (dùng thực tế lúc runtime) |
| `cls.__dict__` | Dictionary chứa các phương thức và biến lớp |
| `cls.__doc__` | Chuỗi tài liệu (docstring) |
| `cls.__annotations__` | Dictionary chứa gợi ý kiểu (type hints) của lớp |
| `cls.__abstractmethods__` | Tập hợp tên các phương thức trừu tượng (nếu có) |

**Bảng 7.2: Các thuộc tính đặc biệt của thực thể `i`**
| Thuộc tính | Mô tả |
| :--- | :--- |
| `i.__class__` | Tham chiếu đến lớp mà thực thể thuộc về |
| `i.__dict__` | Dictionary lưu dữ liệu riêng của thực thể (không tồn tại nếu lớp dùng `__slots__`) |

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### Ví dụ 1: Định nghĩa lớp, `self` và quy tắc phạm vi *(Trích từ Giáo trình — Mục 7.2, tr. 154 & Mục 7.5, tr. 158)*

```python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def __repr__(self):
        return f'Account({self.owner!r}, {self.balance!r})'

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.deposit(-amount)  # Bắt buộc phải dùng self.deposit()

    def inquiry(self):
        return self.balance

a = Account('Guido', 1000.0)
a.withdraw(100.0)
print(a)
```
* **Giải thích:** Python không có phạm vi mức lớp (class-level scope) như C++ hay Java. Mọi truy cập thuộc tính (`self.balance`) hay gọi phương thức khác (`self.deposit`) đều phải chỉ định tường minh qua `self`.
* **Kết quả mong đợi:** `Account('Guido', 900.0)`

### Ví dụ 2: Kiểm soát dữ liệu bằng `@property` *(Trích từ Giáo trình — Mục 7.17, tr. 180–183)*

```python
class Box(object):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

    @property
    def perimeter(self):
        return 2 * self.width + 2 * self.height

b = Box(4, 5)
print(b.area)       # -> 20
print(b.perimeter)  # -> 18
# b.area = 5        # Lỗi: AttributeError (can't set attribute)
```
* **Giải thích:** `@property` giúp giao diện truy cập đồng nhất (`b.area` thay vì `b.area()`), đồng thời tạo thuộc tính chỉ đọc (read-only) nếu không định nghĩa setter.
* **Kết quả mong đợi:** In ra `20` và `18`. Nếu bỏ comment dòng cuối sẽ báo `AttributeError`.

### Ví dụ 3: Ủy quyền (Delegation) bằng `__getattr__` *(Trích từ Giáo trình — Mục 7.26, tr. 208–209)*

```python
class A:
    def spam(self):
        print('A.spam')
    def grok(self):
        print('A.grok')
    def yow(self):
        print('A.yow')

class B:
    def __init__(self):
        self._a = A()
    def grok(self):
        print('B.grok')
    def __getattr__(self, name):
        return getattr(self._a, name)

b = B()
b.spam()  # -> A.spam
b.grok()  # -> B.grok (phương thức được định nghĩa lại)
b.yow()   # -> A.yow
```
* **Giải thích:** Lớp `B` không kế thừa `A` mà đóng vai trò là lớp bọc/proxy. Khi gọi `b.spam()`, vì `B` không có `spam`, Python tự động gọi `__getattr__` để chuyển tiếp sang `self._a`.
* **Kết quả mong đợi:** Lần lượt in `A.spam`, `B.grok`, `A.yow`.

---

## 6. Các lỗi phổ biến và cách tránh

1. **Quên `self.` khi gọi thuộc tính/phương thức bên trong lớp** *(Mục 7.5, tr. 158)*:
   * *Lỗi:* Gọi `deposit(-amount)` thay vì `self.deposit(-amount)` gây ra `NameError`.
   * *Cách tránh:* Luôn ghi tường minh `self.` cho mọi thuộc tính và phương thức của thực thể.
2. **Ghi cứng (hardcode) tên lớp trong `__repr__()`** *(Mục 7.7, tr. 162)*:
   * *Lỗi:* Trả về `f'Account(...)'` khiến lớp con (`EvilAccount`) khi in ra vẫn hiển thị sai tên là `Account`.
   * *Cách tránh:* **`[Kiến thức bổ sung]`** Dùng `f'{type(self).__name__}(...)'`.
3. **Lạm dụng kế thừa cài đặt (Implementation Inheritance) và kế thừa kiểu tích hợp sẵn (Built-in Types)** *(Mục 7.8, tr. 163–164; Mục 7.11, tr. 167–169)*:
   * *Lỗi:* Cho `Stack(list)` khiến ngăn xếp có cả hàm `.sort()`, hoặc kế thừa `dict` rồi chỉ ghi đè `__setitem__` (các hàm như `update()` ở mức C sẽ bỏ qua `__setitem__` của bạn).
   * *Cách tránh:* Ưu tiên **Composition** (chứa `list`/`dict` bên trong) hoặc dùng `collections.UserDict` / `UserList`.
4. **Gọi trực tiếp lớp cha thay vì dùng `super()` trong đa kế thừa** *(Mục 7.19, tr. 192)*:
   * *Lỗi:* Gọi `Base.yow(self)` phá vỡ chuỗi MRO, khiến các lớp khác trong cây kế thừa (như `B.yow()`) bị bỏ qua hoàn toàn.
   * *Cách tránh:* Luôn dùng `super()` nhất quán trong toàn bộ hệ thống phân cấp kế thừa.
5. **Tạo vòng tham chiếu (Reference Cycle) hoặc rò rỉ bộ nhớ cache** *(Mục 7.23, tr. 203; Mục 7.24, tr. 204)*:
   * *Lỗi:* `parent.child = child` và `child.parent = parent` khiến `__del__` không chạy ngay khi `del`; hoặc lưu đối tượng vào `_cache` dictionary khiến đối tượng không bao giờ bị thu gom rác.
   * *Cách tránh:* Dùng `weakref` cho cache hoặc tham chiếu ngược.
6. **Lạm dụng các kỹ thuật phức tạp (Over-engineering)** *(Mục 7.9, tr. 166–167; Mục 7.33, tr. 223)*:
   * *Lỗi:* Tạo lớp chỉ có 1 phương thức, hoặc nhồi nhét metaclasses, descriptors khi không cần thiết.
   * *Cách tránh:* Tuân thủ triết lý **"Keep It Simple"** — nếu một hàm hoặc một lớp đơn giản đã đủ tốt, hãy dùng nó.

---

## 7. So sánh các công nghệ hoặc phương pháp liên quan

### 7.1. Instance Method vs. Class Method vs. Static Method *(Mục 7.2, 7.12, 7.13)*
| Tiêu chí | Instance Method | `@classmethod` | `@staticmethod` |
| :--- | :--- | :--- | :--- |
| **Tham số đầu tiên** | `self` (thực thể) | `cls` (lớp) | Không có |
| **Truy cập trạng thái** | Trạng thái thực thể & lớp | Chỉ trạng thái lớp | Không truy cập tự động |
| **Ứng dụng chính** | Hành vi thông thường của đối tượng | Hàm tạo thay thế (alternate constructors) hỗ trợ kế thừa tốt | Nhóm các hàm tiện ích vào namespace của lớp |

### 7.2. Kế thừa (Inheritance) vs. Hợp thành (Composition) vs. Ủy quyền (Delegation) *(Mục 7.7, 7.8, 7.26)*
| Tiêu chí | Kế thừa (Inheritance) | Hợp thành (Composition) | Ủy quyền (Delegation / Proxy) |
| :--- | :--- | :--- | :--- |
| **Mối quan hệ** | "Là một" (*is-a*) | "Có một" (*has-a*) | Bọc ngoài (*wraps*), giữ nguyên giao diện |
| **Kiểm tra kiểu (`isinstance`)** | `True` với lớp cha | `False` | `False` |
| **Độ linh hoạt** | Chặt chẽ, dễ lộ phương thức thừa | Cao, che giấu chi tiết cài đặt | Cao, tự động chuyển tiếp qua `__getattr__` |

### 7.3. Class Decorators vs. `__init_subclass__` vs. Metaclasses *(Mục 7.21, 7.22, 7.31)*
| Tiêu chí | Class Decorators | `__init_subclass__` | Metaclasses |
| :--- | :--- | :--- | :--- |
| **Cách áp dụng** | Tường minh (`@decorator`) lên từng lớp | Ngầm định cho mọi lớp con kế thừa từ lớp cha | Ngầm định qua `metaclass=...`, kiểm soát từ lúc tạo namespace |
| **Độ phức tạp** | Thấp | Trung bình | Rất cao |
| **Khi nào dùng** | Đăng ký lớp (registry), sinh code như `@dataclass` | Giám sát/xác thực toàn bộ cây kế thừa | Can thiệp sâu vào quá trình tạo lớp (`__prepare__`, `__new__`) |

---

## 8. 10 câu hỏi ôn tập kèm đáp án `[Kiến thức bổ sung — Dựa trên nội dung Chương 7]`

1. **Câu hỏi:** Tại sao trong Python, khi định nghĩa một phương thức trong lớp, ta bắt buộc phải viết `self.balance` thay vì `balance`?
   * **Đáp án:** Vì Python không có phạm vi mức lớp (class-level scope) cho việc phân giải tên bên trong phương thức; mọi thuộc tính và phương thức của thực thể phải được chỉ định đầy đủ qua `self` *(Mục 7.5, tr. 158)*.
2. **Câu hỏi:** Sự khác biệt giữa quy ước 1 dấu gạch dưới (`_balance`) và 2 dấu gạch dưới (`__balance`) là gì?
   * **Đáp án:** `_balance` là quy ước báo hiệu thuộc tính nội bộ (không chặn truy cập). `__balance` kích hoạt cơ chế đổi tên (name mangling) thành `_Classname__balance` (lưu ý: `getattr`/`setattr` không tự động mangle tên chuỗi) *(Mục 7.15, tr. 176–179)*.
3. **Câu hỏi:** Điều gì xảy ra nếu ta khởi tạo một lớp con kế thừa từ Abstract Base Class (ABC) nhưng quên cài đặt một `@abstractmethod`?
   * **Đáp án:** Python sẽ ném ra ngoại lệ `TypeError` ngay tại thời điểm khởi tạo thực thể *(Mục 7.18, tr. 186)*.
4. **Câu hỏi:** Thuật toán nào được Python dùng để tính MRO? Nếu cây kế thừa không thể sắp xếp nhất quán thì chuyện gì xảy ra?
   * **Đáp án:** Thuật toán **C3 linearization**. Nếu không thể tạo thứ tự nhất quán, Python sẽ báo lỗi `TypeError` ngay khi định nghĩa lớp *(Mục 7.19, tr. 190–191)*.
5. **Câu hỏi:** Tại sao kế thừa trực tiếp từ kiểu tích hợp sẵn như `dict` lại nguy hiểm?
   * **Đáp án:** Nhiều phương thức tích hợp sẵn của `dict` được cài đặt bằng C và gọi trực tiếp cấu trúc nội bộ chứ không gọi qua các phương thức đặc biệt (như `__setitem__`) mà bạn đã ghi đè *(Mục 7.11, tr. 167–169)*.
6. **Câu hỏi:** Khi một lớp định nghĩa `__slots__`, cấu trúc lưu trữ của thực thể thay đổi như thế nào?
   * **Đáp án:** Thực thể không còn tạo dictionary `__dict__` nữa mà dùng cấu trúc mảng gọn nhẹ hơn, giúp giảm đáng kể bộ nhớ và tăng nhẹ tốc độ truy cập *(Mục 7.27, tr. 210–211)*.
7. **Câu hỏi:** Giữa một Data Descriptor (có `__set__`) và một khóa cùng tên trong `instance.__dict__`, cái nào được ưu tiên hơn khi truy cập thuộc tính?
   * **Đáp án:** Data Descriptor luôn được ưu tiên hơn `instance.__dict__` *(Mục 7.28, tr. 213)*.
8. **Câu hỏi:** Tác dụng của `weakref` khi xây dựng bộ nhớ đệm (cache) cho các thực thể là gì?
   * **Đáp án:** `weakref` tham chiếu tới đối tượng mà không làm tăng reference count, giúp đối tượng tự động bị thu gom rác khi không còn nơi nào khác sử dụng, tránh rò rỉ bộ nhớ *(Mục 7.24, tr. 204–205)*.
9. **Câu hỏi:** Khi tạo lớp động (dynamic class creation) trong Python hiện đại, nên dùng `type()` hay `types.new_class()`? Tại sao?
   * **Đáp án:** Nên dùng `types.new_class()` vì `type()` bỏ qua một số cơ chế lớp nâng cao như xử lý metaclass chuẩn xác *(Mục 7.30, tr. 217)*.
10. **Câu hỏi:** Bản chất của một phương thức thông thường (instance method) khi truy cập qua thực thể (`s.yow`) là gì?
    * **Đáp án:** Hàm trong lớp hoạt động như một descriptor; khi truy cập qua thực thể, nó chặn thao tác truy cập và trả về một **bound method** gắn kết thực thể `s` với hàm `yow` *(Mục 7.17, tr. 183)*.

---

## 9. 5 bài tập thực hành tăng dần độ khó `[Kiến thức bổ sung]`

1. **Mức độ 1 (Cơ bản — Class, `__repr__`, Property):**
   Viết lớp `Product(name, price)` sử dụng `@property` để đảm bảo `price` luôn là số dương (`int` hoặc `float`, nếu $\le 0$ ném `ValueError`). Cài đặt `__repr__` dùng `type(self).__name__` để hỗ trợ kế thừa tốt.
2. **Mức độ 2 (Trung bình — Composition vs. Inheritance):**
   Xây dựng lớp `LimitedStack(max_size)` bằng kỹ thuật **Composition** (chứa một `list` nội bộ `_items`). Hỗ trợ các phương thức `push()`, `pop()`, `__len__()`, và ném `OverflowError` nếu đẩy vượt quá `max_size`.
3. **Mức độ 3 (Trung bình khá — ABC & Mixins & MRO):**
   Tạo lớp cơ sở trừu tượng `Exporter(ABC)` với `@abstractmethod def export(self, data)`. Tạo `JSONExporter`, `CSVExporter` và một `LoggingMixin` dùng `super().export(data)` để in log trước và sau khi export. Kiểm tra `__mro__` của lớp `LoggedJSONExporter(LoggingMixin, JSONExporter)`.
4. **Mức độ 4 (Khá — Descriptor & `__slots__`):**
   Viết một Data Descriptor `PositiveNumber` kiểm tra giá trị gán vào phải là số $> 0$. Áp dụng nó cho lớp `Rectangle` có sử dụng `__slots__` để tiết kiệm bộ nhớ (lưu ý cách lưu trữ giá trị khi không có `__dict__`).
5. **Mức độ 5 (Nâng cao — `__init_subclass__` & Registry):**
   Tạo lớp cha `Plugin` sử dụng `__init_subclass__(cls, plugin_name=None)` để tự động đăng ký mọi lớp con vào một dictionary `Plugin.registry`. Nếu lớp con không có phương thức `run()`, ném `TypeError` ngay lúc định nghĩa lớp.

---

## 10. Mini Project áp dụng kiến thức Chương 7 `[Kiến thức bổ sung]`

### Đề tài: Hệ thống Quản lý Kho & Đơn hàng mở rộng (Extensible Inventory & Order Engine)

**Mục tiêu:** Áp dụng tổng hợp các kiến thức trọng tâm của Chương 7 một cách thực tế nhưng vẫn giữ thiết kế gọn gàng theo tinh thần *Keep It Simple*.

**Yêu cầu kiến trúc:**
1. **Validation bằng Descriptor (`Mục 7.28`):** Tạo lớp `Typed` và `Positive` descriptor để tự động kiểm tra kiểu dữ liệu và giá trị dương cho `SKU`, `price`, `quantity` của lớp `Item`.
2. **Tối ưu bộ nhớ (`Mục 7.27`):** Sử dụng `__slots__` cho lớp `OrderLine(item, qty)` vì hệ thống có thể chứa hàng trăm nghìn dòng đơn hàng.
3. **Giao diện thanh toán bằng ABC (`Mục 7.18`) & Tự động đăng ký bằng `__init_subclass__` (`Mục 7.22`):**
   * Định nghĩa `PaymentGateway(ABC)` với phương thức trừu tượng `pay(amount)`.
   * Tự động đăng ký các cổng thanh toán con (`CreditCardGateway`, `VNPayGateway`, `MomoGateway`) vào `PaymentGateway.registry` theo tên.
4. **Proxy/Delegation (`Mục 7.26`):** Viết lớp `ReadOnlyInventoryProxy` bọc quanh đối tượng `Inventory`, cho phép gọi các phương thức đọc (`get_item`, `total_value`) qua `__getattr__`, nhưng chặn mọi thao tác ghi (`add_item`, `remove_item`) bằng cách ném `PermissionError`.
5. **Caching thông minh (`Mục 7.24`):** Dùng `weakref.WeakValueDictionary` để cache các đối tượng `Item` theo mã `SKU`, đảm bảo cùng một `SKU` chỉ tồn tại một thực thể trong bộ nhớ khi đang được dùng và tự giải phóng khi không còn tham chiếu.

**Kiểm thử đầu ra mong đợi:**
* Khởi tạo `Item` với giá âm $\rightarrow$ Ném `ValueError`.
* Gọi `PaymentGateway.create('vnpay')` $\rightarrow$ Tự động trả về thực thể `VNPayGateway` mà không cần chuỗi `if-elif-else`.
* Gọi `proxy.add_item(...)` trên `ReadOnlyInventoryProxy` $\rightarrow$ Ném `PermissionError`.