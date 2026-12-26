# Bài 1. Quản lý nhân sự và xuất báo cáo tháng

Chạy [hr_system.py](hr_system.py) từ thư mục gốc để xem bảng thu nhập mẫu, tổng thu nhập và MRO của `HRSystem`.

```powershell
python -X utf8 "Month1_OOP basic/Week3/saturday/hr_system.py"
```

Thêm `--csv` để lưu bảng vào tệp. Lệnh sau tạo hoặc ghi đè `nhan_su.csv` trong thư mục hiện tại. Tổng thu nhập và MRO vẫn hiện trên màn hình.

```powershell
python -X utf8 "Month1_OOP basic/Week3/saturday/hr_system.py" --csv nhan_su.csv
```

## Cách tính thu nhập

Mỗi lớp con gọi `super().__init__()` để khởi tạo mã và họ tên, rồi cài đặt `calculate_salary()` theo công thức riêng. Ví dụ này dùng số nguyên không âm cho tiền VND và số giờ làm trong tháng.

| Lớp | Cách tính | Thu nhập mẫu (VND) |
| --- | --- | ---: |
| `FullTimeEmployee` | Lương tháng cố định | 20.000.000 |
| `PartTimeEmployee` | 80.000 VND/giờ × 60 giờ | 4.800.000 |
| `Intern` | Trợ cấp tháng | 3.000.000 |
| **Tổng** | | **27.800.000** |

Cả `total_payroll()` và `export_report()` đều gọi `person.calculate_salary()`. Python chọn phương thức theo lớp thực tế của từng nhân viên. Đây là ví dụ về [đa hình](../when_objects_are_alike.md).

## Mixin và thứ tự tìm phương thức

```text
HRSystem -> ReportMixin -> EmployeeRegistry -> object
```

Khi tạo `HRSystem()`, Python tìm thấy `__init__()` ở `EmployeeRegistry`. Mỗi hệ thống có một từ điển nhân viên riêng trong bộ nhớ. `add()` từ chối mã trùng. Khi mã không tồn tại, `find()` trả về `None` và `remove()` phát sinh `KeyError`.

Khi gọi `hr.export_report(output)`, Python tìm thấy phương thức ở `ReportMixin`. Dòng `_employees: dict[str, Employee]` trong mixin chỉ mô tả kiểu dữ liệu mà lớp chủ cần cung cấp. Mixin đọc chính từ điển do `EmployeeRegistry` tạo và ghi mỗi nhân viên thành một dòng CSV.

**Thử thay đổi dữ liệu** bằng cách thêm `hr.remove("NV02")` ngay trước `if args.csv:` trong `main()`. Khi chạy lại, báo cáo còn hai nhân viên và tổng thu nhập giảm xuống 23.000.000 VND.

Xem thêm [ghi chú về Mixin và MRO](../thursday/inheritance_for_better_or_for_worse_mro.md).

## Kiểm thử

Chạy [các kiểm thử](test_hr_system.py) bằng thư viện chuẩn Python.

```powershell
python -X utf8 -m unittest discover -s "Month1_OOP basic/Week3/saturday" -v
```
