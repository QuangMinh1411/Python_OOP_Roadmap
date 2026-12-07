# ☕ Ghi chú Thực hành — Bài 1: Phân tích Nghiệp vụ Hệ thống Quán Cà phê

> **Đề bài:** Phân tích nghiệp vụ hệ thống quán cà phê, xác định **5 Class chính** cùng **thuộc tính (Attributes)** và **hành vi (Behaviors)**.
> **Tài liệu tham chiếu:** [OOP Design.md](../OOP%20Design.md) — *Chương 1: Thiết kế Hướng Đối tượng (OOA, OOD, UML, Encapsulation, Abstraction, SOLID)*.

---

## 1. Mục tiêu bài học

Sau khi hoàn thành bài phân tích này, người học nắm được cách:
1. Vận dụng quy trình **OOA (What)** $\rightarrow$ **OOD (How)** từ Chương 1 để chuyển một bài toán đời thực thành mô hình hướng đối tượng.
2. Áp dụng quy tắc từ loại *(Mục 1.5, Trang 15)*: **Danh từ $\rightarrow$ Class**, **Tính từ/Danh từ $\rightarrow$ Attribute**, **Động từ $\rightarrow$ Method**.
3. Phân bổ trách nhiệm hợp lý cho từng lớp theo **SRP (Single Responsibility Principle)**, tách biệt **Giao diện công khai (Public Interface)** và thành phần nội bộ (**Information Hiding**).
4. Vẽ **Sơ đồ lớp UML (Class Diagram)** chuẩn xác kèm **Liên kết (Association)** và **Bội số (Multiplicity)**.

---

## 2. Bước 1 — Phân tích nghiệp vụ (OOA: *What needs to be done?*)

### 2.1. Kịch bản nghiệp vụ thực tế
Một quán cà phê vận hành theo quy trình cơ bản sau:
1. **Khách hàng** xem danh sách các **món trong thực đơn** (cà phê, trà, bánh...) với tên, kích cỡ (`S`/`M`/`L`), giá và tình trạng còn/hết.
2. Khách hàng chọn một hoặc nhiều món để tạo một **đơn hàng**, có thể thêm hoặc bớt món trước khi chốt đơn.
3. Hệ thống tính tổng tiền (có thể áp dụng giảm giá từ **điểm tích lũy** của khách hàng) và tạo một giao dịch **thanh toán** (tiền mặt, thẻ, hoặc mã QR), sau đó xuất hóa đơn và cộng điểm thưởng cho khách.
4. Sau khi đơn hàng đã thanh toán, **nhân viên pha chế (Barista)** tiếp nhận đơn, thực hiện pha chế và đánh dấu đơn đã sẵn sàng để giao cho khách.

### 2.2. Sơ đồ luồng nghiệp vụ quán cà phê

```mermaid
flowchart LR
    A["1. Khách chọn món<br/>(Customer & MenuItem)"] --> B["2. Tạo đơn hàng<br/>(Order)"]
    B --> C["3. Xử lý thanh toán<br/>(Payment)"]
    C --> D["4. Pha chế đồ uống<br/>(Barista)"]
    D --> E["5. Giao món & Tích điểm<br/>(Order -> ready, Customer)"]
```

### 2.3. Trích xuất thực thể từ kịch bản (Kỹ thuật Danh từ – Động từ)

Theo nguyên tắc phân tích OOA trong [OOP Design.md](../OOP%20Design.md):
* **Danh từ nổi bật (ứng viên Class):** *Khách hàng (`Customer`)*, *Món trong thực đơn (`MenuItem`)*, *Đơn hàng (`Order`)*, *Thanh toán (`Payment`)*, *Nhân viên pha chế (`Barista`)*, *Điểm tích lũy*, *Kích cỡ*, *Giá*, *Hóa đơn*, *Quán cà phê*.
* **Động từ chính (ứng viên Behavior / Method):** *chọn món/đặt đơn*, *thêm/xóa món*, *tính giá*, *tính tổng tiền*, *cộng/đổi điểm*, *thanh toán*, *hoàn tiền*, *xuất hóa đơn*, *nhận đơn*, *pha chế*, *hoàn thành đơn*.

#### Bảng lọc danh từ để chốt 5 Class chính

| Danh từ xuất hiện | Quyết định thiết kế | Lý do |
| :--- | :--- | :--- |
| **MenuItem** (Món trong menu) | ✅ **Class chính** | Có trạng thái riêng (giá gốc, size, còn/hết) và hành vi tính giá. |
| **Customer** (Khách hàng) | ✅ **Class chính** | Chủ thể đặt đơn và sở hữu điểm thành viên. |
| **Order** (Đơn hàng) | ✅ **Class chính** | Trung tâm kết nối khách hàng, danh sách món, trạng thái và tổng tiền. |
| **Payment** (Thanh toán) | ✅ **Class chính** | Tách riêng nghiệp vụ tiền bạc khỏi `Order` để tuân thủ **SRP**. |
| **Barista** (Nhân viên pha chế) | ✅ **Class chính** | Chủ thể tiếp nhận và thực hiện quy trình pha chế đơn hàng. |
| *Kích cỡ, Giá, Điểm tích lũy* | ➡️ **Thuộc tính (Attribute)** | Chỉ là giá trị dữ liệu mô tả đặc điểm của `MenuItem` hoặc `Customer`. |
| *Hóa đơn (Receipt)* | ➡️ **Hành vi (`generate_receipt`)** | Ở phạm vi cơ bản chỉ là chuỗi thông tin xuất ra từ `Payment`. |
| *Quán cà phê (CoffeeShop)* | ⏸️ **Chưa cần ở mức cốt lõi** | Là hệ thống bao ngoài; có thể bổ sung ở vòng lặp thiết kế sau (*Iterative Development*). |

---

## 3. Bước 2 — Thiết kế 5 Class chính (OOD: *How it should be done?*)

### 3.1. Bảng tổng quan 5 Class chính

| STT | Tên Class | Vai trò chính (SRP) | Thuộc tính tiêu biểu | Hành vi tiêu biểu |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `MenuItem` | Quản lý thông tin, trạng thái và đơn giá của một món | `item_id`, `name`, `base_price`, `size`, `is_available` | `calculate_price()`, `set_availability()`, `get_description()` |
| 2 | `Customer` | Đại diện khách hàng đặt món và quản lý điểm thưởng | `customer_id`, `name`, `phone`, `_loyalty_points` | `place_order()`, `add_points()`, `redeem_points()`, `get_points()` |
| 3 | `Order` | Quản lý danh sách món đã đặt, tổng tiền và vòng đời đơn | `order_id`, `customer`, `items`, `status`, `created_at` | `add_item()`, `remove_item()`, `calculate_total()`, `update_status()` |
| 4 | `Payment` | Thực hiện giao dịch thanh toán, hoàn tiền và in biên lai | `payment_id`, `order`, `amount`, `method`, `_is_paid` | `process_payment()`, `refund()`, `generate_receipt()` |
| 5 | `Barista` | Tiếp nhận, pha chế và hoàn tất đơn hàng | `employee_id`, `name`, `active_orders`, `is_available` | `accept_order()`, `prepare_order()`, `complete_order()` |

---

### 3.2. Chi tiết từng Class (Thuộc tính, Hành vi & Đóng gói)

> **Quy ước phạm vi truy cập (theo Chương 1):**
> * `+` (**Public**): Thuộc **Giao diện công khai (Public Interface)**, các lớp khác được phép gọi/truy cập trực tiếp.
> * `-` (**Non-public / Private**): Chi tiết nội bộ (**Information Hiding**), trong Python đặt tên bắt đầu bằng dấu gạch dưới `_` để tránh bị sửa sai lệch từ bên ngoài.

---

#### Class 1: `MenuItem` (Món trong thực đơn)
* **Trách nhiệm:** Biểu diễn một sản phẩm bán tại quán và tự tính đơn giá dựa trên kích cỡ.

**Thuộc tính (Attributes):**

| Phạm vi | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa |
| :-: | :--- | :--- | :--- |
| `+` | `item_id` | `str` | Mã định danh món (ví dụ: `"CF01"`, `"TR02"`). |
| `+` | `name` | `str` | Tên món (ví dụ: `"Cà phê sữa đá"`). |
| `+` | `base_price` | `float` | Giá gốc của kích cỡ tiêu chuẩn (`"M"`). |
| `+` | `size` | `str` | Kích cỡ món (`"S"`, `"M"`, `"L"`). |
| `+` | `is_available` | `bool` | Cho biết món hiện còn nguyên liệu phục vụ hay không. |

**Hành vi (Behaviors / Methods):**

| Phạm vi | Phương thức | Kiểu trả về | Mô tả |
| :-: | :--- | :--- | :--- |
| `+` | `calculate_price()` | `float` | Tính giá bán thực tế theo `size` (ví dụ: `S`: -5.000đ, `M`: giá gốc, `L`: +8.000đ). |
| `+` | `set_availability(status: bool)` | `None` | Bật/tắt trạng thái phục vụ khi hết hoặc nhập thêm nguyên liệu. |
| `+` | `get_description()` | `str` | Trả về mô tả ngắn gọn để hiển thị lên thực đơn hoặc hóa đơn. |

---

#### Class 2: `Customer` (Khách hàng)
* **Trách nhiệm:** Lưu hồ sơ khách hàng, khởi tạo đơn hàng mới và kiểm soát điểm tích lũy.

**Thuộc tính (Attributes):**

| Phạm vi | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa |
| :-: | :--- | :--- | :--- |
| `+` | `customer_id` | `str` | Mã khách hàng (ví dụ: `"CUS001"`). |
| `+` | `name` | `str` | Họ tên khách hàng. |
| `+` | `phone` | `str` | Số điện thoại dùng tra cứu thành viên. |
| `-` | `_loyalty_points` | `int` | Số điểm tích lũy (che giấu để tránh gán trực tiếp số âm hoặc gian lận điểm). |

**Hành vi (Behaviors / Methods):**

| Phạm vi | Phương thức | Kiểu trả về | Mô tả |
| :-: | :--- | :--- | :--- |
| `+` | `place_order(order_id: str, items: list[MenuItem])` | `Order` | Tạo một đơn hàng mới gắn với chính khách hàng này. |
| `+` | `add_points(points: int)` | `None` | Cộng thêm điểm sau khi thanh toán thành công (kiểm tra `points > 0`). |
| `+` | `redeem_points(points: int)` | `float` | Trừ điểm hợp lệ và trả về số tiền được giảm giá. |
| `+` | `get_points()` | `int` | Đọc số điểm hiện tại qua giao diện công khai. |

---

#### Class 3: `Order` (Đơn hàng)
* **Trách nhiệm:** Quản lý danh sách món khách chọn, tính tổng tiền và kiểm soát vòng đời trạng thái đơn.

**Thuộc tính (Attributes):**

| Phạm vi | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa |
| :-: | :--- | :--- | :--- |
| `+` | `order_id` | `str` | Mã đơn hàng (ví dụ: `"ORD101"`). |
| `+` | `customer` | `Customer` | Đối tượng khách hàng đặt đơn. |
| `+` | `items` | `list[MenuItem]` | Danh sách các món trong đơn (**Composition / Aggregation**). |
| `+` | `status` | `str` | Trạng thái đơn: `"pending"` $\rightarrow$ `"paid"` $\rightarrow$ `"preparing"` $\rightarrow$ `"ready"` $\rightarrow$ `"completed"` (hoặc `"cancelled"`). |
| `+` | `created_at` | `datetime` | Thời điểm tạo đơn hàng. |

**Hành vi (Behaviors / Methods):**

| Phạm vi | Phương thức | Kiểu trả về | Mô tả |
| :-: | :--- | :--- | :--- |
| `+` | `add_item(item: MenuItem)` | `None` | Thêm món vào đơn nếu món còn hàng (`is_available`) và đơn đang `"pending"`. |
| `+` | `remove_item(item: MenuItem)` | `None` | Gỡ bỏ món khỏi đơn khi chưa thanh toán. |
| `+` | `calculate_total(discount: float)` | `float` | Cộng giá tất cả các món trong `items` và trừ khoản `discount` (không nhỏ hơn `0`). |
| `+` | `update_status(new_status: str)` | `None` | Chuyển trạng thái đơn theo quy trình hợp lệ. |

---

#### Class 4: `Payment` (Thanh toán)
* **Trách nhiệm:** Đóng gói toàn bộ quy trình xử lý tiền, hoàn tiền và tạo biên lai cho một đơn hàng.

**Thuộc tính (Attributes):**

| Phạm vi | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa |
| :-: | :--- | :--- | :--- |
| `+` | `payment_id` | `str` | Mã giao dịch thanh toán (ví dụ: `"PAY101"`). |
| `+` | `order` | `Order` | Đơn hàng tương ứng với giao dịch này. |
| `+` | `amount` | `float` | Tổng số tiền cần thanh toán. |
| `+` | `method` | `str` | Phương thức thanh toán (`"cash"`, `"card"`, `"qr"`). |
| `-` | `_is_paid` | `bool` | Trạng thái giao dịch (chỉ thay đổi thông qua `process_payment()` hoặc `refund()`). |

**Hành vi (Behaviors / Methods):**

| Phạm vi | Phương thức | Kiểu trả về | Mô tả |
| :-: | :--- | :--- | :--- |
| `+` | `process_payment()` | `bool` | Xác nhận thanh toán, đặt `_is_paid = True` và cập nhật `order` sang `"paid"`. |
| `+` | `refund()` | `bool` | Hoàn tiền nếu giao dịch đã thanh toán và đơn bị hủy hợp lệ. |
| `+` | `generate_receipt()` | `str` | Xuất chuỗi hóa đơn gồm mã đơn, danh sách món, phương thức và tổng tiền. |

---

#### Class 5: `Barista` (Nhân viên pha chế)
* **Trách nhiệm:** Tiếp nhận các đơn hàng đã thanh toán, thực hiện pha chế và thông báo khi đồ uống sẵn sàng.

**Thuộc tính (Attributes):**

| Phạm vi | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa |
| :-: | :--- | :--- | :--- |
| `+` | `employee_id` | `str` | Mã nhân viên (ví dụ: `"BAR01"`). |
| `+` | `name` | `str` | Tên nhân viên pha chế. |
| `+` | `active_orders` | `list[Order]` | Hàng đợi các đơn hàng mà nhân viên đang đảm nhiệm. |
| `+` | `is_available` | `bool` | Cho biết nhân viên có thể nhận thêm đơn hay đang quá tải. |

**Hành vi (Behaviors / Methods):**

| Phạm vi | Phương thức | Kiểu trả về | Mô tả |
| :-: | :--- | :--- | :--- |
| `+` | `accept_order(order: Order)` | `None` | Nhận đơn đã `"paid"` vào danh sách `active_orders`. |
| `+` | `prepare_order(order: Order)` | `None` | Chuyển trạng thái đơn sang `"preparing"` để bắt đầu pha chế. |
| `+` | `complete_order(order: Order)` | `None` | Đánh dấu đơn là `"ready"` và xóa đơn khỏi `active_orders`. |

---

## 4. Bước 3 — Sơ đồ lớp UML & Bội số (Multiplicity)

### 4.1. Sơ đồ lớp UML (Mermaid `classDiagram`)

```mermaid
classDiagram
    class Customer {
        +str customer_id
        +str name
        +str phone
        -int _loyalty_points
        +place_order(order_id: str, items: list~MenuItem~) Order
        +add_points(points: int) None
        +redeem_points(points: int) float
        +get_points() int
    }

    class MenuItem {
        +str item_id
        +str name
        +float base_price
        +str size
        +bool is_available
        +calculate_price() float
        +set_availability(status: bool) None
        +get_description() str
    }

    class Order {
        +str order_id
        +Customer customer
        +list~MenuItem~ items
        +str status
        +datetime created_at
        +add_item(item: MenuItem) None
        +remove_item(item: MenuItem) None
        +calculate_total(discount: float) float
        +update_status(new_status: str) None
    }

    class Payment {
        +str payment_id
        +Order order
        +float amount
        +str method
        -bool _is_paid
        +process_payment() bool
        +refund() bool
        +generate_receipt() str
    }

    class Barista {
        +str employee_id
        +str name
        +list~Order~ active_orders
        +bool is_available
        +accept_order(order: Order) None
        +prepare_order(order: Order) None
        +complete_order(order: Order) None
    }

    Customer "1" -- "*" Order : places >
    Order "*" -- "1..*" MenuItem : includes >
    Order "1" -- "0..1" Payment : paid by >
    Barista "0..1" -- "*" Order : prepares >
```

### 4.2. Giải thích mối quan hệ và cách đọc Bội số (Multiplicity)

> **Nhắc lại quy tắc tránh lỗi *(Mục 6.2, OOP Design.md)*:** Ký hiệu bội số đặt gần lớp nào thì chỉ số lượng thể hiện của **chính lớp đó** ứng với `1` thể hiện ở đầu bên kia.

| Liên kết | Cách đọc xuôi & ngược | Ý nghĩa nghiệp vụ |
| :--- | :--- | :--- |
| `Customer "1" -- "*" Order` | 1 `Customer` đặt nhiều (`*`) `Order`; 1 `Order` thuộc đúng `1` `Customer`. | Một khách có thể quay lại mua nhiều lần, nhưng mỗi đơn chỉ gắn với 1 khách. |
| `Order "*" -- "1..*" MenuItem` | 1 `Order` chứa ít nhất 1 (`1..*`) `MenuItem`; 1 `MenuItem` nằm trong nhiều (`*`) `Order`. | Đơn hàng hợp lệ phải có ít nhất 1 món; một món trong menu được nhiều đơn đặt. |
| `Order "1" -- "0..1" Payment` | 1 `Order` có `0` hoặc `1` `Payment`; 1 `Payment` thanh toán cho đúng `1` `Order`. | Đơn mới tạo chưa có thanh toán (`0`), sau khi trả tiền sẽ có đúng `1` giao dịch. |
| `Barista "0..1" -- "*" Order` | 1 `Barista` pha chế nhiều (`*`) `Order`; 1 `Order` được giao cho `0` hoặc `1` `Barista`. | Đơn mới thanh toán đang chờ phân công (`0`), khi nhận sẽ do `1` Barista phụ trách. |

---

## 5. Bước 4 — Kiểm tra thiết kế theo nguyên lý Chương 1

### 5.1. Trừu tượng hóa (Abstraction) & Che giấu thông tin (Information Hiding)
* **Góc nhìn khác nhau với cùng một đối tượng `Order`:**
  * Với **`Customer`**: chỉ quan tâm chọn món (`add_item`), xem tổng tiền (`calculate_total`) và biết khi nào đồ uống sẵn sàng (`status`).
  * Với **`Barista`**: chỉ quan tâm danh sách món cần pha (`items`) và chuyển trạng thái (`prepare_order` $\rightarrow$ `complete_order`), không cần biết chi tiết khách thanh toán bằng thẻ hay tiền mặt.
* **Che giấu thông tin:** `_loyalty_points` trong `Customer` và `_is_paid` trong `Payment` được đánh dấu non-public (`-` trong UML, `_` trong Python) để buộc mọi thay đổi phải đi qua phương thức có kiểm tra logic nghiệp vụ (`add_points`, `redeem_points`, `process_payment`).

### 5.2. Đánh giá nhanh theo SOLID *(Mục 3.2, OOP Design.md)*
* **SRP (Đơn trách nhiệm):** Không nhồi nhét việc tính tiền, thanh toán và pha chế vào chung một lớp `Order` hay `CoffeeShop`. Mỗi lớp đảm nhiệm đúng 1 vai trò nghiệp vụ.
* **ISP (Phân tách giao diện):** `MenuItem` chỉ chứa thông tin/giá món, không bị ép chứa logic thanh toán hay pha chế.
* **OCP & DIP (Hướng mở rộng tương lai):** Khi quán cần hỗ trợ thêm nhiều cổng thanh toán phức tạp (VNPay, Momo, thẻ tín dụng...), có thể tách lớp cơ sở trừu tượng `PaymentMethod` để `Payment` phụ thuộc vào giao diện chung thay vì sửa mã nguồn cũ.

### 5.3. Lỗi thường gặp & Gợi ý mở rộng ở vòng lặp tiếp theo (*Iterative Development*)
1. **Không vội kế thừa sớm (Premature Generalization):** Chưa cần vội tạo lớp cha `Person` cho `Customer` và `Barista` nếu hai lớp này chưa có nhiều hành vi dùng chung thực sự *(Mục 6.1, OOP Design.md)*.
2. **Mở rộng khi bài toán phức tạp hơn:** Hiện tại `Order` lưu trực tiếp `list[MenuItem]`. Nếu quán muốn hỗ trợ đặt *"2 ly Cà phê sữa đá (1 ly ít đá, 1 ly nhiều sữa + topping trân châu)"*, ở vòng lặp thiết kế tiếp theo ta sẽ tách thêm lớp trung gian **`OrderItem`** (chứa `menu_item`, `quantity`, `note`/`toppings`).

---

## 6. Bước 5 — Minh họa chuyển từ OOD sang khung code Python (Prototype)

Đoạn mã dưới đây minh họa cách ánh xạ trực tiếp 5 Class ở trên sang Python để chạy thử một kịch bản mua cà phê hoàn chỉnh:

```python
from datetime import datetime


class MenuItem:
    """Đại diện cho một món đồ uống/thức ăn trong thực đơn quán cà phê."""

    SIZE_SURCHARGE = {"S": -5_000.0, "M": 0.0, "L": 8_000.0}

    def __init__(
        self,
        item_id: str,
        name: str,
        base_price: float,
        size: str = "M",
        is_available: bool = True,
    ) -> None:
        self.item_id = item_id
        self.name = name
        self.base_price = base_price
        self.size = size
        self.is_available = is_available

    def calculate_price(self) -> float:
        surcharge = self.SIZE_SURCHARGE.get(self.size, 0.0)
        return max(0.0, self.base_price + surcharge)

    def set_availability(self, status: bool) -> None:
        self.is_available = status

    def get_description(self) -> str:
        return f"{self.name} (Size {self.size}) - {self.calculate_price():,.0f} VND"


class Customer:
    """Đại diện cho khách hàng đến quán đặt đồ uống và tích điểm."""

    def __init__(self, customer_id: str, name: str, phone: str) -> None:
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self._loyalty_points: int = 0

    def place_order(self, order_id: str, items: list[MenuItem]) -> "Order":
        order = Order(order_id=order_id, customer=self)
        for item in items:
            order.add_item(item)
        return order

    def add_points(self, points: int) -> None:
        if points > 0:
            self._loyalty_points += points

    def redeem_points(self, points: int) -> float:
        if points <= 0 or points > self._loyalty_points:
            raise ValueError("Số điểm quy đổi không hợp lệ.")
        self._loyalty_points -= points
        return points * 1_000.0  # 1 điểm = 1.000 VND

    def get_points(self) -> int:
        return self._loyalty_points


class Order:
    """Đại diện cho một đơn hàng gắn với khách hàng và danh sách món."""

    def __init__(self, order_id: str, customer: Customer) -> None:
        self.order_id = order_id
        self.customer = customer
        self.items: list[MenuItem] = []
        self.status: str = "pending"
        self.created_at: datetime = datetime.now()

    def add_item(self, item: MenuItem) -> None:
        if self.status != "pending":
            raise ValueError("Chỉ có thể thêm món khi đơn hàng đang ở trạng thái pending.")
        if not item.is_available:
            raise ValueError(f"Món '{item.name}' hiện đang tạm hết.")
        self.items.append(item)

    def remove_item(self, item: MenuItem) -> None:
        if self.status != "pending":
            raise ValueError("Không thể xóa món sau khi đơn đã xử lý.")
        self.items.remove(item)

    def calculate_total(self, discount: float = 0.0) -> float:
        subtotal = sum(item.calculate_price() for item in self.items)
        return max(0.0, subtotal - discount)

    def update_status(self, new_status: str) -> None:
        self.status = new_status


class Payment:
    """Xử lý giao dịch thanh toán và tạo biên lai cho đơn hàng."""

    def __init__(self, payment_id: str, order: Order, amount: float, method: str) -> None:
        self.payment_id = payment_id
        self.order = order
        self.amount = amount
        self.method = method
        self._is_paid: bool = False

    def process_payment(self) -> bool:
        if self._is_paid or not self.order.items:
            return False
        self._is_paid = True
        self.order.update_status("paid")
        earned_points = int(self.amount // 10_000)  # 10.000 VND = 1 điểm
        self.order.customer.add_points(earned_points)
        return True

    def refund(self) -> bool:
        if not self._is_paid:
            return False
        self._is_paid = False
        self.order.update_status("cancelled")
        return True

    def generate_receipt(self) -> str:
        item_lines = "\n".join(f"  - {item.get_description()}" for item in self.order.items)
        return (
            f"=== HÓA ĐƠN #{self.payment_id} ===\n"
            f"Đơn hàng: {self.order.order_id} | Khách: {self.order.customer.name}\n"
            f"{item_lines}\n"
            f"Phương thức: {self.method.upper()} | Tổng thanh toán: {self.amount:,.0f} VND\n"
            f"Trạng thái: {'ĐÃ THANH TOÁN' if self._is_paid else 'CHƯA THANH TOÁN'}"
        )


class Barista:
    """Nhân viên tiếp nhận, pha chế và hoàn tất đơn hàng."""

    def __init__(self, employee_id: str, name: str) -> None:
        self.employee_id = employee_id
        self.name = name
        self.active_orders: list[Order] = []
        self.is_available: bool = True

    def accept_order(self, order: Order) -> None:
        if order.status != "paid":
            raise ValueError("Barista chỉ nhận đơn hàng đã thanh toán.")
        self.active_orders.append(order)

    def prepare_order(self, order: Order) -> None:
        if order in self.active_orders:
            order.update_status("preparing")

    def complete_order(self, order: Order) -> None:
        if order in self.active_orders:
            order.update_status("ready")
            self.active_orders.remove(order)


# --- Chạy thử kịch bản nghiệp vụ ---
if __name__ == "__main__":
    # 1. Khởi tạo thực đơn
    coffee = MenuItem("CF01", "Cà phê sữa đá", base_price=30_000, size="L")
    tea = MenuItem("TR02", "Trà đào cam sả", base_price=40_000, size="M")

    # 2. Khách hàng đặt đơn
    customer = Customer("CUS01", "Minh Quang", "0901234567")
    order = customer.place_order("ORD001", [coffee, tea])

    # 3. Thanh toán & in hóa đơn
    total = order.calculate_total()
    payment = Payment("PAY001", order, amount=total, method="qr")
    payment.process_payment()
    print(payment.generate_receipt())
    print(f"Điểm tích lũy hiện tại của {customer.name}: {customer.get_points()} điểm\n")

    # 4. Barista tiếp nhận và pha chế
    barista = Barista("BAR01", "Lan Anh")
    barista.accept_order(order)
    barista.prepare_order(order)
    barista.complete_order(order)
    print(f"Trạng thái đơn {order.order_id} sau khi pha chế: {order.status}")
```

**Kết quả mong đợi khi chạy:**

```text
=== HÓA ĐƠN #PAY001 ===
Đơn hàng: ORD001 | Khách: Minh Quang
  - Cà phê sữa đá (Size L) - 38,000 VND
  - Trà đào cam sả (Size M) - 40,000 VND
Phương thức: QR | Tổng thanh toán: 78,000 VND
Trạng thái: ĐÃ THANH TOÁN
Điểm tích lũy hiện tại của Minh Quang: 7 điểm

Trạng thái đơn ORD001 sau khi pha chế: ready
```

---

## 7. Câu hỏi tự kiểm tra & Mở rộng

1. **Tư duy SRP:** Tại sao ta tách `Payment` thành một Class riêng thay vì đặt luôn phương thức `process_payment()` và `refund()` bên trong `Order`?
2. **Đọc UML Multiplicity:** Trong liên kết `Order "1" -- "0..1" Payment`, nếu quán cho phép khách **chia hóa đơn (split bill)** — thanh toán 1 đơn bằng nhiều lần trả tiền khác nhau (ví dụ nửa tiền mặt, nửa QR), bội số sẽ thay đổi thành gì?
3. **Mở rộng (Vòng lặp OOD tiếp theo):** Nếu muốn hỗ trợ tùy chọn *mức đường (0%, 50%, 100%)*, *mức đá* và *số lượng* cho từng món trong đơn, bạn sẽ thiết kế lớp trung gian `OrderItem` gồm những thuộc tính và hành vi nào?
