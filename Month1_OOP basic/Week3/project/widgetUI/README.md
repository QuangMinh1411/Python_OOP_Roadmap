# Bài ôn luyện 2. Widget UI

Nhấn nút **Phóng to** để tăng kích thước cửa sổ **Soạn thảo**. Dự án mô phỏng thao tác này trên terminal bằng Python và thư viện chuẩn. Mỗi lần gọi `render()` trả về một chuỗi mô tả trạng thái hiện tại.

Chạy [widget_ui.py](widget_ui.py) từ thư mục gốc của roadmap với Python 3.10 trở lên.

```powershell
python -X utf8 "Month1_OOP basic/Week3/project/widgetUI/widget_ui.py"
```

## Workflow · Từ cú nhấn đến thay đổi kích thước

1. `main()` tạo `Window("Soạn thảo")` với kích thước mặc định 800 × 600 px.
2. `main()` tạo `Button("Phóng to", on_click=enlarge)`. Nút giữ tham chiếu đến hàm `enlarge`. Hàm này chỉ chạy khi nút nhận một cú nhấn hợp lệ.
3. Gọi `disable()` rồi `click()`. Nút bỏ qua cú nhấn, trả về `False` và cửa sổ giữ nguyên kích thước.
4. Gọi `enable()` rồi `click()`. Hàm `enlarge()` gọi `window.resize(...)` để tăng chiều rộng 200 px và chiều cao 100 px. Nút trả về `True` sau khi hàm chạy xong.

Ba dòng đầu của demo cho thấy kết quả từng bước.

```text
Ban đầu: Window [Soạn thảo] 800 × 600 px
Button [Phóng to] (tắt) → click: False → Window [Soạn thảo] 800 × 600 px
Button [Phóng to] (bật) → click: True → Window [Soạn thảo] 1000 × 700 px
```

Mức tăng 200 × 100 px do hàm `enlarge()` quyết định. Để tạo nút **Thu nhỏ**, bạn có thể truyền một hàm khác vào `on_click` và giữ nguyên lớp `Button`.

## Đặc tả (specs)

| Lớp | Giao diện | Trách nhiệm |
| --- | --- | --- |
| `Widget` | `Widget(name)`, `render() -> str` | Lưu tên và tạo phần mô tả chung theo lớp thực tế của đối tượng. |
| `ClickableMixin` | `enable()`, `disable()`, `click() -> bool` | Quản lý trạng thái nhận click, gọi `on_click` và thêm trạng thái vào kết quả `render()`. |
| `ResizableMixin` | `width`, `height`, `resize(width, height)` | Kiểm tra, lưu kích thước và thêm số đo vào kết quả `render()`. |
| `Button` | `Button(label, *, on_click)` | Ghép `ClickableMixin` với `Widget`, dùng nhãn nút làm `name`. |
| `Window` | `Window(title, *, width=800, height=600)` | Ghép `ResizableMixin` với `Widget`, dùng tiêu đề làm `name`. |

Các tham số sau dấu `*` phải được truyền bằng tên, chẳng hạn `Window("Ảnh", width=640, height=480)`.

## Quy tắc nghiệp vụ (business rules)

| Tình huống | Kết quả bắt buộc |
| --- | --- |
| Khởi tạo widget | Tên phải là chuỗi còn nội dung sau khi bỏ khoảng trắng hai đầu. Tên không hợp lệ gây `ValueError`. |
| Tạo nút | Nút mặc định bật. `on_click` phải gọi được mà không cần đối số. Nếu giá trị không phải callable, hàm khởi tạo báo `TypeError`. |
| Nhấn nút đang bật | Gọi `on_click()` đúng một lần. Nếu hàm phát sinh lỗi, `click()` chuyển lỗi về nơi gọi. |
| Nhấn nút đang tắt | Trả về `False` và bỏ qua `on_click()` cho đến khi gọi `enable()`. |
| Tạo hoặc đổi kích thước cửa sổ | Cả hai chiều phải là số nguyên dương theo pixel. Giá trị `bool`, số thực, chuỗi, số 0 và số âm đều gây `ValueError`. |
| Một chiều mới không hợp lệ | Giữ nguyên **cả hai chiều**. Ví dụ, `resize(900, 0)` trên cửa sổ 640 × 480 px vẫn để lại kích thước 640 × 480 px. |

## Theo dấu `super()` và MRO

Hai dòng cuối của demo in thứ tự tra cứu phương thức.

```text
MRO: Button → ClickableMixin → Widget → object
MRO: Window → ResizableMixin → Widget → object
```

Khi tạo nút, `Button.__init__` chuyển `name` và `on_click` cho `ClickableMixin.__init__`. Mixin lấy `on_click` rồi chuyển `name` qua `super().__init__(**kwargs)` đến `Widget`. Khi gọi `button.render()`, mixin lấy chuỗi từ `super().render()` rồi nối thêm trạng thái.

Trong [bài kiểm thử](test_widget_ui.py), hai lớp thử nghiệm cùng ghép cả hai mixin. Hãy dự đoán lớp mà `super().render()` trong `ClickableMixin` sẽ tìm thấy ở mỗi hàng.

| Khai báo lớp | Đích của lời gọi | Kết quả `render()` |
| --- | --- | --- |
| `Panel(ClickableMixin, ResizableMixin, Widget)` | `ResizableMixin.render` | `Panel [Ảnh] 300 × 200 px (bật)` |
| `OtherPanel(ResizableMixin, ClickableMixin, Widget)` | `Widget.render` | `OtherPanel [Ảnh] (bật) 300 × 200 px` |

Mixin đứng đầu được gọi trước nhưng nối phần mô tả của mình sau khi `super().render()` trả về. Vì vậy, đổi thứ tự mixin sẽ đổi vị trí hai phần mô tả. Cả hai đối tượng vẫn nhận được `click()` và `resize()`. Xem thêm [bài học về kế thừa, super(), MRO và mixin](../../inheritance_super_mro_mixins.md).

## Chạy kiểm thử

Từ thư mục gốc, chạy lệnh sau để kiểm tra tên hiển thị, luồng click, lỗi từ hàm xử lý, kích thước không hợp lệ và thứ tự mixin.

```powershell
python -X utf8 -m unittest discover -s "Month1_OOP basic/Week3/project/widgetUI" -v
```
