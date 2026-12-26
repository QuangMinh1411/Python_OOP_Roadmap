# Bài 1. Kết hợp JsonSerializableMixin và TimestampMixin

`User` và `Order` dùng chung hai mixin trong [serialization_mixins.py](serialization_mixins.py). Mỗi lớp định nghĩa `to_dict()` để chọn các trường của mình. `JsonSerializableMixin.to_json()` gọi `self.to_dict()` và mã hóa kết quả bằng `json.dumps()`, giữ nguyên ký tự tiếng Việt.

`TimestampMixin` gán `created_at` và `updated_at` cùng một giá trị UTC khi tạo đối tượng. Sau khi đổi dữ liệu, gọi `touch()` để cập nhật `updated_at`. Khi xuất JSON, `_timestamp_fields()` chuyển hai giá trị `datetime` thành chuỗi ISO 8601 có múi giờ `+00:00`.

Hai lớp có cùng thứ tự mixin trong MRO.

```text
User  -> JsonSerializableMixin -> TimestampMixin -> object
Order -> JsonSerializableMixin -> TimestampMixin -> object
```

`super().__init__()` trong `User` và `Order` tìm được `TimestampMixin.__init__()` vì `JsonSerializableMixin` không định nghĩa `__init__` riêng. `TimestampMixin.__init__()` gọi tiếp `object.__init__()` qua `super()`. Khi gọi `to_json()`, Python tìm phương thức ở `JsonSerializableMixin`, rồi `self.to_dict()` chọn bản cài đặt của lớp thực tế.

Chạy từ thư mục gốc để in JSON của `User`, JSON của `Order` trước và sau khi thanh toán, và MRO của cả hai lớp.

```powershell
python -X utf8 "Month1_OOP basic/Week3/friday/serialization_mixins.py"
```

Hai dòng JSON của `Order` giữ nguyên `created_at`. Sau khi gọi `touch()`, `updated_at` ghi thời điểm cập nhật và `status` chuyển từ `pending` sang `paid`.

Xem lại [Mixin và MRO](../thursday/inheritance_for_better_or_for_worse_mro.md) và [When Objects Are Alike](../when_objects_are_alike.md) để đối chiếu cách `super()` tìm phương thức theo MRO.

## Bài 2. Dùng chung LoggerMixin và ComparableMixin

`Parcel` (kiện hàng) và `Video` là hai lớp độc lập cùng dùng `LoggerMixin` và `ComparableMixin`. [Xem mã nguồn](behavior_mixins.py)

`LoggerMixin.log()` dùng module `logging` và đặt tên logger theo module và lớp thực tế. Vì vậy, cùng một lời gọi `log()` sẽ hiện tên `Parcel` hoặc `Video` tùy đối tượng. Phần chạy minh họa cấu hình mức `INFO` trong `main()`.

`ComparableMixin` triển khai `==` và `<` qua `_comparison_key()`. `@total_ordering` cung cấp thêm `<=`, `>` và `>=`; Python dùng `==` để xác định `!=`.

| Lớp | Khóa so sánh | Thứ tự khi dùng `sorted()` |
| --- | --- | --- |
| `Parcel` | `weight_grams` | Nhẹ nhất trước |
| `Video` | `duration_seconds` | Ngắn nhất trước |

Hai đối tượng cùng lớp có khóa bằng nhau thì `==` trả về `True`. Ví dụ, hai kiện hàng có cùng cân nặng bằng nhau theo tiêu chí của bài tập dù mã vận đơn khác nhau. Khi gặp đối tượng khác lớp, `__eq__()` và `__lt__()` trả về `NotImplemented` để Python áp dụng quy tắc so sánh giữa hai kiểu. Trong ví dụ này, `parcel == video` trả về `False` và `parcel < video` gây `TypeError`.

Chạy từ thư mục gốc để xem log của hai lớp và kết quả sắp xếp từng nhóm.

```powershell
python "Month1_OOP basic/Week3/friday/behavior_mixins.py"
```
