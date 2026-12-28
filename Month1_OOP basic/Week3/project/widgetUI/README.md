# Bài ôn luyện 2. Widget UI

Nhấn nút **Phóng to** để tăng kích thước cửa sổ **Soạn thảo**. Dự án mô phỏng thao tác này trên terminal bằng Python và thư viện chuẩn. Mỗi lần gọi `render()` trả về một chuỗi mô tả trạng thái hiện tại.

Chạy [widget_ui.py](widget_ui.py) từ thư mục gốc của roadmap với Python 3.10 trở lên.

```powershell
python -X utf8 "Month1_OOP basic/Week3/project/widgetUI/widget_ui.py"
```

## Sơ đồ hoạt động · Từ cú nhấn đến thay đổi kích thước

![Nút tắt trả về False. Nút bật gọi enlarge để đổi kích thước. Nếu một chiều sai, resize báo ValueError và giữ nguyên cả hai chiều.](docs/workflow.svg)

[Mở sơ đồ tương tác](docs/workflow.html) · [Nguồn Archify](docs/workflow.json)

Đọc từ **Nhấn Phóng to** để theo dõi một lần gọi `click()`. Nhánh **Thử resize(900, 0)** là [kiểm thử riêng](test_widget_ui.py#L45-L53) trên cửa sổ 640 × 480 px. Chiều cao bằng 0 nên chiều rộng cũng giữ nguyên ở 640 px.

### Hai lần nhấn trong demo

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

![Button kế thừa ClickableMixin và Widget. Window kế thừa ResizableMixin và Widget.](docs/classes.svg)

[Mở sơ đồ lớp tương tác](docs/classes.html) · [Nguồn Archify](docs/classes.json)

Mũi tên tam giác trỏ từ lớp con đến lớp cha. `+` chỉ thành viên công khai, `#` chỉ thuộc tính dùng nội bộ theo quy ước dấu gạch dưới của Python. Sơ đồ tập trung vào các thành viên dùng trong demo.

| Lớp | Giao diện | Trách nhiệm |
| --- | --- | --- |
| [`Widget`](widget_ui.py#L6-L16) | `Widget(name: str)`, `render() -> str` | Lưu tên đã bỏ khoảng trắng hai đầu. Trả về tên lớp thực tế kèm tên widget, ví dụ `Widget [Gốc]`. |
| [`ClickableMixin`](widget_ui.py#L19-L43) | `enable() -> None`, `disable() -> None`, `click() -> bool` | Bật hoặc tắt nút, xử lý cú nhấn. `render()` nối thêm `(bật)` hoặc `(tắt)`. |
| [`ResizableMixin`](widget_ui.py#L46-L68) | `width: int`, `height: int`, `resize(width: int, height: int) -> None` | Cung cấp hai thuộc tính chỉ đọc. Dùng `resize()` để đổi kích thước. `render()` nối thêm số đo theo pixel. |
| [`Button`](widget_ui.py#L71-L73) | `Button(label, *, on_click)` | Dùng nhãn nút làm `name` và đăng ký hàm xử lý cú nhấn. |
| [`Window`](widget_ui.py#L76-L78) | `Window(title, *, width=800, height=600)` | Dùng tiêu đề làm `name`. Khi khởi tạo, `ResizableMixin` gọi `resize()` để kiểm tra kích thước ban đầu. |

Các tham số sau dấu `*` phải được truyền bằng tên, chẳng hạn `Window("Ảnh", width=640, height=480)`.

## Quy tắc nghiệp vụ (business rules)

| Mã | Tình huống | Kết quả bắt buộc |
| --- | --- | --- |
| [BR-01](widget_ui.py#L9-L13) | Đặt tên, nhãn hoặc tiêu đề | Giá trị phải là chuỗi còn nội dung sau `strip()`. Nếu sai, hàm khởi tạo báo `ValueError`. |
| [BR-02](widget_ui.py#L22-L27) | Đăng ký `on_click` | Khi tạo nút, Python kiểm tra `callable(on_click)`. Giá trị như `None` gây `TypeError` ngay. Hàm yêu cầu đối số bắt buộc chỉ gây `TypeError` khi nút đang bật gọi hàm đó. |
| [BR-03](widget_ui.py#L26-L33) | Bật và tắt nút | Nút mới mặc định bật. `disable()` tắt nút cho đến khi gọi `enable()`. |
| [BR-04](widget_ui.py#L35-L37) | Nhấn nút đang tắt | `click()` trả về `False`, bỏ qua hàm xử lý. Trong demo, cửa sổ giữ nguyên kích thước. |
| [BR-05](widget_ui.py#L35-L39) | Nhấn nút đang bật | Gọi `on_click()` đúng một lần, không truyền đối số. Nếu hàm hoàn tất bình thường, `click()` trả về `True` bất kể giá trị hàm trả về. |
| [BR-06](widget_ui.py#L35-L39) | Hàm xử lý phát sinh ngoại lệ | Ngoại lệ truyền đến nơi gọi `click()`. Ví dụ, [lỗi lưu tệp](test_widget_ui.py#L38-L43) vẫn là `OSError`. |
| [BR-07](widget_ui.py#L61-L65) | Tạo hoặc đổi kích thước cửa sổ | Cả hai chiều phải có đúng kiểu `int` và lớn hơn 0. `True`, `1.5`, `"500"`, `0` và `-1` đều gây `ValueError`. |
| [BR-08](widget_ui.py#L61-L65) | Đổi kích thước khi một chiều sai | `resize()` chỉ ghi sau khi cả hai chiều hợp lệ. Nếu một chiều sai, **cả hai chiều cũ đều được giữ nguyên**. |
| [BR-09](widget_ui.py#L81-L87) | Phóng to trong demo | Mỗi lần chạy `enlarge()`, chiều rộng tăng 200 px và chiều cao tăng 100 px so với kích thước hiện tại. |

## Sơ đồ tuần tự · Theo dấu `super()` và MRO

Đọc từ trên xuống. Mũi tên liền chỉ lời gọi, mũi tên nét đứt chỉ lúc trả về. Mỗi cột lớp cho biết **phương thức đang chạy được định nghĩa ở đâu**. Trong một chuỗi gọi `super()`, các lớp cùng làm việc trên một đối tượng `self`.

### 1. Khởi tạo Window và Button

MRO là thứ tự Python dùng để tìm phương thức. Với `super()`, Python bắt đầu tìm **sau lớp chứa lời gọi** trong MRO của đối tượng hiện tại. Hai dòng cuối của [demo](widget_ui.py#L96-L97) in thứ tự này.

```text
MRO: Button → ClickableMixin → Widget → object
MRO: Window → ResizableMixin → Widget → object
```

![Hai chuỗi khởi tạo đi qua mixin tương ứng, Widget và object rồi trả về theo chiều ngược lại.](docs/sequence-init.svg)

[Mở sơ đồ khởi tạo](docs/sequence-init.html) · [Nguồn Archify](docs/sequence-init.json)

- **Window** chuyển `title` thành `name`. [ResizableMixin](widget_ui.py#L49-L51) nhận `width` và `height`, chuyển `name` cho `Widget`, rồi gọi `self.resize(800, 600)` khi `Widget.__init__` đã xong.
- **Button** chuyển `label` thành `name`. [ClickableMixin](widget_ui.py#L22-L27) kiểm tra `on_click`, chuyển `name` cho `Widget`, rồi lưu hàm `enlarge` và bật nút.

Mỗi `__init__()` trả về `None`. Các nhãn “Đã lưu”, “Đã đặt” và “Đã gắn” mô tả trạng thái lúc đó. Hai biểu thức `Window(...)` và `Button(...)` mới tạo ra các đối tượng mà `main()` nhận được.

### 2. Từ click đến render

![Nút tắt trả False. Khi bật, click gọi enlarge, đợi resize hoàn tất rồi trả True. Các mixin gọi Widget.render để lấy phần tên.](docs/sequence.svg)

[Mở sơ đồ gọi hàm](docs/sequence.html) · [Nguồn Archify](docs/sequence.json)

Ở lần nhấn thứ hai, [`click()`](widget_ui.py#L35-L39) gọi `self._on_click()`, tức [`enlarge()`](widget_ui.py#L84-L87). Hàm này đọc hai chiều hiện tại rồi gọi `window.resize(1000, 700)`. Cả `resize()` và `enlarge()` đều trả về `None`. Chính `click()` trả về `True` sau khi hàm xử lý hoàn tất.

Khi `main()` gọi `button.render()` và `window.render()`, mỗi mixin dùng `super().render()` để lấy chuỗi gốc từ `Widget`. Nút nối trạng thái, cửa sổ nối kích thước.

### 3. Đổi thứ tự mixin trong MRO

Trong [bài kiểm thử](test_widget_ui.py#L55-L69), hai lớp thử nghiệm cùng ghép cả hai mixin. Hãy theo mũi tên `super().render()` xuất phát từ cột `ClickableMixin` ở mỗi trường hợp.

![Với Panel, ClickableMixin gọi ResizableMixin. Với OtherPanel, ClickableMixin gọi Widget. Thứ tự nối chuỗi đảo lại.](docs/sequence-mro.svg)

[Mở sơ đồ so sánh MRO](docs/sequence-mro.html) · [Nguồn Archify](docs/sequence-mro.json)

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
