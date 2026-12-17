# Bài tập ôn luyện 2 — ConfigManager

Xây dựng lớp chỉ cho phép đọc/ghi các khóa đã khai báo và lưu lịch sử thay đổi.
`config_manager.py` là lời giải tham khảo có ví dụ chạy; `test_config_manager.py`
kiểm tra các quy tắc bên dưới. Sử dụng Python 3.12 trở lên, thư viện chuẩn.

## Kiến thức ôn luyện

- [Tuesday — Khi nào dùng OOP](../tuesday/when_to_use_object_oriented_programming.md):
  đóng gói dữ liệu cấu hình cùng hành vi kiểm tra, cập nhật và ghi lịch sử.
- [Wednesday — Metaclasses and Attributes](../wednesday/metaclasses_and_attributes.md),
  Item 47: `__getattr__`, `__setattr__`; Item 44: property chỉ đọc.
- `__getattr__` xử lý thuộc tính chưa tìm thấy; `__setattr__` chặn mọi phép gán.
  Dùng `object.__setattr__()` trong `__init__` để khởi tạo nội bộ, tránh đệ quy.
- `@dataclass(frozen=True)` tạo bản ghi thay đổi bất biến; property `history`
  trả về tuple để người gọi không sửa danh sách lịch sử.

## Quy tắc bài tập

| Thành phần | Quy tắc |
| --- | --- |
| Khóa hợp lệ | Chính là các khóa trong mapping `defaults` khi khởi tạo. Không thêm/xóa khóa sau đó. |
| Tên khóa | Chuỗi có thể dùng làm tên thuộc tính, không là từ khóa Python, không bắt đầu bằng `_`, không trùng thành viên của `ConfigManager` như `history`, `as_dict`. |
| Giá trị | Chỉ nhận đúng các kiểu bất biến `str`, `int`, `float` hữu hạn, `bool`, `None`. Có thể đổi kiểu của giá trị. |
| Đọc/ghi | Hỗ trợ cả `config.theme` và `config["theme"]`, dùng chung logic validation và ghi lịch sử. |
| Khóa không được phép | Dạng thuộc tính báo `AttributeError`; dạng ngoặc vuông báo `KeyError`; khóa không phải chuỗi báo `TypeError`. |
| Lịch sử | Mỗi thay đổi lưu `key`, `old_value`, `new_value`, `changed_at` (UTC), theo thứ tự thực hiện. |
| Khi không ghi lịch sử | Khởi tạo, đọc, gán cùng giá trị và cùng kiểu, hoặc thao tác thất bại. Đổi `False` thành `0` vẫn là một thay đổi. |
| Bảo vệ trạng thái | `allowed_keys` và `history` chỉ đọc; `as_dict()` trả bản sao. Mỗi đối tượng có trạng thái riêng. |

Chỉ nhận giá trị bất biến để tránh sửa một list/dict bên ngoài làm cấu hình và
lịch sử thay đổi mà không đi qua setter. Các thuộc tính `_values`, `_history`
là chi tiết nội bộ theo quy ước Python; không truy cập trực tiếp từ mã sử dụng.
Lịch sử được lưu trong bộ nhớ trong vòng đời đối tượng.

## Ví dụ

```python
config = ConfigManager({"theme": "light", "debug": False, "timeout": 30})
config.theme = "dark"
config["timeout"] = 60
config.theme = "dark"  # Không ghi thêm lịch sử.

print(config.theme)        # dark
print(len(config.history)) # 2
print(config.history[0].old_value) # light
# config.port = 8080       # AttributeError: khóa chưa khai báo.
```

## Cách chạy

Từ thư mục gốc dự án trong PowerShell:

```powershell
python "Month1_OOP basic/Week2/revision_02_config_manager/config_manager.py"
python -m unittest discover -s "Month1_OOP basic/Week2/revision_02_config_manager" -v
```

## Gợi ý tự luyện trước khi xem lời giải

1. Tạo bản sao của `defaults`, kiểm tra khóa và lưu trạng thái nội bộ.
2. Viết `__getitem__` và `__setitem__` để chặn khóa lạ.
3. Cho `__getattr__` và `__setattr__` dùng lại logic đọc/ghi đó.
4. Thêm bản ghi thay đổi bất biến và property `history` chỉ đọc.
5. Chạy kiểm thử; giải thích vì sao trả thẳng dict hoặc list nội bộ sẽ phá vỡ
   yêu cầu chỉ cho thay đổi qua giao diện của lớp.
