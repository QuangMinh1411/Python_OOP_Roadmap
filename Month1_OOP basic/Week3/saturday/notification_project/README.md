# Bài 2. Hệ thống thông báo với RetryMixin

Mở thư mục này như một project Python riêng. Từ thư mục project, chạy lệnh dưới đây bằng Python 3.10 trở lên. Ví dụ mô phỏng việc gửi qua cả ba kênh bằng dữ liệu mẫu.

```powershell
python -X utf8 main.py
```

## Cây kế thừa

```mermaid
classDiagram
    class Notification {
        +send(message)
        _send_once(message)*
    }
    class RetryMixin {
        +send(message)
    }
    Notification <|-- EmailNotification
    Notification <|-- SMSNotification
    Notification <|-- PushNotification
    RetryMixin <|-- EmailNotification
    RetryMixin <|-- SMSNotification
    RetryMixin <|-- PushNotification
```

Lớp cơ sở `Notification` kiểm tra nội dung trong `send()`. Ba lớp con ghi đè `_send_once()` để chọn kênh Email, SMS hoặc Push. Vòng lặp trong `main.py` gọi cùng một phương thức `send()` trên cả ba đối tượng. Xem [notifications.py](notifications.py) và [main.py](main.py).

## MRO và cách thử lại

```text
EmailNotification -> RetryMixin -> Notification -> ABC -> object
```

`EmailNotification(RetryMixin, Notification)` đặt mixin trước lớp cơ sở. Khi gọi `email.send(message)`, Python tìm thấy `RetryMixin.send()` trước. Mỗi lần thử, `super().send(message)` gọi `Notification.send()`. Lớp này gọi `self._send_once(message)`, nên Python chọn phương thức của `EmailNotification`. SMS và Push cũng đi theo thứ tự tương ứng.

Mỗi thông báo được gửi tối đa 3 lần, gồm lần gửi đầu tiên và tối đa 2 lần thử lại. Mixin chỉ thử lại khi gặp `TemporaryDeliveryError`. Nếu đã hết lượt, lỗi cuối cùng được đưa về nơi gọi. Lỗi khác như `ValueError` do nội dung trống được đưa về ngay.

Trong bản chạy mẫu, Email gặp lỗi ở lần đầu rồi thành công ở lần thứ hai. SMS và Push thành công ở lần đầu. Đổi `_email_failures_remaining` thành `3` trong `main.py` để quan sát lỗi được đưa về sau khi hết lượt.
