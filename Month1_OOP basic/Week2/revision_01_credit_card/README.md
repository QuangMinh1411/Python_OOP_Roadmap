# Bài tập ôn luyện 1 — CreditCard

Thiết kế lớp thẻ tín dụng có kiểm tra số thẻ, tháng hết hạn và hạn mức tín dụng.
`credit_card.py` là lời giải tham khảo có ví dụ chạy; `test_credit_card.py` kiểm tra
các đầu vào sai, các trường hợp biên và trạng thái sau thao tác thất bại.

## Kiến thức ôn luyện

- [Tuesday — Khi nào dùng OOP](../tuesday/when_to_use_object_oriented_programming.md),
  mục 5.1–5.4: gom dữ liệu và hành vi liên quan thành lớp; dùng property và DRY.
- [Wednesday — Metaclasses and Attributes](../wednesday/metaclasses_and_attributes.md),
  Item 44: dùng setter để validation, getter nhanh và không thay đổi trạng thái.
- Ba trường có quy tắc kiểm tra khác nhau nên dùng `@property` riêng. Có thể luyện
  descriptor ở bài mở rộng khi cần tái sử dụng cùng quy tắc cho nhiều lớp.

## Yêu cầu và quy ước của bài tập

| Thành phần | Quy tắc |
| --- | --- |
| `card_number` | Chuỗi 16 chữ số ASCII; nhận dạng liền, `0000 1111 2222 3333` hoặc `0000-1111-2222-3333`. Bốn nhóm phải dùng cùng dấu phân cách. Lưu dạng liền để giữ số 0 đầu. |
| `expiry_date` | Chuỗi đúng `MM/YYYY`, tháng 01–12; từ chối tháng đã qua khi khởi tạo hoặc cập nhật. Thẻ còn dùng được đến hết tháng này. |
| `credit_limit` | Số nguyên VND > 0, không nhận `bool`, `float`, chuỗi; không được giảm xuống dưới dư nợ. |
| `balance` | Dư nợ ban đầu bằng 0, chỉ đọc. Luôn giữ `0 <= balance <= credit_limit`. |
| `available_credit` | Property chỉ đọc, bằng `credit_limit - balance`. |
| `is_expired` | Property chỉ đọc, kiểm tra theo ngày hiện tại mỗi lần truy cập. |
| `charge(amount)` | Chi tiêu số nguyên VND > 0; chặn thẻ hết hạn và chi tiêu vượt hạn mức còn lại. |
| `pay(amount)` | Trả nợ số nguyên VND > 0, không vượt dư nợ; vẫn cho trả khi thẻ hết hạn. |
| Ngoại lệ | `TypeError` cho sai kiểu; `ValueError` cho sai định dạng/giá trị. Thao tác bị từ chối phải giữ nguyên trạng thái. |

Đây là mô hình học tập với quy tắc số thẻ 16 chữ số, không kiểm tra Luhn hay xác
nhận thẻ thực. `repr` che số thẻ; `card_number` vẫn cho đọc giá trị đầy đủ.

## Cách chạy

Từ thư mục gốc dự án, trong PowerShell:

```powershell
python "Month1_OOP basic/Week2/revision_01_credit_card/credit_card.py"
python -m unittest discover -s "Month1_OOP basic/Week2/revision_01_credit_card" -v
```

Ví dụ để tự làm trước khi xem lời giải:

1. Viết `__init__` và ba property có setter, tái sử dụng validation lúc khởi tạo.
2. Thêm dư nợ chỉ đọc cùng `charge()` và `pay()` để giữ bất biến trạng thái.
3. Chạy các kiểm tra, đặc biệt gán sai phải giữ giá trị cũ và hai thẻ phải độc lập.
4. Giải thích vì sao `available_credit` và `is_expired` không nên dùng cache.

Các kiểm tra mốc thời gian cố định ngày hiện tại bằng mock để bài vẫn chạy được
khi đổi tháng/năm; có kiểm tra tháng 2 năm nhuận và chuyển năm.
