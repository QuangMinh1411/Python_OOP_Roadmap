# Chương 6 – Item 45: Consider `@property` Instead of Refactoring Attributes (Cân nhắc sử dụng `@property` thay vì tái cấu trúc thuộc tính)

> **Lưu ý về tài liệu nguồn (*Effective Python* - Brett Slatkin):**
> Trong bản trích xuất nguồn đính kèm, nội dung của **Item 45** chỉ có đoạn mở đầu giới thiệu công dụng của `@property` khi chuyển đổi thuộc tính số học thành phép tính tức thời (on-the-fly calculation), một đoạn cuối bị cắt ngang (`"@property too heavily."`) và số trang tham chiếu trong Index (`tr. 186–189`). Phần thân bài và các ví dụ gốc của Item 45 không xuất hiện trong bản trích xuất này.
> Do đó, tài liệu phân tách rõ ràng:
> * **\[Nguồn giáo trình\]**: Các ý chính và trích dẫn có thực trong tài liệu nguồn.
> * **\[Kiến thức bổ sung\]**: Giải thích nguyên lý, sơ đồ Mermaid, ví dụ minh họa và các lỗi thường gặp do giảng viên biên soạn để hoàn thiện bài học.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### Mục tiêu học tập
Sau khi học xong Item 45, sinh viên cần đạt được:
* Hiểu được cách sử dụng `@property` để nâng cấp một thuộc tính dữ liệu thông thường (plain attribute) thành thuộc tính có logic tính toán động mà không làm thay đổi giao diện (API) của lớp *(Nguồn: Item 45, tr. 186–189)*.
* Biết cách bảo vệ mã nguồn của bên gọi (call sites) khỏi việc phải viết lại hàng loạt khi yêu cầu nghiệp vụ thay đổi *(Nguồn: Item 45)*.
* Nhận diện được giới hạn của `@property` để biết thời điểm dừng lại và chuyển sang giải pháp tái cấu trúc (refactoring) thực sự hoặc dùng Descriptor thay vì lạm dụng `@property` quá mức *(Nguồn: Item 45 & Item 46)*.

### Kiến thức tiên quyết **\[Kiến thức bổ sung\]**
* **Plain Attributes vs. Getters/Setters** *(Item 44, tr. 181–185)*: Hiểu lý do Python ưu tiên thuộc tính công khai đơn giản thay vì viết phương thức `get_x()` / `set_x()`.
* **Cú pháp Decorator cơ bản** *(Chương 3, Item 26)*: Nắm vững cách hoạt động của `@decorator` và `@<attribute>.setter`.
* **Tính đóng gói (Encapsulation)** trong lập trình hướng đối tượng (OOP).

---

## 2. Các khái niệm quan trọng, định nghĩa chính xác

| Khái niệm / Thuật ngữ | Định nghĩa & Vai trò | Nguồn dẫn |
| :--- | :--- | :--- |
| **`@property` decorator** | Công cụ tích hợp sẵn (built-in) của Python giúp các thao tác truy cập thuộc tính đơn giản trên một thực thể (instance) trở nên thông minh hơn (thực thi logic ẩn bên dưới). | Item 44 & Item 45 |
| **On-the-fly calculation (Tính toán tức thời)** | Cơ chế tính toán giá trị động ngay tại thời điểm thuộc tính được đọc hoặc gán, thay vì chỉ đọc/ghi một biến tĩnh lưu sẵn trong bộ nhớ. | Item 45 |
| **Call sites (Điểm gọi mã)** | Các vị trí trong chương trình (hoặc mã nguồn của người dùng thư viện) đang truy cập trực tiếp vào thuộc tính của đối tượng (ví dụ: `obj.attr` hoặc `obj.attr = val`). | Item 45 |
| **Refactoring (Tái cấu trúc mã nguồn)** | **\[Kiến thức bổ sung\]** Quá trình thay đổi cấu trúc bên trong của mã nguồn (như đổi tên thuộc tính, đổi thuộc tính thành phương thức) nhằm cải thiện thiết kế, nhưng có nguy cơ làm hỏng các *call sites* nếu thay đổi giao diện công khai. | Item 45 (Index: tr. 186–189) |

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Vấn đề đặt ra trong phát triển phần mềm **\[Nguồn giáo trình: Item 45\]**
1. Ban đầu, bạn thiết kế một lớp với một thuộc tính số học thông thường (ví dụ: `obj.value = 10`). Nhiều nơi trong hệ thống (*call sites*) đã sử dụng trực tiếp thuộc tính này.
2. Khi yêu cầu mở rộng, giá trị đó không còn là một con số tĩnh nữa mà cần được tính toán động dựa trên trạng thái hiện tại (on-the-fly calculation) hoặc cần kiểm tra điều kiện khi cập nhật.
3. Nếu bạn xóa thuộc tính cũ và thay bằng các phương thức mới (refactoring giao diện lớp), toàn bộ các *call sites* đang dùng lớp của bạn sẽ bị lỗi và buộc phải viết lại.

### 3.2. Giải pháp bằng `@property` **\[Nguồn giáo trình & Kiến thức bổ sung\]**
1. **\[Kiến thức bổ sung\]** Đổi tên biến lưu trữ trạng thái nội bộ sang dạng bảo vệ (ví dụ thêm tiền tố gạch dưới `_`).
2. **\[Nguồn giáo trình\]** Định nghĩa một phương thức trùng tên với thuộc tính ban đầu và gắn decorator `@property` để xử lý logic tính toán động khi đọc dữ liệu.
3. **\[Kiến thức bổ sung\]** Nếu thuộc tính cho phép gán giá trị mới, định nghĩa thêm phương thức gắn decorator `@<tên_thuộc_tính>.setter` để cập nhật lại trạng thái nội bộ tương ứng.
4. **\[Nguồn giáo trình\]** Toàn bộ các *call sites* giữ nguyên cú pháp truy cập thuộc tính cũ (`obj.attr`), nhưng bên dưới đã chạy hành vi mới.

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### Sơ đồ 1: Quá trình tiến hóa thiết kế thuộc tính mà không phá vỡ Call Sites **\[Nguồn giáo trình & Kiến thức bổ sung\]**

```mermaid
flowchart TD
    A[Giai đoạn 1: Dùng Plain Attribute<br/>obj.quota = 100] --> B[Nhiều Call Sites phụ thuộc<br/>vào cú pháp obj.quota]
    B --> C{Yêu cầu mới:<br/>Cần tính toán động / kiểm tra}
    C -->|Cách 1: Refactor đổi sang method<br/>obj.get_quota / obj.set_quota| D[Hậu quả: Phá vỡ API,<br/>phải sửa mọi Call Sites]
    C -->|Cách 2: Dùng @property<br/>giữ nguyên tên quota| E[Kết quả: Call Sites giữ nguyên,<br/>logic mới chạy ngầm bên dưới]
    E --> F{Tiếp tục mở rộng quá nhiều?}
    F -->|Quá tải @property| G[Cảnh báo: Không lạm dụng @property quá mức,<br/>cần Refactor thực sự hoặc dùng Descriptor]
```

### Sơ đồ 2: Cơ chế điều hướng bên trong Python khi truy cập `@property` **\[Kiến thức bổ sung\]**

```mermaid
sequenceDiagram
    participant Caller as Call Site (Mã gọi)
    participant Obj as Instance của Class
    participant Prop as @property (Getter / Setter)
    participant State as Trạng thái nội bộ (_data)

    Note over Caller, State: Thao tác đọc (Read)
    Caller->>Obj: x = obj.quota
    Obj->>Prop: Kích hoạt hàm @property def quota(self)
    Prop->>State: Đọc & tính toán tức thời (on-the-fly)
    State-->>Prop: Giá trị tính toán
    Prop-->>Caller: Trả về kết quả x

    Note over Caller, State: Thao tác ghi (Write)
    Caller->>Obj: obj.quota = 50
    Obj->>Prop: Kích hoạt hàm @quota.setter
    Prop->>State: Kiểm tra hợp lệ & cập nhật biến nội bộ
    State-->>Caller: Hoàn tất phép gán
```

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

> **Ghi chú:** Do đoạn code mẫu của Item 45 không nằm trong phần trích xuất nguồn, ví dụ dưới đây là **\[Kiến thức bổ sung\]** được xây dựng sát với ngữ cảnh bài toán tính toán động được mô tả trong sách.

### Ví dụ: Chuyển đổi thuộc tính số học thành tính toán tức thời **\[Kiến thức bổ sung\]**

**Giai đoạn 1 – Thiết kế ban đầu với thuộc tính đơn giản:**
```python
class DataQuota:
    def __init__(self, remaining_mb):
        self.remaining_mb = remaining_mb

# Call site (nơi sử dụng)
plan = DataQuota(500)
plan.remaining_mb -= 120
print(f"Dung lượng còn lại: {plan.remaining_mb} MB")
```

**Giai đoạn 2 – Nâng cấp bằng `@property` khi cần theo dõi tổng dung lượng và dung lượng đã dùng (không sửa Call Site):**
```python
class DataQuota:
    def __init__(self, total_mb):
        self.total_mb = total_mb
        self.used_mb = 0

    @property
    def remaining_mb(self):
        # Tính toán tức thời (on-the-fly calculation) thay vì lưu biến tĩnh
        return self.total_mb - self.used_mb

    @remaining_mb.setter
    def remaining_mb(self, value):
        if value < 0:
            raise ValueError("Dung lượng còn lại không thể âm")
        if value > self.total_mb:
            raise ValueError("Dung lượng còn lại vượt quá tổng gói cước")
        # Cập nhật ngược lại trạng thái nội bộ used_mb
        self.used_mb = self.total_mb - value

# Call site giữ nguyên hoàn toàn cú pháp như Giai đoạn 1!
plan = DataQuota(500)
plan.remaining_mb -= 120  # Tương đương: plan.remaining_mb = plan.remaining_mb - 120
print(f"Dung lượng còn lại: {plan.remaining_mb} MB")
print(f"Dung lượng đã dùng: {plan.used_mb} MB")
```

* **Giải thích từng phần:**
  1. Ở Giai đoạn 2, `remaining_mb` không còn là một biến lưu trực tiếp trong `self.__dict__` nữa mà được tính toán động qua công thức `self.total_mb - self.used_mb` mỗi khi được truy cập.
  2. Biểu thức `plan.remaining_mb -= 120` tại *call site* hoạt động trơn tru: đầu tiên Python gọi `@property` (getter) để lấy giá trị `500`, trừ đi `120` được `380`, sau đó tự động gọi `@remaining_mb.setter` với `value = 380` để cập nhật `self.used_mb = 120`.
* **Kết quả mong đợi:**
  ```text
  Dung lượng còn lại: 380 MB
  Dung lượng đã dùng: 120 MB
  ```

---

## 6. Các lỗi phổ biến và cách tránh

1. **Lạm dụng `@property` quá mức (Using `@property` too heavily)** *(Nguồn: Item 45 & Item 46)*:
   * *Lỗi:* Cố gắng nhồi nhét quá nhiều logic phức tạp vào `@property` để vá víu một thiết kế lớp đã lỗi thời, hoặc lặp lại cùng một cặp `@property` / `@setter` cho nhiều thuộc tính khác nhau.
   * *Cách tránh:* Coi `@property` là bước đệm chuyển tiếp giúp bạn có thêm thời gian cải thiện thiết kế. Nếu thấy `@property` ngày càng phình to và khó bảo trì, hãy mạnh dạn **tái cấu trúc (refactor)** lại lớp; nếu cần tái sử dụng logic kiểm tra cho nhiều thuộc tính, hãy chuyển sang dùng **Descriptor** *(Item 46, tr. 190–195)*.

2. **Quên định nghĩa `.setter` khi Call Site có phép gán giá trị** **\[Kiến thức bổ sung\]**:
   * *Lỗi:* Chỉ viết `@property` (getter) cho một thuộc tính trước đó vốn là thuộc tính thường có thể ghi (read/write). Khi *call site* thực hiện gán `obj.attr = new_val`, Python sẽ ném ra lỗi `AttributeError: can't set attribute` (hoặc `property 'attr' of '...' object has no setter` ở Python 3.11+).
   * *Cách tránh:* Kiểm tra toàn bộ hành vi đọc/ghi của thuộc tính cũ trước khi chuyển sang `@property`; cung cấp đầy đủ `@<attr>.setter` nếu thuộc tính đó được phép thay đổi từ bên ngoài.

3. **Tạo vòng lặp đệ quy vô hạn (`RecursionError`) bên trong getter/setter** **\[Kiến thức bổ sung\]**:
   * *Lỗi:* Viết `return self.remaining_mb` bên trong `@property def remaining_mb(self)` hoặc `self.remaining_mb = value` bên trong `@remaining_mb.setter`. Lệnh này sẽ gọi lại chính property đó liên tục cho đến khi tràn ngăn xếp.
   * *Cách tránh:* Luôn lưu trữ và thao tác trên một thuộc tính nội bộ khác tên (thường có tiền tố gạch dưới như `self._remaining_mb`) hoặc tính toán từ các thuộc tính độc lập khác (`self.total_mb`, `self.used_mb`).