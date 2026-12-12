# Todo App — Hệ thống Quản lý Todo List (`Task`, `TaskList`, `TaskFilter`)

**Bài tập ôn luyện 1 (Week 1 — Sunday):** Hệ thống quản lý công việc có trạng thái vòng đời (`TaskStatus`), mức độ ưu tiên (`Priority`), bộ lọc tổ hợp linh hoạt (`TaskFilter`) và giao diện dòng lệnh (`TodoCLI`), áp dụng trọn vẹn các nguyên lý OOP từ **Chương 1 (`OOP Design.md`)** và **Chương 2 (`Class.md`)**.

---

## 1. Cấu trúc dự án

```text
todo_app/
├── __init__.py               # Export công khai Task, TaskList, TaskStatus, Priority, filters, TodoCLI
├── main.py                   # Điểm vào (entry point) khởi chạy ứng dụng CLI
├── README.md                 # Đặc tả kỹ thuật (Specifications), UML & Business Rules
├── models/                   # Tầng mô hình miền (Domain Models)
│   ├── __init__.py
│   ├── enums.py              # Enum TaskStatus & Priority (IntEnum có thứ tự so sánh tự nhiên)
│   ├── task.py               # Thực thể Task (trạng thái, chuyển đổi vòng đời, cập nhật nguyên tử)
│   └── task_list.py          # Lớp quản lý TaskList (Composition chứa _tasks, sắp xếp, lọc, thống kê)
├── filters/                  # Tầng bộ lọc (Specification Pattern — OCP / LSP / DIP / ISP)
│   ├── __init__.py
│   ├── base.py               # Giao diện trừu tượng TaskFilter(ABC) & tổ hợp &, |, ~
│   └── specifications.py     # Các bộ lọc cụ thể (Status, Priority, Keyword, Tag, Overdue, DueBefore)
├── ui/                       # Tầng giao diện dòng lệnh (Presentation — SRP)
│   ├── __init__.py
│   └── cli.py                # TodoCLI tương tác dòng lệnh
└── utils/                    # Tầng tiện ích dùng chung
    ├── __init__.py
    └── validators.py         # Kiểm tra hợp lệ tiêu đề, ID, nhãn (tags) và ngày hạn YYYY-MM-DD
```

---

## 2. Quy tắc nghiệp vụ (Business Rules)

### 2.1. Quy tắc thực thể `Task` (`models/task.py` & `models/enums.py`)
| Mã | Quy tắc | Hành vi khi vi phạm |
| :--- | :--- | :--- |
| **BR-01** | **Tiêu đề (`title`) bắt buộc:** Không được rỗng hoặc chỉ chứa khoảng trắng; tự động `strip()`. | Ném `ValueError`. |
| **BR-02** | **Mã công việc (`task_id`):** Số nguyên dương (`> 0`), chỉ đọc sau khi khởi tạo và do `TaskList` tự động cấp phát tăng dần từ `1`. | Ném `ValueError` / `TypeError`. |
| **BR-03** | **Độ ưu tiên (`Priority`):** Gồm 4 mức theo thứ tự tăng dần: `LOW (1) < MEDIUM (2) < HIGH (3) < URGENT (4)` (mặc định `MEDIUM`). | Ném `TypeError` / `ValueError`. |
| **BR-04** | **Trạng thái mặc định & đóng gói:** Mọi `Task` mới khởi tạo đều ở trạng thái `TODO`. Trạng thái `_status` chỉ được thay đổi qua các phương thức nghiệp vụ hợp lệ. | — |
| **BR-05** | **Chuyển đổi trạng thái hợp lệ:** `start()` (`TODO -> IN_PROGRESS`); `complete()` (`TODO/IN_PROGRESS -> DONE`, ghi nhận `completed_at`); `cancel()` (`TODO/IN_PROGRESS -> CANCELLED`); `reopen()` (`DONE/CANCELLED -> TODO`, xóa `completed_at`). | Ném `ValueError`. |
| **BR-06** | **Ngày hạn (`due_date`) & quá hạn:** Tùy chọn, nhập theo định dạng ISO `YYYY-MM-DD`. `is_overdue()` trả về `True` khi `due_date < hôm nay` và trạng thái chưa phải `DONE`/`CANCELLED`. | Ném `ValueError` nếu sai định dạng ngày. |
| **BR-07** | **Nhãn (`tags`):** Tự chuẩn hóa về chữ thường, loại bỏ trùng lặp, không chứa dấu phẩy `,`. Thuộc tính `tags` trả về `tuple` bất biến đã sắp xếp. | Ném `ValueError` / `LookupError`. |
| **BR-08** | **Cập nhật nguyên tử (`Task.update`):** Kiểm tra hợp lệ toàn bộ trường trước khi ghi; nếu có lỗi thì giữ nguyên trạng thái cũ. | Ném `ValueError` / `TypeError`. |

### 2.2. Quy tắc quản lý `TaskList` & Bộ lọc `TaskFilter`
| Mã | Quy tắc | Hành vi khi vi phạm |
| :--- | :--- | :--- |
| **BR-09** | **Tên danh sách (`name`) bắt buộc:** Không được rỗng (mặc định `"Danh sách công việc"`). | Ném `ValueError`. |
| **BR-10** | **Tồn tại trước khi thao tác:** `get_task`, `update_task`, `remove_task` và các thao tác chuyển trạng thái yêu cầu `task_id` tồn tại trong `TaskList`. | Ném `LookupError`. |
| **BR-11** | **Đóng gói danh sách nội bộ:** `_tasks` và `_next_id` là nội bộ (`_non_public`); `list_tasks()` và `filter_tasks()` luôn trả về danh sách mới. | — |
| **BR-12** | **Sắp xếp hợp lệ:** Hỗ trợ `sort_by` gồm `'id'`, `'priority'` (giảm dần độ ưu tiên, gần hạn nhất trước), `'due_date'` (có hạn trước, không hạn sau), `'status'`, `'title'`. | Ném `ValueError`. |
| **BR-13** | **Tổ hợp bộ lọc (`TaskFilter`):** Mọi bộ lọc kế thừa `TaskFilter` đều kết hợp được bằng toán tử `&` (AND), `|` (OR) và `~` (NOT) mà không cần sửa `TaskList`. | Ném `TypeError` nếu truyền đối tượng không phải `TaskFilter`. |

### 2.3. Quy tắc giao diện CLI (`ui/cli.py`)
- **BR-14 (Giữ nguyên khi sửa):** Nhấn `Enter` để giữ nguyên trường cũ; nhập `-` tại ô Ngày hạn để xóa ngày hạn.
- **BR-15 (Xác nhận trước khi xóa):** Yêu cầu xác nhận tường minh `y` trước khi xóa công việc.
- **BR-16 (Thoát an toàn):** Hỗ trợ thoát bằng phím `0`, `Ctrl+C` (`KeyboardInterrupt`) hoặc `EOF` (`EOFError`).

---

## 3. Đặc tả thiết kế (Specifications)

### 3.1. Sơ đồ lớp UML

```mermaid
classDiagram
    class TaskStatus {
        <<enumeration>>
        TODO
        IN_PROGRESS
        DONE
        CANCELLED
    }

    class Priority {
        <<enumeration>>
        LOW = 1
        MEDIUM = 2
        HIGH = 3
        URGENT = 4
    }

    class Task {
        -_task_id: int
        +title: str
        +description: str
        +priority: Priority
        +due_date: date | None
        -_status: TaskStatus
        -_tags: set~str~
        +start() None
        +complete() None
        +cancel() None
        +reopen() None
        +update(...) None
        +is_overdue() bool
    }

    class TaskList {
        +name: str
        -_tasks: dict~int, Task~
        -_next_id: int
        +add_task(...) Task
        +get_task(task_id: int) Task
        +update_task(task_id: int, ...) Task
        +remove_task(task_id: int) Task
        +filter_tasks(task_filter: TaskFilter, sort_by: str) list~Task~
        +list_tasks(sort_by: str) list~Task~
        +summary() dict~TaskStatus, int~
    }

    class TaskFilter {
        <<abstract>>
        +matches(task: Task) bool*
        +__and__(other: TaskFilter) TaskFilter
        +__or__(other: TaskFilter) TaskFilter
        +__invert__() TaskFilter
    }

    class StatusFilter
    class PriorityFilter
    class KeywordFilter
    class TagFilter
    class OverdueFilter
    class DueBeforeFilter

    class TodoCLI {
        -_task_list: TaskList
        +run() None
    }

    TaskList "1" *-- "0..*" Task : Composition
    Task --> TaskStatus
    Task --> Priority
    TaskList ..> TaskFilter : DIP
    TaskFilter <|-- StatusFilter
    TaskFilter <|-- PriorityFilter
    TaskFilter <|-- KeywordFilter
    TaskFilter <|-- TagFilter
    TaskFilter <|-- OverdueFilter
    TaskFilter <|-- DueBeforeFilter
    TodoCLI "1" --> "1" TaskList : Controls
```

### 3.2. Sơ đồ chuyển đổi trạng thái `Task`

```mermaid
stateDiagram-v2
    [*] --> TODO
    TODO --> IN_PROGRESS : start()
    TODO --> DONE : complete()
    TODO --> CANCELLED : cancel()
    IN_PROGRESS --> DONE : complete()
    IN_PROGRESS --> CANCELLED : cancel()
    DONE --> TODO : reopen()
    CANCELLED --> TODO : reopen()
```

### 3.3. Đặc tả chức năng CLI

| Phím | Chức năng | Đầu vào chính |
| :---: | :--- | :--- |
| `1` | Xem tất cả công việc | Tiêu chí sắp xếp (`id` / `priority` / `due_date` / `status` / `title`) |
| `2` | Thêm công việc mới | `title` (*), `description`, `priority`, `due_date`, `tags` |
| `3` | Cập nhật trạng thái | `task_id` + hành động (`start` / `complete` / `cancel` / `reopen`) |
| `4` | Chỉnh sửa thông tin | `task_id` + các trường cần sửa (`Enter` giữ nguyên, `-` xóa hạn) |
| `5` | Lọc công việc tổ hợp | Kết hợp trạng thái, độ ưu tiên tối thiểu, từ khóa, nhãn, quá hạn |
| `6` | Xem thống kê | Không cần nhập — hiển thị số lượng từng trạng thái và số việc quá hạn |
| `7` | Xóa công việc | `task_id` + xác nhận `y/n` |
| `0` | Thoát | Kết thúc vòng lặp CLI |

---

## 4. Cách chạy ứng dụng

Chạy trực tiếp từ thư mục gốc dự án:
```powershell
python "Month1_OOP basic\Week 1\sunday\todo_app\main.py"
```

Hoặc chạy theo dạng module từ thư mục `Month1_OOP basic/Week 1/sunday/`:
```powershell
python -m todo_app.main
```
