# Bài ôn luyện 1. Quản lý bất động sản

Chạy [real_estate.py](real_estate.py) từ thư mục gốc của roadmap bằng Python 3.10 trở lên.

```powershell
python -X utf8 "Month1_OOP basic/Week3/project/estate/real_estate.py"
```

Trong ví dụ, Lan thuê nhà N01 với giá 12 triệu đồng/tháng trong 6 tháng, tổng cộng 72 triệu đồng. Minh mua căn hộ CH01 với giá 2,5 tỷ đồng. Khi hợp đồng của Lan kết thúc, chỉ N01 trở lại danh sách còn trống.

## Sơ đồ luồng hoạt động

### Luồng chạy chương trình

![Luồng chạy main và các nhánh lỗi](.archify/workflow-estate-20261228-090408/estate-workflow.svg)

`main()` tạo và đăng ký N01, CH01; in danh sách còn trống; cho Lan thuê N01; bán CH01 cho Minh; kết thúc hợp đồng thuê N01; rồi in danh sách còn trống và MRO. Cuối luồng, chỉ N01 còn trống. Các nhánh lỗi thể hiện điều kiện từ chối của từng phương thức; dữ liệu mẫu đi theo luồng thành công. Nếu gặp `ValueError`, `main()` dừng vì không bắt ngoại lệ.

[Mở sơ đồ tương tác: luồng chương trình](.archify/workflow-estate-20261228-090408/estate-workflow.html).

### Kiểm tra và ghi giao dịch

![Luồng kiểm tra cho thuê, bán và ghi nhận giao dịch](.archify/workflow-estate-20261228-090408/transaction-workflow.svg)

`rent()` và `sell()` là hai lời gọi độc lập. Mỗi lời gọi kiểm tra dữ liệu, tạo `Lease` hoặc `Sale`, rồi gọi `_record()` để kiểm tra tài sản còn trống trước khi ghi. Dữ liệu không hợp lệ hoặc tài sản đang có giao dịch đều bị từ chối và giữ nguyên giao dịch hiện tại.

`end_lease()` chỉ đặt giao dịch về `None` khi đang có `Lease`; chương trình không tự kết thúc hợp đồng theo thời gian. Tài sản đã bán vẫn nằm trong registry nhưng không xuất hiện trong `available()`.

[Mở sơ đồ tương tác: kiểm tra giao dịch](.archify/workflow-estate-20261228-090408/transaction-workflow.html). Nội dung sơ đồ bằng tiếng Việt; các nút điều khiển cố định của trình xem dùng tiếng Anh. Bản JSON nguồn và các kết quả kiểm tra được lưu cùng thư mục với HTML/SVG.

## Kế thừa và Mixin

`House` và `Apartment` đều là `Property`. Vì vậy, `PropertyRegistry` có thể lưu cả hai và vòng lặp trong `main()` chỉ cần gọi `item.describe()`. Mỗi lớp dùng `super().describe()` để lấy phần mô tả chung, sau đó thêm số tầng của nhà (`floors`) hoặc tầng của căn hộ (`floor`).

Hai lớp cùng ghép `RentalMixin` để cho thuê và `SaleMixin` để bán. Thứ tự khai báo các lớp cơ sở quyết định thứ tự tìm phương thức (MRO).

```text
House     → RentalMixin → SaleMixin → Property → object
Apartment → RentalMixin → SaleMixin → Property → object
```

Khi `House` gọi `super().__init__()`, Python bỏ qua hai mixin vì chúng không định nghĩa `__init__` riêng. `Property.__init__()` nhận mã, địa chỉ và diện tích. Hai mixin đều gọi `self._record(...)` để `Property` kiểm tra tài sản còn trống trước khi ghi nhận giao dịch.

## Theo dấu `super().status`

Với `house.status`, Python bắt đầu tra cứu từ `House`. Khi `RentalMixin` gọi `super().status`, Python tiếp tục tìm sau `RentalMixin` trên chính đối tượng `house`. Vì `status` là một `@property`, ta đọc giá trị bằng cú pháp thuộc tính.

| Giao dịch | Các lớp thực sự xử lý `status` | Kết quả |
| --- | --- | --- |
| Chưa có | `RentalMixin → SaleMixin → Property` | Còn trống |
| `Lease` | `RentalMixin` | Đang cho thuê |
| `Sale` | `RentalMixin → SaleMixin` | Đã bán |

Ví dụ, khi bán căn hộ, `RentalMixin` gặp `Sale` nên chuyển tiếp. `SaleMixin` nhận ra giao dịch bán và trả về kết quả ngay. Cùng một MRO có thể dẫn đến các chuỗi lời gọi khác nhau tùy giao dịch.

Trong [bài kiểm thử](test_real_estate.py), `SaleFirst(SaleMixin, RentalMixin, Property)` đảo thứ tự hai mixin. Lúc này, `super().status` trong `RentalMixin` đi thẳng đến `Property`. Từng mixin vẫn dùng được riêng với `Property` vì mỗi mixin chỉ xử lý loại giao dịch của mình. Xem thêm [ghi chú về C3 và super()](../../inheritance_super_mro_mixins.md).

## Trạng thái giao dịch

```mermaid
stateDiagram-v2
    state "Còn trống" as Available
    state "Đang cho thuê" as Rented
    state "Đã bán" as Sold
    [*] --> Available
    Available --> Rented: rent()
    Rented --> Available: end_lease()
    Available --> Sold: sell()
    Sold --> [*]
```

`Property.transaction` chứa `None`, hợp đồng thuê `Lease` hoặc giao dịch bán `Sale`. Cả `_record()` và `PropertyRegistry.available()` dùng `is_available` để kiểm tra tài sản còn trống. Theo quy ước của bài tập, người quản lý gọi `end_lease()` để kết thúc hợp đồng trước khi cho thuê tiếp hoặc bán. Tài sản đã bán vẫn tra cứu được theo mã.

`PropertyRegistry` lưu dữ liệu trong bộ nhớ của mỗi lần chạy. `add()` từ chối mã trùng, `find()` trả về tài sản theo mã hoặc `None`, còn `available()` lọc các tài sản đang trống.

Chạy kiểm thử từ thư mục gốc để kiểm tra thứ tự mixin và các giao dịch bị từ chối.

```powershell
python -X utf8 -m unittest discover -s "Month1_OOP basic/Week3/project/estate" -v
```
