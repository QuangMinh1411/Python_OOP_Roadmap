# Bài thực hành Tuesday: Ghi đè phương thức và super()

Áp dụng kế thừa, ghi đè phương thức và `super()` từ [When Objects Are Alike](../when_objects_are_alike.md).

## Bài 1: Employee và Manager

- `Employee(name, salary)` lưu tên, lương và tính thưởng bằng `salary * bonus_rate` (mặc định 10%).
- `Manager(Employee)` kế thừa tên, lương; bổ sung `department` và `management_allowance`.
- `Manager.__init__()` gọi `super().__init__(name, salary)` để tái sử dụng phần khởi tạo chung.
- `Manager.calculate_bonus()` ghi đè phương thức của lớp cha, giữ cùng tham số và giá trị trả về.

```python
def calculate_bonus(self, bonus_rate: float = 0.1) -> float:
    return super().calculate_bonus(bonus_rate) + self.management_allowance
```

`super().calculate_bonus(bonus_rate)` gọi cách tính thưởng của `Employee` trên chính đối tượng quản lý. Chuyển tiếp `bonus_rate` giúp tỷ lệ do người gọi cung cấp được dùng đúng. Phụ cấp là số tiền cố định, được cộng một lần vào kết quả trả về; tính thưởng không thay đổi lương hay phụ cấp.

| Đối tượng trong ví dụ | Lương | Thưởng cơ bản 10% | Phụ cấp quản lý | Tổng thưởng |
| --- | ---: | ---: | ---: | ---: |
| Nhân viên Lan | 20.000.000 | 2.000.000 | — | 2.000.000 |
| Quản lý Minh | 30.000.000 | 3.000.000 | 5.000.000 | 8.000.000 |

Ví dụ dùng VND cho cả lương, phụ cấp và tiền thưởng. Tỷ lệ thưởng nằm trong khoảng `0` đến `1`; lương và phụ cấp không âm. Với tỷ lệ `0`, quản lý vẫn nhận khoản phụ cấp cố định.

Trong `main()`, danh sách `list[Employee]` chứa cả nhân viên và quản lý. Vòng lặp gọi `calculate_bonus()` trên từng đối tượng để minh họa đa hình.

Chạy từ thư mục gốc dự án:

```powershell
python "Month1_OOP basic/Week3/tuesday/employee.py"
```

## Bài 2: LoggingDict kế thừa dict

Trong [logging_dict.py](logging_dict.py), `LoggingDict` ghi đè `__setitem__()`, phương thức được gọi khi thực hiện `data[key] = value`.

1. Kiểm tra khóa đã tồn tại và lưu giá trị cũ.
2. Gọi `super().__setitem__(key, value)` để thêm hoặc cập nhật phần tử.
3. Sau khi gán thành công, ghi log mức `INFO`: `THÊM` với khóa mới, `SỬA` với khóa đã có (kèm giá trị cũ và mới).

Ngay cả khi giá trị cũ là `None`, `0` hoặc bằng giá trị mới, gán vào khóa đã tồn tại vẫn được ghi là `SỬA`. Nếu phép gán thất bại, không ghi log thành công.

```python
import logging
from logging_dict import LoggingDict

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
data = LoggingDict()
data["score"] = 8
data["score"] = 9
# INFO: THÊM key='score': 8
# INFO: SỬA key='score': 8 -> 9
```

Lớp vẫn kế thừa cách đọc phần tử, duyệt khóa, lấy độ dài và các thao tác khác của `dict`. Bài này ghi log các phép gán qua `__setitem__`; khởi tạo từ dữ liệu có sẵn, `update()`, `setdefault()` và `|=` của `dict` không tự gọi phương thức ghi đè này. Khi dùng module trong chương trình khác, cấu hình logging ở chương trình gọi để hiển thị log mức `INFO`.

Chạy ví dụ từ thư mục gốc dự án:

```powershell
python "Month1_OOP basic/Week3/tuesday/logging_dict.py"
```
