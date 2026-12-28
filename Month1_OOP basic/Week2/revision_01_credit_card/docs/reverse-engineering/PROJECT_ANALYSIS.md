# Phân tích dự án Console — CreditCard

## 1. Tổng quan và phạm vi

- **Ngày phân tích:** 28/12/2026.
- **Phạm vi:** toàn bộ ba file nguồn/tài liệu trong `Month1_OOP basic/Week2/revision_01_credit_card/`. Các đường dẫn nguồn bên dưới tính từ thư mục này.
- **Revision tham chiếu:** `b46cf00`. Phân tích nội dung working tree; tại thời điểm đọc, ba file trong phạm vi không có thay đổi so với Git. Repository có thay đổi sẵn ở các vị trí khác, không thuộc báo cáo.
- **Phương pháp:** đọc toàn bộ `credit_card.py`, `test_credit_card.py`, `README.md`; chạy bộ test hiện có, không chạy ví dụ `__main__`, không sửa mã ứng dụng.

**Đã xác minh:** đây là bài tập OOP Python mô phỏng thẻ tín dụng, có một lớp nghiệp vụ và một ví dụ in ra console. Không có menu, `input()`, service riêng, database hay kết nối ngân hàng. Mục tiêu là validation bằng property và bảo vệ bất biến `0 <= balance <= credit_limit` (`credit_card.py:1–5,23–138`; `README.md:3–5,16–31`).

## 2. Công nghệ và cấu trúc

| Công nghệ | Vai trò và bằng chứng |
| --- | --- |
| Python 3 | Type hints và `from __future__ import annotations` trong `credit_card.py:8–14`; không tìm thấy manifest khai báo phiên bản Python cụ thể trong phạm vi. |
| `re` | Kiểm tra toàn chuỗi số thẻ/hạn dùng bằng `fullmatch` (`credit_card.py:11,49,62`). |
| `datetime.date` | Lấy ngày hiện tại khi gán hạn dùng, đọc `is_expired`, chạy ví dụ (`credit_card.py:10,65–67,95–97,129–130`). |
| `unittest`, `unittest.mock` | Test và thay đồng hồ của module để kiểm tra mốc thời gian (`test_credit_card.py:3–5,17–24`). |

Các import quan sát được đều thuộc thư viện chuẩn. Không có dependency bên thứ ba hay công cụ build được khai báo trong thư mục phân tích.

```text
revision_01_credit_card/
├── README.md                         # Quy ước bài tập và lệnh chạy
├── credit_card.py                    # Helper, CreditCard và ví dụ console
├── test_credit_card.py               # 9 phương thức test
└── docs/reverse-engineering/
    └── PROJECT_ANALYSIS.md           # Báo cáo này
```

`__pycache__/` có sẵn được bỏ qua theo `.gitignore` ở gốc repository.

## 3. Kiến trúc và entry point

**Đã xác minh:** cấu trúc là một module nghiệp vụ nhỏ, có demo chung file. Chưa có cơ sở để gọi đây là MVC hay kiến trúc nhiều tầng. `CreditCard` không khai báo lớp cha tùy chỉnh, không dùng interface, mixin hoặc nhiều kế thừa (`credit_card.py:23–125`).

```mermaid
flowchart LR
    Demo["credit_card.py: __main__"] -->|"khởi tạo, charge, pay, đọc property"| Card["CreditCard"]
    Tests["test_credit_card.py: CreditCardTests"] -->|"import và kiểm tra"| Card
    Tests -->|"test runner, mock"| Unit["unittest / unittest.mock"]
    Card -->|"validation tiền"| Money["_positive_money"]
    Card -->|"kiểm tra định dạng"| Regex["re.fullmatch"]
    Card -->|"kiểm tra tháng hiện tại"| Clock["datetime.date.today"]
    Demo -->|"tạo hạn dùng tháng hiện tại"| Clock
    Demo -->|"hiển thị kết quả, lỗi giảm hạn mức"| Output["print / stdout"]
```

Các mũi tên biểu diễn lời gọi hoặc dependency; không biểu diễn tầng triển khai riêng.

| Quan hệ trong sơ đồ | Bằng chứng |
| --- | --- |
| Demo → `CreditCard`, đồng hồ và stdout | `credit_card.py:128–138` |
| Tests → lớp nghiệp vụ và thư viện test | `test_credit_card.py:3–24,26–126` |
| `CreditCard` → helper tiền | `credit_card.py:75–80,104–118` |
| `CreditCard` → regex và đồng hồ | `credit_card.py:44–68,92–97` |

### Luồng ví dụ console

`if __name__ == "__main__"` tại `credit_card.py:128` thực hiện tuần tự:

1. Lấy ngày hiện tại, tạo thẻ hạn dùng trong tháng hiện tại, hạn mức `10_000_000` VND.
2. `charge(2_000_000)` rồi `pay(500_000)`.
3. In đối tượng qua `__repr__`, sau đó in `available_credit`.
4. Thử giảm hạn mức xuống `1_000_000`; bắt `ValueError` và in thông báo từ chối, rồi kết thúc script.

**Suy luận từ mã, chưa chạy demo:** nếu tháng hiện tại không đổi giữa các lần đọc đồng hồ, dư nợ sau hai giao dịch là `1_500_000`, hạn mức còn lại `8_500_000`. Việc giảm hạn mức bị từ chối vì thấp hơn dư nợ; hạn mức vẫn là `10_000_000` (`credit_card.py:75–80,128–138`). Các lỗi ngoài khối `try` cuối không có handler riêng trong demo.

Lệnh có sẵn trong `README.md:33–40`, chạy từ gốc repository:

```powershell
python "Month1_OOP basic/Week2/revision_01_credit_card/credit_card.py"
python -m unittest discover -s "Month1_OOP basic/Week2/revision_01_credit_card" -v
```

## 4. Lớp và các khái niệm OOP

```mermaid
classDiagram
    class CreditCard {
        _card_number: str
        _expiry_date: str
        _credit_limit: int
        _balance: int
        card_number: str
        expiry_date: str
        credit_limit: int
        balance: int
        available_credit: int
        is_expired: bool
        masked_number: str
        __init__(card_number, expiry_date, credit_limit)
        charge(amount) None
        pay(amount) None
        __repr__() str
    }
```

Sơ đồ thể hiện một lớp thực tế, không có quan hệ kế thừa/composition giữa các lớp nghiệp vụ. Bốn trường có tiền tố `_` là backing attributes; bảy tên còn lại là property, không phải bảy trường lưu riêng (`credit_card.py:30–102`).

| Symbol | Trách nhiệm / điểm cần đọc | Bằng chứng |
| --- | --- | --- |
| `_positive_money(value, field)` | Dùng chung cho hạn mức, chi tiêu, trả nợ; loại `bool` trước vì `bool` cũng là một loại `int` trong Python. | `credit_card.py:14–20,75–80,104–118` |
| `CreditCard.__init__` | Đặt `_balance = 0`, sau đó gọi lần lượt setter số thẻ, hạn dùng, hạn mức. Không lặp validation. | `credit_card.py:30–37` |
| `card_number`, `expiry_date`, `credit_limit` | Property đọc/ghi có kiểm tra trước khi cập nhật. | `credit_card.py:39–80` |
| `balance` | Chỉ đọc qua public API; cập nhật bằng `charge`/`pay`. | `credit_card.py:82–85,104–118` |
| `available_credit`, `is_expired`, `masked_number` | Property chỉ đọc, tính từ dữ liệu hiện có khi truy cập. | `credit_card.py:87–102` |
| `charge`, `pay` | Kiểm tra toàn bộ điều kiện trước phép cộng/trừ dư nợ. Thành công trả `None`. | `credit_card.py:104–118` |
| `__repr__` | Biểu diễn thẻ với số đã che, hạn dùng, hạn mức và dư nợ. | `credit_card.py:120–125` |

**Ý nghĩa OOP:** lớp gom trạng thái thẻ và hành vi giao dịch; property quản lý truy cập dữ liệu; helper tái sử dụng validation theo DRY. Chưa có Strategy, Repository hoặc pattern nhiều lớp được triển khai. Type hints hỗ trợ mô tả hợp đồng; kiểm tra runtime đến từ `isinstance`, regex và các câu `if` thực tế.

## 5. Data model, validation và lưu trữ

| Trường / property | Dữ liệu và quy tắc thực tế | Bằng chứng |
| --- | --- | --- |
| `_card_number` → `card_number` | Chuỗi 16 chữ số ASCII. Nhận dạng liền hoặc 4 nhóm 4 chữ số dùng cùng dấu cách/gạch ngang; chuẩn hóa về dạng liền, giữ số 0 đầu. Không tự trim khoảng trắng. | `credit_card.py:44–51` |
| `_expiry_date` → `expiry_date` | Chuỗi `MM/YYYY`, tháng 01–12; từ chối tháng nhỏ hơn tháng hiện tại. Regex nhận năm 4 chữ số, sau đó so sánh `(year, month)`. | `credit_card.py:58–68` |
| `_credit_limit` → `credit_limit` | `int > 0`, loại `bool`; phải lớn hơn hoặc bằng dư nợ hiện tại. | `credit_card.py:14–20,75–80` |
| `_balance` → `balance` | `int`, ban đầu 0; chi tiêu làm tăng dư nợ, trả nợ làm giảm dư nợ. | `credit_card.py:33,82–85,104–118` |
| `available_credit` | `_credit_limit - _balance`; không lưu cache. | `credit_card.py:87–90` |
| `is_expired` | So sánh tháng hết hạn với tháng hiện tại ở mỗi lần đọc. Thẻ dùng được hết tháng hết hạn. | `credit_card.py:92–97` |
| `masked_number` | Chuỗi che mọi chữ số trừ 4 số cuối; getter `card_number` vẫn trả đủ số. | `credit_card.py:39–42,99–102` |

**Đã xác minh:** mọi dữ liệu nằm trong bộ nhớ của từng instance. Không có file I/O, serialization, database, lịch sử giao dịch hoặc CRUD dạng kho dữ liệu. **ERD không áp dụng** vì không có mô hình quan hệ lưu trữ. Đối tượng không tự khôi phục trạng thái sau khi tiến trình kết thúc (`credit_card.py:30–125`).

Các bất biến được duy trì khi sử dụng public API:

- `credit_limit > 0`, `0 <= balance <= credit_limit`, vì các thao tác kiểm tra giới hạn trước khi ghi.
- `available_credit >= 0` là hệ quả của bất biến trên.
- Sai kiểu tiền/số thẻ/hạn dùng gây `TypeError`; sai định dạng, số tiền không dương, quá hạn hoặc vượt giới hạn gây `ValueError`.
- Setter hoặc giao dịch bị từ chối giữ nguyên dữ liệu của instance đã khởi tạo. Constructor không hợp lệ ném lỗi và không trả về instance dùng được.
- Gán các property chỉ đọc gây `AttributeError`; chúng cũng không có setter/deleter công khai.

Bằng chứng: `credit_card.py:14–20,30–118`; test xác nhận các nhánh chính tại `test_credit_card.py:34–126`.

## 6. Luồng nghiệp vụ chính

### Khởi tạo và cập nhật thuộc tính

Constructor gọi lại setter theo thứ tự số thẻ → hạn dùng → hạn mức sau khi tạo dư nợ bằng 0. Các setter xác minh kiểu/giá trị, rồi mới gán backing attribute. Cập nhật hạn dùng có thể làm thẻ hết hạn trở lại còn hạn nếu gán tháng hiện tại hoặc tương lai; không tạo đối tượng mới (`credit_card.py:30–80`; `test_credit_card.py:55–67,117–126`).

### Chi tiêu và trả nợ

Sơ đồ dưới đây là luồng suy ra từ mã, không phải bản ghi thực thi demo:

```mermaid
flowchart TD
    Start["Gọi charge(amount) hoặc pay(amount)"] --> Money["_positive_money(amount, 'amount')"]
    Money --> Type{"int và không phải bool?"}
    Type -->|"Không"| TypeErrorNode["TypeError; giữ nguyên dư nợ"]
    Type -->|"Có"| Positive{"amount > 0?"}
    Positive -->|"Không"| ValueErrorNode["ValueError; giữ nguyên dư nợ"]
    Positive -->|"Có"| Operation{"Phương thức?"}
    Operation -->|"charge"| Expired{"is_expired?"}
    Expired -->|"Có"| ValueErrorNode
    Expired -->|"Không"| Available{"amount <= available_credit?"}
    Available -->|"Không"| ValueErrorNode
    Available -->|"Có"| Charge["_balance += amount; trả None"]
    Operation -->|"pay"| Balance{"amount <= _balance?"}
    Balance -->|"Không"| ValueErrorNode
    Balance -->|"Có"| Pay["_balance -= amount; trả None"]
```

| Bước / nhánh | Bằng chứng |
| --- | --- |
| Kiểm tra kiểu và tiền dương trước các nhánh nghiệp vụ | `credit_card.py:14–20,106,115` |
| `charge`: kiểm tra hết hạn → hạn mức còn lại → tăng dư nợ | `credit_card.py:104–111`; `is_expired` ở `92–97` |
| `pay`: kiểm tra dư nợ → giảm dư nợ; không kiểm tra hết hạn | `credit_card.py:113–118` |
| Nhánh lỗi không ghi `_balance` | Phép ghi nằm sau các `raise` tại `credit_card.py:106–118` |

Các trường hợp biên đáng chú ý:

- Chi tiêu đúng toàn bộ hạn mức còn lại được chấp nhận; lần chi tiếp theo bị từ chối.
- Trả đúng toàn bộ dư nợ đưa `balance` về 0; trả vượt nợ hoặc trả 0 bị từ chối.
- Hạn mức mới bằng dư nợ được chấp nhận nếu vẫn dương; thấp hơn dư nợ bị từ chối.
- Khi sang tháng sau hạn dùng, `charge` thất bại nhưng `pay` vẫn được phép.

Bằng chứng: `credit_card.py:75–118`; `test_credit_card.py:55–104`.

## 7. Kiểm thử và mức độ xác minh

Đã chạy từ gốc repository:

```powershell
python -B -m unittest discover -s "Month1_OOP basic/Week2/revision_01_credit_card" -v
```

**Kết quả ngày 28/12/2026: 9 tests, tất cả PASS.** `-B` ngăn ghi bytecode khi kiểm thử. Số 9 là số phương thức `test_*`; nhiều phương thức có thêm các trường hợp `subTest`.

| Nhóm kiểm tra | Symbol trong `test_credit_card.py` |
| --- | --- |
| Ba dạng số thẻ, số 0 đầu, che số trong `repr` | `test_number_formats_and_leading_zero` (26–32) |
| Sai độ dài, ký tự Unicode, phân cách, kiểu số thẻ; giữ giá trị cũ | `test_invalid_numbers_keep_old_value` (34–43) |
| Sai định dạng, tháng, kiểu hoặc hạn dùng đã qua | `test_invalid_expiry_keeps_old_value` (45–53) |
| Cuối tháng, chuyển năm, trả nợ khi hết hạn, gia hạn | `test_expiry_at_month_end_and_new_year` (55–67) |
| Tháng 2 năm nhuận | `test_leap_february` (69–74) |
| Chạm hạn mức, giảm hạn mức bị từ chối, tăng hạn mức, trả hết nợ | `test_limit_boundary_and_rejected_changes` (76–89) |
| Tiền 0/âm, bool, float, chuỗi, None, NaN/inf; không đổi trạng thái | `test_invalid_money_does_not_change_state` (91–104) |
| Property chỉ đọc, cấm xóa các property được kiểm tra, hai thẻ độc lập | `test_read_only_and_independent_cards` (106–115) |
| Constructor dùng cùng validation | `test_constructor_uses_same_validation` (117–126) |

`setUp()` patch `credit_card.date`, đăng ký cleanup và cố định `today()` là 17/12/2026. Một số test đổi ngày mock để kiểm tra chuyển tháng/năm; chúng không phụ thuộc ngày chạy thực tế (`test_credit_card.py:18–24,55–74`).

**Giới hạn xác minh:** không đo coverage dòng/nhánh; không chạy demo console hoặc kiểm tra nguyên văn toàn bộ stdout. Không tìm thấy `mmdc` trong PATH; các sơ đồ Mermaid được soát thủ công về cú pháp và đối chiếu với mã, chưa xác minh bằng renderer. Lệnh test PASS chỉ xác nhận bộ test hiện có trong môi trường hiện tại.

## 8. Giới hạn thiết kế và hướng luyện tập

### Phát hiện từ mã

| Phát hiện | Ý nghĩa và bằng chứng |
| --- | --- |
| Backing attributes dùng quy ước `_`, không có cơ chế chặn sửa trực tiếp | Code gọi bên ngoài có thể gán `_balance`, `_credit_limit` để phá bất biến; sự bảo vệ hiện tại thuộc public API (`credit_card.py:30–118`). |
| `card_number` và `expiry_date` vẫn có setter sau khởi tạo | Một instance có thể đổi số thẻ hoặc được gia hạn. Chưa có quy tắc khóa danh tính thẻ sau giao dịch (`credit_card.py:44–68`; test gia hạn ở `test_credit_card.py:66–67`). |
| Đồng hồ được gọi trực tiếp ở nhiều vị trí | Kết quả hạn dùng thay đổi theo tháng thực tế; các test phải patch symbol `date` của module (`credit_card.py:65,96,129`; `test_credit_card.py:20–23`). |
| Không có lưu trữ hoặc nhật ký giao dịch | Chỉ giữ dư nợ tổng, không thể truy vấn lịch sử từ API hiện tại (`credit_card.py:30–125`). |
| Che số chỉ ở `masked_number`/`repr` | Getter và backing attribute vẫn chứa số đầy đủ; đây không phải cơ chế mã hóa hay bảo vệ lưu trữ (`credit_card.py:39–51,99–102,120–125`). |
| Quy tắc mô hình được giới hạn chủ động | Chỉ nhận 16 chữ số, tiền nguyên VND; không kiểm tra Luhn, ngân hàng, lãi hay phí (`credit_card.py:1–5,14–20,104–118`; `README.md:30–31`). |

Các điểm trên mô tả phạm vi hiện tại, không đồng nghĩa mọi điểm đều là lỗi cần sửa trong bài tập này.

### Đề xuất, chưa áp dụng

1. Khi luyện test sâu hơn, thêm kiểm tra cập nhật hạn mức bằng dư nợ dương nhưng thấp hơn hạn mức cũ, và kiểm tra trạng thái sau `TypeError` ở setter số thẻ/hạn dùng. Mã hiện tại có nhánh xử lý, nhưng các tình huống này chưa được assert đầy đủ (`test_credit_card.py:41–43,52–53,76–89`).
2. Nếu quy tắc thời gian mở rộng, cân nhắc truyền nguồn ngày hiện tại qua một điểm chung để giảm phụ thuộc vào patch; hiện tại `patch.object` đã đủ cho phạm vi nhỏ.
3. Nếu mở rộng thành ứng dụng quản lý nhiều thẻ, xác định trước quy tắc đổi danh tính thẻ và nhu cầu lịch sử/lưu trữ; chỉ thêm tầng dịch vụ hoặc lưu trữ khi có use case cụ thể.

## 9. Thứ tự đọc để ôn OOP

1. [README.md](../../README.md): nắm hợp đồng trước khi xem cách cài đặt.
2. [credit_card.py](../../credit_card.py), `_positive_money` và `CreditCard.__init__`: hiểu tái sử dụng validation.
3. Các setter và property chỉ đọc: phân biệt dữ liệu lưu với dữ liệu suy ra.
4. `charge`/`pay`: đối chiếu từng điều kiện với bất biến và sơ đồ luồng.
5. [test_credit_card.py](../../test_credit_card.py), `setUp` và các `test_*`: xem cách kiểm tra giá trị biên, đồng hồ và trạng thái sau lỗi.
6. Cuối cùng đọc khối `__main__` để nối các hành vi thành ví dụ console.
