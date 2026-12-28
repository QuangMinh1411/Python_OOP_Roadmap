# Ghi chú Học tập: Chương 13 – Interfaces, Protocols, and ABCs
*Nguồn tài liệu: Fluent Python (2nd Edition) – Luciano Ramalho (O'Reilly), trang 431–486.*

---

> **Ghi chú về phạm vi tài liệu nguồn:** Các đoạn trích từ giáo trình được cung cấp cho phiên làm việc này bao phủ nhiều phần trọng tâm của Chương 13 (như *The Typing Map*, *Two Kinds of Protocols*, *Programming Ducks*, *Monkey Patching*, *Defensive Programming*, *Goose Typing* với `collections.abc` & `Tombola`, và *Static Protocols* với `typing.Protocol`). Một số ví dụ code hoàn chỉnh trong giáo trình (ví dụ: toàn bộ mã nguồn của *Example 13-2*, *13-4*, *13-6*, *13-7*, *13-10*, *13-11*, *13-18*) chỉ xuất hiện một phần hoặc được nhắc đến tên trong bản trích xuất; những đoạn code minh họa đầy đủ dưới đây sẽ ghi chú rõ ràng đâu là **mã trích/phỏng theo giáo trình** và đâu là **kiến thức bổ sung** để đảm bảo tính chính xác học thuật.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### Mục tiêu học tập (Learning Objectives)
*Dựa trên giới thiệu Chương 13, tr. 431–433 & Tóm tắt chương, tr. 486:*
1. Phân biệt và lựa chọn đúng **4 cách tiếp cận kiểu dữ liệu (typing approaches)** trong Python hiện đại ($\ge 3.8$) qua *The Typing Map*: Duck typing, Goose typing, Static typing, và Static duck typing.
2. Hiểu sự khác nhau giữa **giao thức động (dynamic protocol)** và **giao thức tĩnh (static protocol)**.
3. Áp dụng hiệu quả **Duck Typing** kết hợp lập trình phòng thủ (*defensive programming*) và nguyên tắc *"fail fast"* để tăng độ an toàn mà không mất tính linh hoạt.
4. Biết cách kế thừa từ các **lớp cơ sở trừu tượng (Abstract Base Classes – ABCs)** chuẩn trong `collections.abc`, cách tự thiết kế ABC (khi thực sự cần thiết) và hiểu khái niệm **lớp con ảo (virtual subclass)** qua phương thức `register`.
5. Nắm vững cách định nghĩa, mở rộng và kiểm tra **Static Protocols** bằng `typing.Protocol` (PEP 544) và `@runtime_checkable`.

### Kiến thức tiên quyết (Prerequisites)
- **Hệ thống mô hình dữ liệu Python (Python Data Model):** Cách hoạt động của các phương thức đặc biệt (*special methods* / *dunder methods* như `__getitem__`, `__len__`, `__iter__`, `__contains__`) – *Chương 1, 11, 12*.
- **Cơ bản về hướng đối tượng (OOP):** Lớp (*class*), kế thừa (*inheritance*), ghi đè phương thức (*method overriding*).
- **Gợi ý kiểu (Type Hints):** Cú pháp cơ bản của *type annotations*, mô-đun `typing`, khái niệm `Any` – *Chương 8*.

---

## 2. Các khái niệm quan trọng, định nghĩa chính xác

| Khái niệm (Thuật ngữ) | Định nghĩa chính xác | Nguồn (Giáo trình) |
| :--- | :--- | :--- |
| **Interface (Giao diện)** | Tập hợp các phương thức (*methods*) mà một đối tượng cung cấp để thực hiện một vai trò nhất định trong hệ thống. | tr. 431 |
| **Duck Typing (Định kiểu vịt)** | Cách tiếp cận mặc định của Python từ đầu: bỏ qua kiểm tra kiểu tường minh (tránh dùng `isinstance`), chỉ quan tâm đối tượng có hỗ trợ các thao tác/phương thức cần thiết hay không. | tr. 431–432, 435 |
| **Goose Typing (Định kiểu ngỗng)** | Cách tiếp cận dựa trên ABCs (từ Python 2.6), sử dụng `isinstance(obj, ABC)` tại thời điểm chạy (*runtime*) để kiểm tra đối tượng có tuân thủ giao diện trừu tượng hay không. | tr. 431–432, 442 |
| **Static Typing (Định kiểu tĩnh)** | Cách tiếp cận truyền thống (từ Python 3.5, PEP 484) sử dụng `type hints` và công cụ kiểm tra tĩnh bên ngoài (*external type checker* như Mypy) dựa trên kiểu danh nghĩa (*nominal types*). | tr. 431–432 |
| **Static Duck Typing (Định kiểu vịt tĩnh)** | Cách tiếp cận từ Python 3.8 (PEP 544) dùng lớp con của `typing.Protocol`, kiểm tra kiểu cấu trúc (*structural subtyping*) bằng công cụ kiểm tra tĩnh. | tr. 432, 466 |
| **Dynamic Protocol (Giao thức động)** | Giao thức không chính thức (*informal*) và không bị ép buộc (*unenforced*). Lớp chỉ cần cài đặt một phần phương thức cần thiết cho ngữ cảnh sử dụng. | tr. 402, 434 |
| **Static Protocol (Giao thức tĩnh)** | Giao thức được hình thức hóa bằng lớp con của `typing.Protocol`. Lớp triển khai phải cung cấp đầy đủ các phương thức được định nghĩa trong protocol. | tr. 402, 434 |
| **Monkey Patching** | Kỹ thuật thay đổi động một *module*, *class*, hoặc *function* tại thời điểm chạy (*runtime*) để thêm tính năng hoặc sửa lỗi. | tr. 438 |
| **Fail Fast (Thất bại nhanh)** | Thực hành lập trình phòng thủ (*defensive programming*): ném ngoại lệ (*runtime error*) sớm nhất có thể khi phát hiện đối số không hợp lệ, thay vì để lỗi bùng phát sâu bên trong chương trình. | tr. 440 |
| **Virtual Subclass (Lớp con ảo)** | Lớp không kế thừa trực tiếp từ ABC nhưng được đăng ký thông qua phương thức `ABC.register(Class)` để được `isinstance()` và `issubclass()` công nhận là lớp con của ABC đó. | tr. 445, 456 |

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Cơ chế dự phòng (Fallback) của Python với Sequence Protocol
*Nguồn: Mục "Python Digs Sequences", tr. 435–437.*
Khi một lớp không kế thừa `collections.abc.Sequence` và không cài đặt `__iter__` hay `__contains__`, Python vẫn cố gắng hỗ trợ vòng lặp và toán tử `in` nếu lớp đó có `__getitem__`:
1. **Khi duyệt (`for x in obj`):** Trình thông dịch tìm `__iter__`. Nếu không thấy, nó gọi `__getitem__(0)`, `__getitem__(1)`, ... tăng dần cho đến khi gặp `IndexError`.
2. **Khi kiểm tra thành viên (`item in obj`):** Trình thông dịch tìm `__contains__`. Nếu không thấy, nó thực hiện quét tuần tự (*sequential scan*) thông qua cơ chế lặp ở bước 1 để so sánh từng phần tử.

### 3.2. Nguyên lý kiểm tra giao diện tại Runtime của ABC (Goose Typing)
*Nguồn: Mục "Goose Typing", tr. 446–455.*
1. Khi bạn tạo lớp con kế thừa từ một ABC (ví dụ: `class MySeq(abc.MutableSequence)`), Python **không** báo lỗi ngay lúc định nghĩa lớp nếu thiếu phương thức trừu tượng (*abstract methods*).
2. Python chỉ kiểm tra tính đầy đủ của các phương thức trừu tượng tại **thời điểm khởi tạo đối tượng (instantiation)** — nếu thiếu bất kỳ `@abstractmethod` nào, `TypeError` sẽ được ném ra ngay lập tức.
3. Các phương thức cụ thể (*concrete methods*) sẵn có trên ABC (như `reverse`, `index`, `count`, `append` trên `MutableSequence`) chỉ phụ thuộc vào các phương thức trừu tượng, nên lớp con được hưởng miễn phí và có thể ghi đè (*override*) để tối ưu hiệu năng (ví dụ: dùng tìm kiếm nhị phân `bisect` cho `__contains__`).

### 3.3. Nguyên lý của Static Protocol & `@runtime_checkable`
*Nguồn: Mục "Static Protocols", tr. 466–478.*
1. Một lớp bất kỳ được coi là tương thích với `typing.Protocol` nếu nó có đầy đủ các phương thức với chữ ký (*signature*) khớp — **không cần kế thừa tường minh**.
2. Mặc định, các `Protocol` chỉ được kiểm tra bởi công cụ tĩnh (như Mypy). Để dùng được `isinstance(obj, MyProtocol)` lúc chạy, phải gắn decorator `@runtime_checkable`.
3. Khi mở rộng (*extend*) một `Protocol` đã có, nếu muốn lớp con cũng kiểm tra được lúc chạy, bạn **bắt buộc** phải gắn lại `@runtime_checkable` vì hành vi của decorator này không được kế thừa (*tr. 478*).

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Sơ đồ 4 cách tiếp cận định kiểu (*The Typing Map*, phỏng theo Hình 13-1, tr. 432)

```mermaid
quadrantChart
    title The Typing Map (Figure 13-1, tr. 432)
    x-axis "Structural types (Kiểu cấu trúc)" --> "Nominal types (Kiểu danh nghĩa)"
    y-axis "Static checking (Kiểm tra tĩnh)" --> "Runtime checking (Kiểm tra lúc chạy)"
    quadrant-1 "Goose typing (Python >= 2.6, ABCs, isinstance)"
    quadrant-2 "Duck typing (Mọi bản Python, tránh isinstance)"
    quadrant-3 "Static duck typing (Python >= 3.8, typing.Protocol)"
    quadrant-4 "Static typing (Python >= 3.5, PEP 484)"
```

### 4.2. Kiến trúc `Sequence` và `MutableSequence` trong `collections.abc`
*Phỏng theo Hình 13-2 (tr. 436) và Hình 13-3 (tr. 448):*

```mermaid
classDiagram
    class Container {
        <<abstract>>
        +__contains__()*
    }
    class Iterable {
        <<abstract>>
        +__iter__()*
    }
    class Sized {
        <<abstract>>
        +__len__()*
    }
    class Collection {
        <<abstract>>
        *(Added in Python 3.6)*
    }
    class Sequence {
        <<abstract>>
        +__getitem__()*
        +__contains__()
        +__iter__()
        +__reversed__()
        +index()
        +count()
    }
    class MutableSequence {
        <<abstract>>
        +__setitem__()*
        +__delitem__()*
        +insert()*
        +append()
        +reverse()
        +extend()
        +pop()
        +remove()
        +__iadd__()
    }

    Collection --|> Container
    Collection --|> Iterable
    Collection --|> Sized
    Sequence --|> Collection
    MutableSequence --|> Sequence
```

### 4.3. Phân cấp `Tombola` ABC và Lớp con ảo (*Virtual Subclass*)
*Phỏng theo Hình 13-5 (tr. 454) và Hình 13-7 (tr. 456):*

```mermaid
classDiagram
    class Tombola {
        <<abstract>>
        +load(iterable)*
        +pick()*
        +loaded()
        +inspect()
    }
    class BingoCage {
        +__init__(items)
        +load(items)
        +pick()
        +__call__()
    }
    class LotteryBlower {
        +__init__(iterable)
        +load(iterable)
        +pick()
        +loaded()
        +inspect()
    }
    class list {
        +__init__()
        +__len__()
        +extend()
        +__bool__()
    }
    class TomboList {
        +pick()
        +load()
        +loaded()
        +inspect()
    }

    BingoCage --|> Tombola : kế thừa thực
    LotteryBlower --|> Tombola : kế thừa thực
    TomboList --|> list : kế thừa thực
    TomboList ..|> Tombola : <<virtual subclass>> (register)
```

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### Ví dụ 1: Cài đặt một phần Sequence Protocol (*Example 13-1, tr. 434 — trích trực tiếp từ giáo trình*)
```python
class Vowels:
    def __getitem__(self, i):
        return 'AEIOU'[i]

v = Vowels()
print(v[0])       # Truy xuất theo chỉ mục dương
print(v[-1])      # Truy xuất theo chỉ mục âm
print(list(v))    # Python tự fallback gọi __getitem__ để lặp
print('E' in v)   # Python tự quét tuần tự qua __getitem__
print('Z' in v)
```
**Giải thích:** `Vowels` không hề kế thừa `Sequence` và không có `__iter__` hay `__contains__`. Nhờ cơ chế fallback của Python Data Model với `__getitem__`, đối tượng vẫn hỗ trợ chỉ mục, vòng lặp và toán tử `in`.
**Kết quả mong đợi:**
```text
A
U
['A', 'E', 'I', 'O', 'U']
True
False
```

---

### Ví dụ 2: Phòng thủ & "Fail Fast" khi nhận `iterable` (*Trích ý tưởng từ Example 13-10 & mục Fail Fast, tr. 440, 456*)
```python
# [Kiến thức giáo trình - mẫu thiết kế trong __init__ của LottoBlower]
class Bag:
    def __init__(self, iterable):
        # Sao chép thành list ngay khi khởi tạo để:
        # 1. Chấp nhận mọi loại iterable (list, tuple, generator...)
        # 2. Fail fast với TypeError nếu truyền vào số nguyên/None...
        # 3. Tránh làm thay đổi (mutate) dữ liệu gốc của caller
        self._items = list(iterable)

b = Bag((1, 2, 3)) # Hợp lệ dù truyền tuple
# b_err = Bag(123) # Báo lỗi ngay: TypeError: 'int' object is not iterable
```

---

### Ví dụ 3: Mở rộng `Static Protocol` (*Phỏng theo Example 13-18 & 13-20, tr. 474–478*)
```python
from typing import Protocol, runtime_checkable, Any, Iterable

@runtime_checkable
class RandomPicker(Protocol):
    def pick(self) -> Any: ...

@runtime_checkable # BẮT BUỘC gắn lại vì không được kế thừa!
class LoadableRandomPicker(RandomPicker, Protocol):
    def load(self, items: Iterable) -> None: ...

# [Kiến thức bổ sung: lớp minh họa tuân thủ protocol mà không kế thừa]
import random
class SimplePicker:
    def __init__(self, items: Iterable) -> None:
        self._items = list(items)
    def pick(self) -> Any:
        return random.choice(self._items)
    def load(self, items: Iterable) -> None:
        self._items.extend(items)

p = SimplePicker([10, 20, 30])
print(isinstance(p, RandomPicker))          # True
print(isinstance(p, LoadableRandomPicker))  # True
```

---

## 6. Các lỗi phổ biến và cách tránh

1. **Lạm dụng việc tự viết ABC mới:**
   - *Lỗi:* Tạo quá nhiều ABC không cần thiết trong mã ứng dụng khiến mã rườm rà, cứng nhắc (*Alex Martelli cảnh báo, tr. 446*).
   - *Cách tránh:* Ưu tiên dùng các ABC có sẵn trong `collections.abc`. Chỉ tạo ABC riêng khi bạn xây dựng *framework* hoặc trừu tượng rất tổng quát.
2. **Quên gắn lại `@runtime_checkable` khi kế thừa Static Protocol:**
   - *Lỗi:* Nghĩ rằng lớp con của một `@runtime_checkable` Protocol sẽ tự động kiểm tra được bằng `isinstance()`.
   - *Cách tránh:* Luôn gắn lại `@runtime_checkable` trực tiếp trên Protocol dẫn xuất (*tr. 478*).
3. **Aliasing tham số `iterable` thay vì sao chép:**
   - *Lỗi:* Viết `self._balls = iterable` khiến hàm pop/xóa bên trong làm biến đổi danh sách bên ngoài của người gọi.
   - *Cách tránh:* Luôn dùng `self._balls = list(iterable)` để vừa an toàn (*defensive copy*), vừa *fail fast* (*tr. 440, 456*).
4. **Dùng nhầm `numbers` ABCs cho kiểm tra kiểu tĩnh:**
   - *Lỗi:* Dùng `numbers.Integral`, `numbers.Real` trong *type hints* cho Mypy.
   - *Cách tránh:* Dùng `numbers` ABCs cho kiểm tra lúc chạy (*goose typing*), nhưng dùng *numeric static protocols* (`SupportsFloat`, `SupportsComplex`,...) cho *static type checkers* (*tr. 433, 478*).

---

## 7. So sánh các công nghệ hoặc phương pháp liên quan

| Tiêu chí | Duck Typing (Dynamic Protocol) | Goose Typing (ABCs) | Static Duck Typing (`typing.Protocol`) |
| :--- | :--- | :--- | :--- |
| **Thời điểm kiểm tra** | Lúc chạy (*Runtime*) | Lúc chạy (*Runtime*) | Lúc phân tích tĩnh (*Static*) & *Runtime* (nếu có `@runtime_checkable`) |
| **Phân loại kiểu** | Cấu trúc (*Structural*) | Danh nghĩa (*Nominal*, trừ lớp ảo `register`) | Cấu trúc (*Structural*) |
| **Công cụ kiểm tra** | Chính thao tác gọi hàm (`try/except`) | `isinstance()` / `issubclass()` | Mypy, Pyright... |
| **Yêu cầu cài đặt phương thức** | Có thể cài đặt **một phần** (*partial*) | Phải cài đặt **đủ** `@abstractmethod` | Phải cài đặt **đủ** phương thức trong protocol |
| **Phiên bản Python** | Mọi phiên bản | $\ge 2.6$ | $\ge 3.8$ (PEP 544) |

---

## 8. 10 câu hỏi ôn tập kèm đáp án

1. **Bốn cách tiếp cận định kiểu trong *The Typing Map* (Hình 13-1) là gì?**
   - *Đáp án:* Duck typing, Goose typing, Static typing, và Static duck typing (*tr. 431–432*).
2. **Tại sao đối tượng của lớp `Vowels` chỉ có `__getitem__` vẫn chạy được vòng lặp `for` và toán tử `in`?**
   - *Đáp án:* Do cơ chế dự phòng (*fallback*) của Python: khi thiếu `__iter__` và `__contains__`, trình thông dịch gọi `__getitem__` từ chỉ mục `0` trở đi cho đến khi gặp `IndexError` (*tr. 436–437*).
3. **Điểm khác biệt chính giữa Dynamic Protocol và Static Protocol về mặt triển khai phương thức?**
   - *Đáp án:* Dynamic protocol không bị ép buộc và có thể chỉ cài đặt một phần; Static protocol yêu cầu lớp phải cung cấp đầy đủ các phương thức đã khai báo (*tr. 402, 434*).
4. **Monkey patching là gì?**
   - *Đáp án:* Là kỹ thuật thay đổi động *module*, *class*, hoặc *function* tại thời điểm chạy (*runtime*) để thêm tính năng hoặc sửa lỗi (*tr. 438*).
5. **Lợi ích của việc viết `self._balls = list(iterable)` thay vì kiểm tra `isinstance(iterable, list)`?**
   - *Đáp án:* Chấp nhận mọi `iterable`, tạo bản sao tránh sửa dữ liệu gốc của caller, và thất bại nhanh (*fail fast*) với `TypeError` rõ ràng nếu đầu vào không lặp được (*tr. 440, 456*).
6. **ABC `Collection` được thêm vào từ Python nào và gồm 3 ABC cha nào?**
   - *Đáp án:* Python 3.6; kế thừa từ `Iterable`, `Container`, và `Sized` (*tr. 436, 449–450*).
7. **Lớp con ảo (*virtual subclass*) được tạo như thế nào?**
   - *Đáp án:* Dùng phương thức `register` (dạng hàm hoặc decorator `@MyABC.register`) để đăng ký lớp với ABC mà không cần kế thừa trực tiếp (*tr. 445, 456*).
8. **Khi một lớp kế thừa ABC nhưng thiếu `@abstractmethod`, lỗi xảy ra lúc nào?**
   - *Đáp án:* Xảy ra tại thời điểm khởi tạo đối tượng (*instantiation*), ném ra `TypeError` (*dựa trên cơ chế ABC chuẩn và kiểm chứng tại tr. 455*).
9. **Vì sao `Tombola.inspect()` bắt `LookupError` thay vì chỉ `IndexError`?**
   - *Đáp án:* Vì `LookupError` là lớp cha của cả `IndexError` và `KeyError`, giúp các lớp con dùng chuỗi hoặc ánh xạ (dict) đều tuân thủ được giao diện (*tr. 454–455*).
10. **Có nên dùng `numbers` ABCs cho static type checking không?**
    - *Đáp án:* Không. `numbers` ABCs phù hợp cho runtime check, còn static type checking nên dùng numeric static protocols (`SupportsComplex`, `SupportsFloat`,...) (*tr. 478*).

---

## 9. 5 bài tập thực hành tăng dần độ khó

1. **Cơ bản (Duck Typing):** Tạo lớp `Alphabet` chỉ cài đặt `__getitem__` trả về chữ cái tiếng Anh từ `'A'` đến `'Z'`. Kiểm chứng việc dùng `Alphabet()[2]`, vòng lặp `for`, và toán tử `'M' in Alphabet()`.
2. **Trung bình (Monkey Patching):** Viết một lớp `Deck` giống `FrenchDeck` (chỉ có `__len__` và `__getitem__`). Thử gọi `random.shuffle(deck)` để thấy lỗi, sau đó dùng *monkey patching* gắn thêm `__setitem__` tại runtime để `shuffle()` hoạt động.
3. **Trung bình – Khá (Subclassing ABC):** Tạo lớp `CustomList` kế thừa từ `collections.abc.MutableSequence` bao bọc một `list` nội bộ. Cài đặt 5 phương thức trừu tượng (`__getitem__`, `__setitem__`, `__delitem__`, `__len__`, `insert`) và thử dùng các phương thức thừa kế miễn phí như `append()`, `reverse()`, `pop()`.
4. **Khá (Custom ABC & Virtual Subclass):** Tự định nghĩa ABC `Serializer` có `@abstractmethod` là `serialize(self, data) -> str`. Tạo một lớp con thực `JSONSerializer` và một lớp con ảo `CSVSerializer` (dùng `@Serializer.register`). Kiểm tra bằng `isinstance()` và `issubclass()`.
5. **Nâng cao (Static Protocols):** Định nghĩa `@runtime_checkable class Closable(Protocol)` có phương thức `close(self) -> None`. Sau đó mở rộng thành `FlushableClosable` có thêm `flush(self) -> None`. Dùng `mypy` kiểm tra một lớp bất kỳ có cài đặt cả 2 phương thức mà không kế thừa.

---

## 10. Mini Project: Hệ thống Plugin Thông báo (Notification System)

**Mục tiêu:** Áp dụng *Goose Typing* (`ABC`), *Virtual Subclass*, *Fail Fast*, và *Static Protocol* để thiết kế bộ gửi thông báo mở rộng được.

**Yêu cầu kỹ thuật:**
1. Định nghĩa một `@runtime_checkable class Notifier(Protocol)` với phương thức `send(self, message: str) -> None`.
2. Tạo một ABC `BaseNotifier(abc.ABC)` có:
   - Phương thức trừu tượng `send(self, message: str) -> None`.
   - Phương thức cụ thể `send_batch(self, messages: Iterable[str]) -> None` chuyển `messages` thành `list(messages)` (*fail fast*) rồi gọi `self.send()` cho từng tin.
3. Xây dựng 2 lớp thực kế thừa `BaseNotifier`: `EmailNotifier` và `SMSNotifier`.
4. Xây dựng 1 lớp độc lập `ConsoleLogger` (không kế thừa `BaseNotifier`) nhưng có `send(self, message: str) -> None`. Kiểm chứng nó vẫn tương thích với `Notifier` Protocol.
5. *(Mở rộng)* Viết hàm `dispatch(notifier: Notifier, messages: Iterable[str])` thực hiện kiểm tra fail fast đầu vào và gửi toàn bộ thông điệp.