# Ghi chú học tập Chương 3: Khi các đối tượng giống nhau (When Objects Are Alike)

> **Lưu ý về tài liệu nguồn:** Tài liệu nguồn là bản trích xuất từ sách *Python Object-Oriented Programming (5th Edition)* (PacktPublishing) và **không có đánh số trang**. Các trích dẫn dưới đây được dẫn theo **số mục (Section)**.
>
> **Các phần có mặt trong bản trích xuất Chương 3:**
>
> * Thảo luận về biến lớp (`Contact.all_contacts`), truy cập qua `self` và ghi đè `__repr__()` (không có tiêu đề mục rõ ràng, nằm trước Mục `3.2.1`).
>
> * **Mục `3.2.1 Extending built-ins`:** Đoạn giới thiệu về kế thừa từ lớp dựng sẵn `list`.
>
> * Phần thảo luận về **Đa hình (Polymorphism)** với ví dụ `OggFile(AudioFile)` và kiểm thử `MP3File`, `WavFile`, `OggFile`.
>
> * **Mục `3.6 Recall`:** Tóm tắt các ý chính của Chương 3.
>
> **Các phần bị khuyết/cắt gọn trong bản trích xuất nguồn:**
>
> * Không có hình ảnh (Figure) nào trong phần trích xuất Chương 3.
>
> * Đoạn code đầy đủ của lớp `Contact`, `ContactList` (kế thừa từ `list`), lớp cha `AudioFile`, `MP3File`, `WavFile` bị khuyết.
>
> * Chi tiết về Đa kế thừa (Multiple inheritance), lớp trộn (Mixin), Thứ tự giải quyết phương thức (Method Resolution Order - MRO), và định nghĩa chi tiết về Duck typing chỉ xuất hiện tóm tắt ở mục `3.6 Recall`.

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### Nội dung giáo trình (Tổng hợp từ Mục 3.2.1 & 3.6 Recall)

Sau khi hoàn thành Chương 3, sinh viên cần nắm vững:

* Nguyên lý **Kế thừa (Inheritance)**: cách lớp con (subclass) kế thừa, mở rộng (extend) hoặc chuyên biệt hóa (specialize) lớp cha (superclass) để tránh lặp code.

* Cách sử dụng biến lớp (Class variable) vs. biến thực thể (Instance variable) khi thao tác qua `self`.

* Kỹ thuật mở rộng các kiểu dữ liệu dựng sẵn (Extending built-ins) như `list`.

* **Đa kế thừa (Multiple inheritance)** và cách kết hợp lớp chủ (host class) với lớp trộn (mixin class) thông qua Thứ tự giải quyết phương thức (**Method Resolution Order - MRO**).

* **Đa hình (Polymorphism)** và quy tắc **Duck typing** trong Python.

### Kiến thức bổ sung (Gợi ý từ giảng viên)

**Kiến thức tiên quyết cần có:**

1. Hiểu rõ cách định nghĩa lớp (`class`), hàm khởi tạo (`__init__`), tham số `self` và chú thích kiểu (Type hints) từ Chương 2.

2. Quen thuộc với các kiểu dữ liệu dựng sẵn (`list`, `dict`, `str`) và ngoại lệ cơ bản (`Exception`).

## 2. Các khái niệm quan trọng, định nghĩa chính xác

### Nội dung giáo trình

1. **Kế thừa (Inheritance) (Mục 3.6 Recall):**

   * Là nguyên lý thiết kế hướng đối tượng trung tâm cho phép một lớp con (subclass) kế thừa các đặc điểm từ một lớp cha (superclass), giúp tiết kiệm việc lập trình sao chép-dán (copy-and-paste). Lớp con có thể mở rộng (extend) để thêm tính năng hoặc chuyên biệt hóa (specialize) lớp cha.

2. **Đa kế thừa (Multiple inheritance) & Mixin (Mục 3.6 Recall):**

   * Là tính năng cho phép một lớp kế thừa từ nhiều lớp cha trong Python. Dạng phổ biến nhất là một lớp chủ (host class) kết hợp với các định nghĩa lớp trộn (**mixin class**).

3. **Thứ tự giải quyết phương thức (Method Resolution Order - MRO) (Mục 3.6 Recall):**

   * Cơ chế mà Python sử dụng để kết hợp nhiều lớp và xác định thứ tự tìm kiếm phương thức/thuộc tính, đặc biệt hữu ích khi xử lý các tính năng chung như khởi tạo (`__init__`).

4. **Đa hình (Polymorphism) (Phần `AudioFile` & Mục 3.6 Recall):**

   * Cho phép tạo nhiều lớp khác nhau cung cấp các cài đặt thay thế (alternative implementations) cho cùng một giao ước (contract). Ví dụ: mỗi lớp con của `AudioFile` cài đặt phương thức `play()` theo cách riêng, nhưng trình phát nhạc có thể gọi `play()` bằng cùng một đoạn code.

5. **Duck typing (Mục 3.6 Recall):**

   * Quy tắc kiểu động trong Python cho phép bất kỳ lớp nào có các phương thức phù hợp đều có thể thay thế cho nhau mà không nhất thiết phải kế thừa cùng một lớp cha.

6. **Phương thức `__repr__()` (Phần trước Mục 3.2.1):**

   * Được sử dụng bởi hàm dựng sẵn `repr()`, thường dùng khi in đối tượng trong môi trường tương tác Python REPL. Thường được thiết kế để tạo ra một dòng mã Python có thể tái tạo lại đối tượng đó (sử dụng `__class__` và `__name__`).

### Kiến thức bổ sung (Giảng viên làm rõ)

* **Nguyên lý Liskov / "Is-a" relationship:** Kế thừa biểu diễn mối quan hệ *"là một"* (ví dụ: `MP3File` *là một* `AudioFile`).

* **Thuật toán C3 Linearization:** Là thuật toán đứng sau **MRO** trong Python (có thể xem bằng `ClassName.__mro__` hoặc `ClassName.mro()`).

  Thực hành: [Kiểm tra MRO và thứ tự gọi cho 3 đồ thị kế thừa](thursday/inheritance_for_better_or_for_worse_mro.md#11-thực-hành-kiểm-tra-mro-cho-3-đồ-thị-kế-thừa-phức-tạp), kèm [script chạy và tự đối chiếu kết quả](thursday/mro_examples.py).

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Cơ chế tra cứu biến lớp qua `self` (Nội dung giáo trình - Trước Mục 3.2.1)

1. **Bước 1 (Đọc giá trị `self.all_contacts`):** Python tìm thuộc tính `all_contacts` trên chính đối tượng thực thể (`self`). Nếu không tìm thấy, Python sẽ tự động tìm lên cấp độ **lớp** (`Contact`). Do đó, đọc `self.all_contacts` thành công.

2. **Bước 2 (Ghi giá trị `self.all_contacts = ...`):** Nếu bạn cố tình **gán** giá trị bằng `self.all_contacts`, Python sẽ **không** cập nhật biến lớp, mà tạo ra một **biến thực thể (instance variable) mới** gắn riêng cho đối tượng đó. Muốn sửa biến lớp, bắt buộc phải ghi qua tên lớp: `Contact.all_contacts`.

### 3.2. Cơ chế Đa hình trong ví dụ `AudioFile` (Nội dung giáo trình)

1. **Bước 1:** Lớp cha `AudioFile` định nghĩa `__init__()` và chỉ khai báo chú thích kiểu (type hint) cho biến lớp `ext` (giúp công cụ `mypy` kiểm tra). Nó không lưu giá trị cụ thể của `ext`.

2. **Bước 2:** Lớp con (như `OggFile`, `MP3File`, `WavFile`) định nghĩa biến lớp `ext = ".ogg"` (hoặc `".mp3"`, `".wav"`) và cài đặt lại phương thức `play()`.

3. **Bước 3:** Khi khởi tạo `OggFile(Path("..."))`, phương thức `__init__()` được kế thừa từ `AudioFile` sẽ truy cập `self.ext` và lấy đúng giá trị `".ogg"` của lớp con để kiểm tra phần mở rộng hợp lệ.

4. **Bước 4:** Khi gọi `.play()`, Python gọi đúng phiên bản `play()` của lớp con tương ứng.

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Sơ đồ lớp Đa hình `AudioFile` (Chuyển thể từ phần mô tả giáo trình)

```mermaid
classDiagram
    class AudioFile {
        +ext: str
        +filepath: Path
        +__init__(filepath: Path)
        +play()
    }
    class MP3File {
        +ext = ".mp3"
        +play()
    }
    class WavFile {
        +ext = ".wav"
        +play()
    }
    class OggFile {
        +ext = ".ogg"
        +play()
    }

    AudioFile <|-- MP3File
    AudioFile <|-- WavFile
    AudioFile <|-- OggFile

```

### 4.2. Sơ đồ tra cứu thuộc tính (Biến thực thể vs. Biến lớp)

```mermaid
flowchart TD
    A["Truy cập self.attr"] --> B{"Có trong từ điển<br/>thực thể (instance.__dict__)?"}
    B -- "Có" --> C["Trả về giá trị từ instance"]
    B -- "Không" --> D{"Có trong lớp<br/>(Class.__dict__)?"}
    D -- "Có" --> E["Trả về giá trị từ class"]
    D -- "Không" --> F["Tìm tiếp theo MRO lên lớp cha<br/>(hoặc ném AttributeError)"]

```

### 4.3. Bảng phân biệt Biến lớp vs. Biến thực thể (Tổng hợp từ giáo trình)

| Thao tác | Cú pháp | Hành vi trong Python | 
| ----- | ----- | ----- | 
| **Đọc biến lớp** | `self.all_contacts` hoặc `Contact.all_contacts` | Đều đọc được giá trị dùng chung của lớp (nếu instance chưa bị ghi đè). | 
| **Sửa/Gán biến lớp** | `Contact.all_contacts = ...` | Thay đổi đúng biến lớp, ảnh hưởng mọi thực thể. | 
| **Gán qua `self`** | `self.all_contacts = ...` | **Tạo biến thực thể mới** chỉ thuộc về `self`, che khuất (shadow) biến lớp. | 

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### 5.1. Ví dụ từ giáo trình: Lớp con `OggFile` (Phần Đa hình)

```
class OggFile(AudioFile):
    ext = ".ogg"
    def play(self) -> None:
        print(f"playing {self.filepath} as ogg")

```

**Kết quả kiểm thử trong giáo trình:**

```
>>> p_1 = MP3File(Path("Heart of the Sunrise.mp3"))
>>> p_1.play()
playing Heart of the Sunrise.mp3 as mp3
>>> p_2 = WavFile(Path("Roundabout.wav"))
>>> p_2.play()
playing Roundabout.wav as wav
>>> p_3 = OggFile(Path("Heart of the Sunrise.ogg"))
>>> p_3.play()
playing Heart of the Sunrise.ogg as ogg
>>> error = MP3File(Path("The Fish.mov"))
Traceback (most recent call last):
...

```

### 5.2. Ví dụ bổ sung (Giảng viên minh họa hoàn chỉnh `AudioFile` & `ContactList`)

*(Lưu ý: Đoạn code dưới đây là **kiến thức bổ sung** để sinh viên có thể chạy thử ngay, vì bản trích xuất bị khuyết phần định nghĩa `AudioFile` và `ContactList`).*

```
from pathlib import Path

class AudioFile:
    ext: str

    def __init__(self, filepath: Path) -> None:
        if not filepath.suffix == self.ext:
            raise ValueError(f"Invalid file format: {filepath.suffix}")
        self.filepath = filepath

class MP3File(AudioFile):
    ext = ".mp3"
    def play(self) -> None:
        print(f"playing {self.filepath} as mp3")

class ContactList(list["Contact"]):
    def search(self, name: str) -> list["Contact"]:
        return [c for c in self if name in c.name]

class Contact:
    all_contacts = ContactList()

    def __init__(self, name: str, email: str) -> None:
        self.name = name
        self.email = email
        Contact.all_contacts.append(self)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, email={self.email!r})"

```

**Kết quả mong đợi:**

```
>>> c1 = Contact("John A", "johna@example.net")
>>> c2 = Contact("John B", "johnb@sloop.net")
>>> [c.name for c in Contact.all_contacts.search("John")]
['John A', 'John B']

```

## 6. Các lỗi phổ biến và cách tránh

### Nội dung giáo trình

1. **Gán biến lớp thông qua `self` (Phần trước Mục 3.2.1):**

   * *Lỗi:* Viết `self.all_contacts = []` khi muốn làm rỗng danh sách dùng chung. Điều này vô tình tạo ra một biến thực thể mới riêng cho đối tượng đó.

   * *Cách tránh:* Luôn dùng tên lớp (`Contact.all_contacts`) khi muốn gán lại giá trị cho biến lớp.

2. **Lớp con thiếu thuộc tính lớp `ext` được yêu cầu bởi lớp cha (Phần `AudioFile`):**

   * *Cách tránh:* Khai báo chú thích kiểu (`ext: str`) ở lớp cha để các công cụ như `mypy` cảnh báo sớm khi một lớp con quên gán `ext`.

### Kiến thức bổ sung

3. **Quên gọi `super().__init__()` khi ghi đè hàm khởi tạo:**

   * *Hậu quả:* Các thuộc tính của lớp cha không được khởi tạo, dẫn đến `AttributeError`.

   * *Cách tránh:* Luôn gọi `super().__init__(...)` trong `__init__()` của lớp con.

## 7. So sánh các công nghệ hoặc phương pháp liên quan

### 7.1. Kế thừa (Inheritance) vs. Duck Typing (Mục 3.6 Recall)

| Tiêu chí | Kế thừa (Inheritance) | Duck Typing | 
| ----- | ----- | ----- | 
| **Quan hệ lớp** | Lớp con kế thừa tường minh từ lớp cha (`class Sub(Super)`). | Không cần chung lớp cha, chỉ cần có cùng tập phương thức. | 
| **Tái sử dụng mã** | Cao (tự động thừa hưởng thuộc tính và phương thức từ lớp cha). | Thấp hơn (các lớp độc lập tự cài đặt phương thức). | 
| **Độ linh hoạt** | Thấp hơn do ràng buộc cấu trúc phân cấp lớp. | Rất cao, đúng phong cách năng động của Python. | 

## 8. 10 câu hỏi ôn tập kèm đáp án

 1. **Câu 1 (Trước Mục 3.2.1):** Vì sao ta có thể đọc `self.all_contacts` trong một phương thức dù `all_contacts` là biến lớp?

    * *Đáp án:* Vì khi không tìm thấy thuộc tính trên đối tượng (`self`), Python sẽ tự động tìm tiếp trên lớp của đối tượng đó.

 2. **Câu 2 (Trước Mục 3.2.1):** Điều gì xảy ra nếu bạn gán `self.all_contacts = ...` bên trong một phương thức?

    * *Đáp án:* Python sẽ tạo ra một biến thực thể mới gắn riêng cho đối tượng đó thay vì thay đổi biến lớp.

 3. **Câu 3 (Trước Mục 3.2.1):** Phương thức đặc biệt `__repr__()` thường được thiết kế để trả về chuỗi như thế nào?

    * *Đáp án:* Một dòng mã Python có thể tái tạo lại chính đối tượng đó (thường dùng `__class__` và `__name__`).

 4. **Câu 4 (Mục 3.2.1):** Việc kế thừa từ lớp dựng sẵn như `list` mang lại lợi ích gì trong ví dụ `Contact`?

    * *Đáp án:* Cho phép thêm trực tiếp các phương thức tìm kiếm (như `search()`) vào chính danh sách chứa các đối tượng thay vì nhồi nhét vào lớp `Contact`.

 5. **Câu 5 (Phần `AudioFile`):** Trong ví dụ `AudioFile`, việc lớp cha có thể truy cập biến lớp `ext` của lớp con thể hiện nguyên lý OOP nào?

    * *Đáp án:* Đa hình (Polymorphism).

 6. **Câu 6 (Phần `AudioFile`):** Tại sao nên thêm chú thích kiểu (type hint) cho `ext` ở lớp cha `AudioFile` dù lớp cha không gán giá trị cho nó?

    * *Đáp án:* Để các công cụ kiểm tra kiểu như `mypy` có thể cảnh báo nếu một lớp con nào đó quên định nghĩa `ext`.

 7. **Câu 7 (Mục 3.6 Recall):** Dạng đa kế thừa (Multiple inheritance) phổ biến nhất trong Python là gì?

    * *Đáp án:* Một lớp chủ (host class) kết hợp với một hoặc nhiều lớp trộn (mixin class).

 8. **Câu 8 (Mục 3.6 Recall):** Cơ chế nào giúp Python xử lý thứ tự tìm kiếm phương thức và khởi tạo khi dùng đa kế thừa?

    * *Đáp án:* Thứ tự giải quyết phương thức (Method Resolution Order - MRO).

 9. **Câu 9 (Mục 3.6 Recall):** Lợi ích chính của Đa hình (Polymorphism) là gì?

    * *Đáp án:* Cho phép nhiều lớp cung cấp các cài đặt khác nhau cho cùng một giao ước (contract), giúp mã gọi có thể sử dụng thống nhất một giao diện.

10. **Câu 10 (Mục 3.6 Recall):** Duck typing cho phép điều gì trong Python?

    * *Đáp án:* Bất kỳ lớp nào có đúng các phương thức cần thiết đều có thể thay thế cho nhau mà không bắt buộc kế thừa chung lớp cha.

## 9. 5 bài tập thực hành tăng dần độ khó

*(Các bài tập dưới đây là **kiến thức bổ sung** do giảng viên thiết kế bám sát Chương 3)*

1. **Bài 1 (Cơ bản - Kế thừa đơn):** Tạo lớp `Employee(name, salary)` và lớp con `Manager(Employee)` có thêm thuộc tính `department` và phương thức `give_raise()`. Cài đặt `__repr__()` cho cả hai lớp.

2. **Bài 2 (Trung bình - Mở rộng built-in `dict`):** Viết lớp `DefaultKeyDict(dict)` ghi đè `__missing__()` để tự động trả về `"N/A"` khi truy cập khóa không tồn tại thay vì ném `KeyError`.

3. **Bài 3 (Trung bình khá - Đa hình `AudioFile`):** Hoàn thiện hệ thống `AudioFile`, `MP3File`, `WavFile`, `OggFile` và bổ sung thêm `FlacFile`. Viết hàm `play_all(files: list[AudioFile])` chạy đa hình cho toàn bộ danh sách.

4. **Bài 4 (Khá - Mixin & Đa kế thừa):** Tạo lớp trộn `LoggableMixin` có phương thức `log(message: str)` in kèm tên lớp (`self.__class__.__name__`). Kết hợp `LoggableMixin` vào lớp `Manager` ở Bài 1 và in ra `Manager.__mro__`.

5. **Bài 5 (Nâng cao - Duck Typing):** Viết một lớp `StreamingAudio` **không kế thừa** từ `AudioFile` nhưng có phương thức `play()`. Truyền cả `MP3File` và `StreamingAudio` vào hàm `play_all()` và kiểm chứng tính linh hoạt của duck typing.

## 10. Mini Project áp dụng kiến thức của chương

*(Đề bài **kiến thức bổ sung** do giảng viên thiết kế tổng hợp kỹ năng Chương 3)*

### Tên dự án: Trình phát đa phương tiện & Quản lý danh bạ thông minh

**Mục tiêu:** Kết hợp Kế thừa mở rộng built-in (`list`), Biến lớp, Đa hình (`AudioFile`), Mixin và `__repr__()`.

**Yêu cầu chức năng:**

1. **Module `contacts.py`:** Xây dựng `ContactList(list)` có phương thức `search(keyword: str)` và lớp `Contact` lưu `all_contacts = ContactList()`. Cài đặt `__repr__()` chuẩn tái tạo đối tượng.

2. **Module `media.py`:** Xây dựng hệ thống `AudioFile` cùng 3 lớp con `MP3File`, `WavFile`, `OggFile`. Kết hợp `LoggableMixin` để ghi log mỗi khi một tệp được phát.

3. **Module `main.py`:** Khởi tạo ít nhất 3 liên hệ và 3 tệp âm thanh khác định dạng, thử tìm kiếm danh bạ và phát toàn bộ danh sách tệp bằng một vòng lặp đa hình duy nhất.
