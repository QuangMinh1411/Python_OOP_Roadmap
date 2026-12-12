# Refactor Giỏ Hàng: Từ Procedural sang OOP (`shopping_cart`)

Bài thực hành tái cấu trúc (refactoring) một script quản lý giỏ hàng viết theo phong cách thủ tục (`procedural_cart.py`) sang kiến trúc Hướng Đối tượng sạch sẽ (`cart_app/`), áp dụng các nguyên lý trong **Chương 1 (`OOP Design.md`)** và **Chương 2 (`Class.md`)**: phân tách trách nhiệm (SRP), đóng/mở (OCP), thay thế Liskov (LSP), đảo ngược phụ thuộc (DIP), Hợp thành (Composition) vs. Tụ hợp (Aggregation), đóng gói (`_non_public`), chú thích kiểu (Type hints) và tổ chức package theo tầng.

---

## 1. Cấu trúc thư mục

```text
shopping_cart/
├── README.md                    # Phân tích refactor, UML, Business Rules & Specifications
├── procedural_cart.py           # TRƯỚC (Before): Script thủ tục với global state & dict thô
└── cart_app/                    # SAU (After): Package OOP phân tầng rõ ràng
    ├── __init__.py              # Export công khai các thành phần chính
    ├── main.py                  # Kịch bản chạy đối chiếu & minh họa nhiều giỏ hàng độc lập
    ├── models/                  # Tầng mô hình miền (Domain Models)
    │   ├── __init__.py
    │   ├── product.py           # Thực thể Product (SKU, giá, đóng gói tồn kho _stock)
    │   ├── cart_item.py         # Dòng hàng CartItem (Aggregation -> Product)
    │   └── shopping_cart.py     # ShoppingCart (Composition -> CartItem) & OrderReceipt
    ├── discounts/               # Tầng chính sách giảm giá (OCP / LSP / DIP)
    │   ├── __init__.py
    │   └── policies.py          # DiscountPolicy (ABC), NoDiscount, PercentageDiscount, FixedAmountDiscount
    ├── rendering/               # Tầng hiển thị (Presentation - SRP)
    │   ├── __init__.py
    │   └── receipt.py           # ReceiptRenderer định dạng hóa đơn văn bản
    └── utils/                   # Tầng tiện ích dùng chung
        ├── __init__.py
        └── validators.py        # Chuẩn hóa SKU và kiểm tra hợp lệ dữ liệu đầu vào
```

---

## 2. So sánh Trước & Sau khi Refactor

| Vấn đề ở bản Procedural (`procedural_cart.py`) | Giải pháp OOP ở `cart_app/` | Nguyên lý áp dụng |
| :--- | :--- | :--- |
| **Biến toàn cục** (`CATALOG`, `CART`, `ACTIVE_COUPON`) khiến không thể có 2 giỏ hàng song song. | Mỗi `ShoppingCart` đóng gói trạng thái riêng (`customer_name`, `_items`, `_discount_policy`). | Encapsulation (`Class.md` 2.3 & 2.5) |
| **Dictionary thô** (`{"sku": ..., "price": ...}`) dễ gõ sai khóa, thiếu kiểm tra kiểu & giá trị. | Các lớp miền `Product`, `CartItem`, `OrderReceipt` khởi tạo đầy đủ trong `__init__()` kèm type hints và `validators.py`. | Class & `__init__` (`Class.md` 2.3.3) |
| **Chuỗi `if/elif` cứng nhắc** cho `SAVE10`, `FLAT200K` trong `calculate_totals()`. | Trừu tượng hóa `DiscountPolicy(ABC)` với `NoDiscount`, `PercentageDiscount`, `FixedAmountDiscount`. Thêm ưu đãi mới không cần sửa `ShoppingCart`. | ISP, OCP, LSP, DIP (`OOP Design.md` 1.6) |
| **Ôm đồm trách nhiệm:** `checkout_and_print_receipt()` vừa trừ kho, tính tiền vừa gọi `print()`. | Tách `ShoppingCart.checkout()` (trả về `OrderReceipt` bất biến) khỏi `ReceiptRenderer.render()`. | SRP (`OOP Design.md` 1.6 & 1.8.1) |
| **Trừ kho không an toàn:** Trừ từng món ngay trong vòng lặp dễ gây lệch kho nếu món sau hết hàng. | `ShoppingCart.checkout()` kiểm tra đủ tồn kho cho toàn bộ giỏ trước khi gọi `product.reserve()`. | Tính nguyên tử (Atomicity) |

---

## 3. Sơ đồ lớp UML (OOD)

```mermaid
classDiagram
    class Product {
        +sku: str
        +name: str
        +unit_price: float
        -_stock: int
        +stock: int
        +has_stock(quantity: int) bool
        +reserve(quantity: int) None
        +restock(quantity: int) None
    }

    class CartItem {
        +product: Product
        -_quantity: int
        +quantity: int
        +subtotal: float
        +increase(amount: int) None
        +set_quantity(new_quantity: int) None
    }

    class ShoppingCart {
        +customer_name: str
        +tax_rate: float
        -_items: dict~str, CartItem~
        -_discount_policy: DiscountPolicy
        +add_item(product: Product, quantity: int) CartItem
        +update_quantity(sku: str, new_quantity: int) None
        +remove_item(sku: str) CartItem
        +apply_discount(policy: DiscountPolicy) None
        +checkout() OrderReceipt
    }

    class DiscountPolicy {
        <<abstract>>
        +code: str*
        +description: str*
        +calculate_discount(subtotal: float) float*
    }

    class NoDiscount
    class PercentageDiscount
    class FixedAmountDiscount

    class OrderReceipt {
        <<frozen dataclass>>
        +customer_name: str
        +lines: tuple~ReceiptLine~
        +subtotal: float
        +discount_code: str
        +discount_amount: float
        +tax_rate: float
        +tax_amount: float
        +total: float
    }

    class ReceiptRenderer {
        +render(receipt: OrderReceipt) str
    }

    ShoppingCart "1" *-- "0..*" CartItem : Composition
    CartItem "0..*" o-- "1" Product : Aggregation
    ShoppingCart "1" --> "1" DiscountPolicy : DIP
    DiscountPolicy <|-- NoDiscount
    DiscountPolicy <|-- PercentageDiscount
    DiscountPolicy <|-- FixedAmountDiscount
    ShoppingCart ..> OrderReceipt : creates
    ReceiptRenderer ..> OrderReceipt : renders
```

---

## 4. Quy tắc nghiệp vụ (Business Rules)

| Mã | Quy tắc | Hành vi khi vi phạm |
| :--- | :--- | :--- |
| **BR-01** | `Product.sku` bắt buộc (tự chuẩn hóa chữ hoa), `name` không rỗng, `unit_price >= 0`, `stock >= 0`. | Ném `ValueError` hoặc `TypeError`. |
| **BR-02** | Số lượng thêm vào giỏ phải là số nguyên dương (`> 0`) và không vượt quá tồn kho hiện tại của sản phẩm. | Ném `ValueError` / `TypeError`. |
| **BR-03** | Thêm sản phẩm đã có trong giỏ sẽ **cộng dồn** số lượng vào `CartItem` hiện có (vẫn kiểm tra giới hạn tồn kho). | Ném `ValueError` nếu vượt kho. |
| **BR-04** | `update_quantity(sku, 0)` sẽ xóa sản phẩm khỏi giỏ; số lượng âm bị từ chối. | Ném `ValueError` (âm) hoặc `LookupError` (không có SKU). |
| **BR-05** | Số tiền giảm giá không bao giờ vượt quá `subtotal` (`0 <= discount <= subtotal`). | Tự động chặn trên bằng `min(discount, subtotal)`. |
| **BR-06** | Công thức tính tiền: `taxable = subtotal - discount`, `tax = taxable * tax_rate`, `total = taxable + tax`. | — |
| **BR-07** | Không thể thanh toán (`checkout()`) khi giỏ hàng đang trống. | Ném `ValueError`. |
| **BR-08** | Thanh toán nguyên tử: chỉ trừ kho toàn bộ sản phẩm khi mọi dòng hàng đều đủ tồn kho; sau khi xuất `OrderReceipt`, giỏ hàng được làm trống và chính sách giảm giá quay về `NoDiscount`. | Ném `ValueError`, giữ nguyên tồn kho cũ. |

---

## 5. Cách chạy đối chiếu

Chạy bản thủ tục (**Before**):
```powershell
python "Month1_OOP basic\Week 1\saturday\shopping_cart\procedural_cart.py"
```

Chạy bản OOP sau refactor (**After**):
```powershell
python "Month1_OOP basic\Week 1\saturday\shopping_cart\cart_app\main.py"
```

Hoặc chạy theo dạng module từ thư mục `Month1_OOP basic/Week 1/saturday/shopping_cart/`:
```powershell
python -m cart_app.main
```
