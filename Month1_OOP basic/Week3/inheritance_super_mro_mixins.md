# Tuần 3 · Kế thừa, super(), MRO và Mixin

Vì sao cùng một dòng `super().run(trace)` trong lớp `Left` lúc thì gọi `Root.run()`, lúc lại gọi `Right.run()`? Hãy dự đoán trước khi chạy ví dụ ở mục 2. Để tìm đáp án, bạn cần biết **lớp thực tế của đối tượng** và **lớp chứa lời gọi `super()`**.

Các khối Python dưới đây chạy độc lập từ thư mục `Week3`. Nếu đang ở thư mục gốc dự án, mở PowerShell và chuyển thư mục bằng lệnh sau.

```powershell
Set-Location "Month1_OOP basic/Week3"
```

## 1. Quan hệ “is-a” và kế thừa đơn

Một `Manager` **là một** `Employee` nếu đoạn mã xử lý nhân viên vẫn hoạt động đúng khi nhận một quản lý. Trong [bài tính thưởng](tuesday/employee.py), mọi nhân viên đều nhận được yêu cầu `calculate_bonus(rate)` và trả về số tiền thưởng. Quản lý còn có phụ cấp.

```mermaid
classDiagram
    class Employee {
        +str name
        +float salary
        +calculate_bonus(bonus_rate)
    }
    class Manager {
        +str department
        +float management_allowance
        +calculate_bonus(bonus_rate)
    }
    Employee <|-- Manager
```

Đầu tam giác chỉ về lớp cơ sở. Thử dùng cả hai đối tượng trong cùng một vòng lặp.

```python
from tuesday.employee import Employee, Manager

lan = Employee("Lan", 20_000_000)
minh = Manager("Minh", 30_000_000, "Kỹ thuật", 5_000_000)

assert isinstance(minh, Employee)
for person in [lan, minh]:
    print(f"{person.name}: {person.calculate_bonus(0.1):,.0f} VND")
```

```text
Lan: 2,000,000 VND
Minh: 8,000,000 VND
```

`isinstance` xác nhận quan hệ kiểu. Vòng lặp minh họa **đa hình** vì cùng một lời gọi chọn cách tính của từng đối tượng. Hãy kiểm tra thêm ý nghĩa của kết quả. Nếu `Manager` trả về chuỗi mô tả thay cho số tiền, phép cộng tổng thưởng sẽ hỏng dù `isinstance` vẫn trả về `True`.

Trong `Manager`, hai lời gọi `super()` tái sử dụng hai phần khác nhau của `Employee`.

| Lời gọi bên trong `Manager` | Điều diễn ra với `minh` |
| --- | --- |
| `super().__init__(name, salary)` | `Employee.__init__` kiểm tra và lưu tên, lương trên chính đối tượng `minh`. Sau đó `Manager` lưu phòng ban và phụ cấp. |
| `super().calculate_bonus(bonus_rate)` | `Employee.calculate_bonus` trả về 3.000.000. `Manager` cộng 5.000.000 phụ cấp để được 8.000.000 VND. |

MRO của `Manager` là `Manager → Employee → object`. Trong hai phương thức trên, `super()` tìm tiếp sau `Manager`. Python tự truyền `self` cho phương thức tìm được.

## 2. Đa kế thừa và hai điểm bắt đầu tra cứu

Xét hình thoi trong [mro_examples.py](thursday/mro_examples.py). `Diamond` khai báo hai lớp cơ sở theo thứ tự `Diamond(Left, Right)`. Cả hai nhánh đều kế thừa `Root`.

```mermaid
classDiagram
    Root <|-- Left
    Root <|-- Right
    Left <|-- Diamond
    Right <|-- Diamond
```

Khi đọc một phương thức thông thường trong các ví dụ này, hãy xác định điểm bắt đầu tra cứu.

| Biểu thức trong `Left.run` | Python bắt đầu tìm ở đâu? |
| --- | --- |
| `self.run(trace)` | Từ đầu MRO của `type(self)`. Gọi lại cùng phương thức theo cách này có thể gây đệ quy vô hạn. |
| `super().run(trace)` | Ngay sau `Left` trong MRO của `type(self)`. Với phương thức này, cách viết tương đương là `super(Left, self).run(trace)`. |

Python bỏ qua lớp thiếu phương thức cần tìm và gọi bản cài đặt đầu tiên tìm thấy. **MRO cho biết thứ tự tìm kiếm.** Việc đi tiếp phụ thuộc vào mã của phương thức vừa được gọi.

```python
from thursday.mro_examples import Left, Diamond

for obj in (Left(), Diamond()):
    trace = []
    obj.run(trace)
    print(" -> ".join(cls.__name__ for cls in type(obj).__mro__))
    print(" -> ".join(trace))
```

```text
Left -> Root -> object
Left: enter -> Root -> Left: exit
Diamond -> Left -> Right -> Root -> object
Diamond: enter -> Left: enter -> Right: enter -> Root -> Right: exit -> Left: exit -> Diamond: exit
```

Với `Left()`, sau `Left` là `Root`. Với `Diamond()`, sau `Left` là `Right`. Đó là lý do cùng một dòng `super().run(trace)` chọn hai phương thức khác nhau. Trong cả hai lượt, `Root.run` kết thúc chuỗi. Các dòng sau `super()` chạy khi từng lời gọi trả về, nên các nhãn `exit` xuất hiện theo thứ tự ngược.

### Áp dụng cho khởi tạo hợp tác

Trong [cooperative_init.py](wednesday/cooperative_init.py), MRO là `Contact → Person → EmailMixin → object`. Mỗi lớp lấy tham số mang tên mình cần rồi chuyển phần còn lại qua `super().__init__(**kwargs)`.

| Lớp | Tham số lấy ra | Tham số chuyển tiếp |
| --- | --- | --- |
| `Contact` | `phone` | `name`, `email` |
| `Person` | `name` | `email` |
| `EmailMixin` | `email` | Không còn tham số |
| `object` | Không có | Kết thúc |

Trong [ví dụ hình thoi khi khởi tạo](wednesday/diamond_with_super.py), mỗi lớp gọi `super().__init__()` đúng một lần. Nhờ vậy tổ tiên chung `A` chỉ khởi tạo một lần. Nếu gọi thẳng cả hai lớp cha, hai nhánh có thể cùng khởi tạo lại `A` như trong [phiên bản gọi đích danh](wednesday/diamond_without_super.py).

## 3. Tính MRO bằng C3 Linearization

Gọi `L(X)` là danh sách các lớp theo thứ tự tra cứu của `X`. Với `class X(B1, B2)`, C3 hợp nhất MRO của hai lớp cơ sở và danh sách thứ tự khai báo.

```text
L(object) = [object]
L(X) = [X] + merge(L(B1), L(B2), [B1, B2])
```

Danh sách cuối giữ thứ tự ưu tiên cục bộ `B1` trước `B2`. Hai danh sách trước giữ thứ tự đã xác lập trong từng nhánh, tính chất này gọi là **tính đơn điệu** (monotonicity).

### Quy tắc chọn một lớp

1. Bỏ qua danh sách rỗng. Xét lần lượt phần tử **đầu** của từng danh sách từ trái sang phải.
2. Chọn ứng viên đầu tiên vắng mặt trong **phần đuôi của mọi danh sách**. Với `[Right, Root, object]`, đầu là `Right` và đuôi là `[Root, object]`.
3. Ghi ứng viên vào kết quả rồi xóa nó khỏi đầu của **tất cả** danh sách đang bắt đầu bằng nó. Quay lại bước 1.
4. Khi mọi danh sách đều rỗng, phép hợp nhất hoàn tất. Nếu vẫn còn phần tử mà mọi ứng viên đều bị loại, Python báo `TypeError` khi tạo lớp.

### Tính tay cho Diamond

```text
L(Left)    = [Left, Root, object]
L(Right)   = [Right, Root, object]
L(Diamond) = [Diamond] + merge(L(Left), L(Right), [Left, Right])
```

Bắt đầu với kết quả `[Diamond]`. Mỗi hàng dưới đây ghi trạng thái **trước khi chọn**.

| Bước | Nhánh trái | Nhánh phải | Thứ tự khai báo | Chọn và giải thích |
| --- | --- | --- | --- | --- |
| 1 | `[Left, Root, object]` | `[Right, Root, object]` | `[Left, Right]` | `Left` hợp lệ. Xóa ở cột trái và cột khai báo. |
| 2 | `[Root, object]` | `[Right, Root, object]` | `[Right]` | Hoãn `Root` vì còn ở đuôi nhánh phải. Chọn `Right`. |
| 3 | `[Root, object]` | `[Root, object]` | `[]` | Chọn `Root` một lần và xóa ở cả hai nhánh. |
| 4 | `[object]` | `[object]` | `[]` | Chọn `object`. Mọi danh sách đều rỗng. |

**Kết quả** là `Diamond → Left → Right → Root → object`. Bước 2 giải thích vì sao Python đi qua `Right` trước khi đến tổ tiên chung `Root`.

### Khi C3 không tìm được thứ tự hợp lệ

Trong [inconsistent_mro.py](thursday/inconsistent_mro.py), `Left(A, B)` yêu cầu `A` đứng trước `B`, còn `Right(B, A)` yêu cầu `B` đứng trước `A`. Khi tạo `Broken(Left, Right)`, sau khi chọn hai lớp cơ sở, phép hợp nhất còn lại như sau.

```text
[A, B, Root, object]
[B, A, Root, object]
```

`A` nằm trong đuôi dòng hai và `B` nằm trong đuôi dòng một. Cả hai đều bị loại. Đổi thứ tự khai báo thành `Broken(Right, Left)` vẫn giữ mâu thuẫn. Bản sửa `RightFixed(A, B)` thống nhất thứ tự hai nhánh ngay từ lúc định nghĩa lớp.

## 4. Tách tính năng dùng chung bằng Mixin

Trong [project thông báo](saturday/notification_project/notifications.py), cả ba kênh đều cần thử lại khi gặp lỗi tạm thời. Có thể tách phần này bằng cách đặt ba câu hỏi.

| Câu hỏi | Quyết định trong project |
| --- | --- |
| Mọi thông báo đều cần dữ liệu và hành vi gì? | `Notification(ABC)` lưu người nhận, lưu hàm gửi, kiểm tra nội dung rồi gọi `self._send_once(message)`. |
| Điều gì thay đổi theo kênh? | `EmailNotification`, `SMSNotification` và `PushNotification` cài đặt `_send_once()`, truyền tên kênh tương ứng cho hàm gửi. |
| Hành vi nào có thể dùng lại cho cả ba kênh? | `RetryMixin.send()` quản lý số lần thử và chuyển tiếp bằng `super().send(message)`. |

`EmailNotification` **là một** `Notification`. Nó **dùng** phương thức `demo.send` do [main.py](saturday/notification_project/main.py) truyền vào qua `deliver=demo.send`. `DemoDelivery` mô phỏng việc gửi và nằm ngoài MRO của `EmailNotification`.

### Từ lời gọi send() đến lần thử thứ hai

```mermaid
sequenceDiagram
    participant App as main
    participant R as RetryMixin
    participant N as Notification
    participant E as EmailNotification
    participant D as DemoDelivery
    App->>R: email.send(message)
    R->>N: super().send(message)
    N->>E: self._send_once(message)
    E->>D: self._deliver("Email", recipient, message)
    D-->>E: TemporaryDeliveryError
    E-->>N: Lỗi truyền ngược
    N-->>R: Lỗi truyền ngược
    R->>N: super().send(message)
    N->>E: self._send_once(message)
    E->>D: self._deliver("Email", recipient, message)
    D-->>E: Thành công
    E-->>N: Trả về
    N-->>R: Trả về
    R-->>App: Kết thúc
```

Ba cột `RetryMixin`, `Notification` và `EmailNotification` biểu diễn các phương thức chạy trên **cùng một đối tượng** `email`. MRO của đối tượng này là `EmailNotification → RetryMixin → Notification → ABC → object`.

- `super().send(message)` trong mixin bắt đầu sau `RetryMixin`, nên tìm thấy `Notification.send`.
- `self._send_once(message)` trong `Notification` tra cứu từ lớp thực tế, nên gọi `EmailNotification._send_once`.
- `self._deliver(...)` gọi phương thức `demo.send` đã lưu. Lúc này `self` bên trong `DemoDelivery.send` là đối tượng `demo`.

Trong bản mẫu, bộ đếm lỗi Email của `demo` giảm từ 1 xuống 0 ở lần đầu. Lần hai thành công và vòng lặp dừng. Giới hạn là **3 lần gửi, gồm lần đầu và tối đa 2 lần thử lại**. Nếu cả ba lần đều gặp `TemporaryDeliveryError`, mixin chuyển lỗi cuối về nơi gọi. `ValueError` do nội dung trống được chuyển về ngay.

### Thử lắp cùng một mixin vào kênh mới

Giả sử cần thêm kênh thông báo trên màn hình. Ví dụ sau dùng lại `RetryMixin` và chỉ viết phần chọn kênh. Hàm `deliver` ghi nhận từng lần được gọi để bạn kiểm tra kết quả.

```python
from saturday.notification_project.notifications import (
    Notification, RetryMixin, TemporaryDeliveryError,
)


class DesktopNotification(RetryMixin, Notification):
    def _send_once(self, message: str) -> None:
        self._deliver("Desktop", self.recipient, message)


calls = []


def deliver(channel: str, recipient: str, message: str) -> None:
    calls.append(channel)
    if len(calls) == 1:
        raise TemporaryDeliveryError("Thiết bị tạm mất kết nối")
    print(channel, recipient, message)


notice = DesktopNotification("Lan", deliver=deliver)
notice.send("Họp lúc 9 giờ")
assert calls == ["Desktop", "Desktop"]
```

Nếu đảo thành `DesktopNotification(Notification, RetryMixin)`, Python tìm thấy `Notification.send` trước. Phương thức này gọi thẳng `self._send_once()` nên lỗi đầu tiên truyền ra ngoài. Khi thiết kế mixin, hãy ghi rõ phương thức nó cần ở phần sau của MRO, chữ ký tương thích và điều kiện chuyển tiếp. Với `RetryMixin`, phương thức cần có là `send(message)`. Với [ReportMixin](saturday/hr_system.py), hành vi mới là `export_report(output)` và dữ liệu cần có là `_employees`.

## 5. Tự kiểm tra

- [ ] Giải thích vì sao `Manager` dùng được trong vòng lặp xử lý `Employee` và vì sao có thể truyền `demo.send` vào một thông báo.
- [ ] Dự đoán đích đến của `super().run(trace)` trong `Left` khi đổi `Diamond(Left, Right)` thành `Diamond(Right, Left)`.
- [ ] Tính MRO của `Nested(BranchLeft, BranchRight)` trong [bài thứ Năm](thursday/mro_examples.py). Vì sao `BranchRight` phải đứng trước `Right`?
- [ ] Dự đoán số lần gọi hàm gửi khi nội dung rỗng, khi gặp một lỗi tạm thời rồi thành công và khi luôn gặp lỗi tạm thời.

### Đáp án đối chiếu

1. `Manager` giữ giao diện và ý nghĩa của phép tính thưởng. `demo.send` là phương thức có thể gọi với ba đối số mà thông báo cần.
2. MRO mới là `Diamond → Right → Left → Root → object`. Bên trong `Left`, `super().run(trace)` sẽ gọi `Root.run`.
3. `Nested → BranchLeft → Left → BranchRight → Right → Third → Root → object`. Khi xét `Right`, nó vẫn ở phần đuôi của `L(BranchRight)`.
4. Lần lượt là **0, 2, 3**. Trường hợp đầu bị chặn khi kiểm tra nội dung. Trường hợp cuối chuyển lỗi về nơi gọi.

Chạy các lệnh sau từ `Week3` để đối chiếu với mã nguồn.

```powershell
python -X utf8 thursday/mro_examples.py
python -X utf8 thursday/inconsistent_mro.py
python -X utf8 saturday/notification_project/main.py
```

Đọc thêm trong [When Objects Are Alike](when_objects_are_alike.md) về đa hình và [Inheritance for Better or for Worse](thursday/inheritance_for_better_or_for_worse_mro.md) về C3, phương thức hợp tác và các trường hợp ngắt chuỗi `super()`.
