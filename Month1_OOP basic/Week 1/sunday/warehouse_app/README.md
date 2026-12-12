# Warehouse App — Hệ thống Quản lý Xuất/Nhập Kho (`InventoryItem` & `Warehouse`)

**Bài tập ôn luyện 2 (Week 1 — Sunday):** Hệ thống quản lý xuất/nhập kho cơ bản qua giao diện dòng lệnh (CLI) với hai lớp miền cốt lõi `InventoryItem` và `Warehouse`, đi kèm sổ nhật ký giao dịch `StockMovement`, cảnh báo tồn kho thấp và kiểm tra ràng buộc chặt chẽ theo nguyên lý OOP Chương 1 (`OOP Design.md`) và Chương 2 (`Class.md`).

---

## 1. Cấu trúc dự án

```text
warehouse_app/
├── __init__.py                  # Export công khai InventoryItem, Warehouse, StockMovement, MovementType, WarehouseCLI
├── main.py                      # Điểm vào (entry point) khởi chạy CLI
├── README.md                    # Tài liệu đặc tả (Specifications), sơ đồ UML & Business Rules
├── models/                      # Tầng mô hình miền (Domain Models)
│   ├── __init__.py
│   ├── movement.py              # MovementType (STOCK_IN/STOCK_OUT) & StockMovement (frozen dataclass)
│   ├── inventory_item.py        # Thực thể InventoryItem (SKU, đơn giá, tồn kho _quantity, ngưỡng tối thiểu)
│   └── warehouse.py             # Lớp Warehouse (Composition chứa _items và _history)
├── ui/                          # Tầng giao diện người dùng (Presentation — SRP)
│   ├── __init__.py
│   └── cli.py                   # WarehouseCLI tương tác dòng lệnh
└── utils/                       # Tầng tiện ích dùng chung
    ├── __init__.py
    └── validators.py            # Chuẩn hóa SKU & kiểm tra hợp lệ tên, giá, số lượng
```

---

## 2. Quy tắc nghiệp vụ (Business Rules)

### 2.1. Quy tắc dữ liệu cho `InventoryItem` (`models/inventory_item.py`)
| Mã | Quy tắc | Hành vi khi vi phạm |
| :--- | :--- | :--- |
| **BR-01** | **Mã hàng (`sku`) bất biến & chuẩn hóa:** Không được rỗng, không chứa khoảng trắng, tự chuyển chữ hoa (`strip().upper()`). Chỉ đọc qua thuộc tính `sku`. | Ném `ValueError` / `TypeError`. |
| **BR-02** | **Tên mặt hàng (`name`) và đơn vị tính (`unit`):** Không được để trống (`unit` mặc định `"cái"`). | Ném `ValueError`. |
| **BR-03** | **Giá trị số hợp lệ:** `unit_price >= 0`, tồn ban đầu `quantity >= 0`, ngưỡng cảnh báo `min_stock >= 0` (từ chối kiểu `bool`). | Ném `ValueError` / `TypeError`. |
| **BR-04** | **Đóng gói tồn kho (`_quantity`):** Tồn kho không được sửa trực tiếp từ bên ngoài; mọi biến động phải qua `stock_in(amount)` và `stock_out(amount)` với `amount > 0`. | Ném `ValueError` / `TypeError`. |
| **BR-05** | **Chống xuất âm kho:** Không được phép xuất kho số lượng lớn hơn tồn kho hiện tại (`amount > _quantity`). | Ném `ValueError`, giữ nguyên tồn kho cũ. |
| **BR-06** | **Cảnh báo sắp hết hàng (`is_low_stock`):** Mặt hàng ở trạng thái sắp hết khi `quantity <= min_stock`. | — |
| **BR-07** | **Cập nhật nguyên tử (`InventoryItem.update`):** Kiểm tra hợp lệ toàn bộ trường trước khi ghi; nếu có lỗi thì giữ nguyên trạng thái cũ. | Ném `ValueError` / `TypeError`. |

### 2.2. Quy tắc quản lý kho cho `Warehouse` (`models/warehouse.py`)
| Mã | Quy tắc | Hành vi khi vi phạm |
| :--- | :--- | :--- |
| **BR-08** | **Tên kho (`name`) bắt buộc:** Không được để trống (mặc định `"Kho hàng chính"`). | Ném `ValueError`. |
| **BR-09** | **SKU là khóa duy nhất trong kho:** Không cho phép thêm hai `InventoryItem` trùng `sku` vào cùng một `Warehouse`. | Ném `ValueError` (trùng SKU) hoặc `TypeError` (sai kiểu). |
| **BR-10** | **Tự động ghi nhật ký giao dịch (`StockMovement`):** Mọi thao tác `stock_in()`, `stock_out()` và `add_item()` có tồn đầu kỳ `> 0` đều ghi lại bản ghi bất biến vào `_history` kèm thời điểm, số lượng và tồn sau giao dịch (`balance_after`). | — |
| **BR-11** | **Tồn tại trước khi thao tác:** `get_item`, `stock_in`, `stock_out`, `update_item`, `remove_item` yêu cầu mã SKU phải có trong kho. | Ném `LookupError`. |
| **BR-12** | **Bảo vệ khi xóa mặt hàng còn tồn:** `remove_item(sku)` mặc định từ chối xóa nếu `item.quantity > 0` để tránh thất thoát dữ liệu tồn kho, trừ khi truyền tường minh `force=True`. | Ném `ValueError`. |
| **BR-13** | **Bảo vệ đóng gói danh sách nội bộ:** `_items` và `_history` là nội bộ (`_non_public`); các hàm truy vấn (`list_items`, `search`, `get_low_stock_items`, `get_history`) luôn trả về danh sách mới. | — |

### 2.3. Quy tắc tương tác CLI (`ui/cli.py`)
- **BR-14 (Cảnh báo ngay khi xuất chạm ngưỡng):** Sau khi xuất kho, nếu `item.is_low_stock` là `True`, CLI hiển thị cảnh báo ngay trong dòng phản hồi.
- **BR-15 (Xác nhận trước khi xóa):** Xóa mặt hàng yêu cầu xác nhận `y`; nếu còn tồn kho (`quantity > 0`), CLI cảnh báo rõ số tồn và hỏi xác nhận xóa cưỡng chế.

---

## 3. Đặc tả thiết kế (Specifications)

### 3.1. Sơ đồ lớp UML

```mermaid
classDiagram
    class MovementType {
        <<enumeration>>
        STOCK_IN
        STOCK_OUT
    }

    class StockMovement {
        <<frozen dataclass>>
        +timestamp: datetime
        +sku: str
        +item_name: str
        +movement_type: MovementType
        +quantity: int
        +balance_after: int
        +note: str
    }

    class InventoryItem {
        -_sku: str
        +name: str
        +unit_price: float
        -_quantity: int
        +min_stock: int
        +unit: str
        +total_value: float
        +is_low_stock: bool
        +stock_in(amount: int) int
        +stock_out(amount: int) int
        +update(...) None
    }

    class Warehouse {
        +name: str
        -_items: dict~str, InventoryItem~
        -_history: list~StockMovement~
        +add_item(item: InventoryItem, note: str) None
        +get_item(sku: str) InventoryItem
        +stock_in(sku: str, quantity: int, note: str) StockMovement
        +stock_out(sku: str, quantity: int, note: str) StockMovement
        +remove_item(sku: str, force: bool) InventoryItem
        +list_items(sort_by: str) list~InventoryItem~
        +search(keyword: str) list~InventoryItem~
        +get_low_stock_items() list~InventoryItem~
        +get_history(sku, movement_type) list~StockMovement~
        +total_inventory_value() float
    }

    class WarehouseCLI {
        -_warehouse: Warehouse
        +run() None
    }

    Warehouse "1" *-- "0..*" InventoryItem : Composition
    Warehouse "1" *-- "0..*" StockMovement : Composition
    StockMovement --> MovementType
    WarehouseCLI "1" --> "1" Warehouse : Controls
```

### 3.2. Đặc tả chức năng CLI

| Phím | Chức năng | Đầu vào chính |
| :---: | :--- | :--- |
| `1` | Xem tồn kho hiện tại | Tiêu chí sắp xếp (`sku` / `name` / `quantity` / `value`) |
| `2` | Thêm mặt hàng mới | `sku` (*), `name` (*), `unit_price` (*), `quantity`, `min_stock`, `unit`, `note` |
| `3` | Nhập kho (Stock In) | `sku`, số lượng nhập (`> 0`), ghi chú |
| `4` | Xuất kho (Stock Out) | `sku`, số lượng xuất (`> 0`), ghi chú |
| `5` | Cảnh báo hàng sắp hết | Không cần nhập — hiển thị mặt hàng có `quantity <= min_stock` |
| `6` | Tìm kiếm mặt hàng | Từ khóa tìm theo SKU hoặc tên mặt hàng |
| `7` | Xem lịch sử xuất/nhập kho | Tùy chọn lọc theo SKU và loại giao dịch (`in` / `out`) |
| `8` | Xóa mặt hàng khỏi kho | `sku` + xác nhận `y/n` (có cảnh báo nếu còn tồn) |
| `0` | Thoát | Kết thúc vòng lặp CLI |

---

## 4. Cách chạy ứng dụng

Chạy trực tiếp từ thư mục gốc dự án:
```powershell
python "Month1_OOP basic\Week 1\sunday\warehouse_app\main.py"
```

Hoặc chạy theo dạng module từ thư mục `Month1_OOP basic/Week 1/sunday/`:
```powershell
python -m warehouse_app.main
```
