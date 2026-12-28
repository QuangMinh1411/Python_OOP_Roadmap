# [Tên dự án] · Kế hoạch [chế độ]

**Nền tảng** [ngôn ngữ, ràng buộc]  
**Đầu vào** [nguồn, phạm vi, phần còn thiếu]  
**Mục tiêu** [người dùng làm được gì và quan sát được gì]

## 01 · Yêu cầu và nghiệp vụ

Nêu tác nhân, phạm vi, phần loại trừ và ràng buộc. Dẫn nguồn từng yêu cầu bằng vị trí tài liệu hoặc ý cụ thể của người dùng.

| ID | Hành vi hoặc giới hạn | Nguồn và trạng thái | Tiêu chí nghiệm thu có thể quan sát |
|---|---|---|---|
| FR-01 | … | … | AC-01 · Cho trước … Khi … Thì … |

| ID | Điều kiện | Quyết định và hậu quả | Nguồn | FR |
|---|---|---|---|---|
| BR-01 | … | … | … | FR-01 |

| ID | Điểm chưa rõ hoặc giả định | Phương án và tác động | Việc bị chặn |
|---|---|---|---|
| Q-01 | … | … | … |

### UC-01 · [Tên thao tác]

- Tác nhân, kích hoạt, tiền điều kiện và dữ liệu vào.
- Luồng chính theo thứ tự, chỉ rõ bước áp dụng BR.
- Nhánh thay thế và ngoại lệ gắn với số bước, đường quay lại hoặc thoát.
- Hậu điều kiện thành công và thất bại, dữ liệu thay đổi và dữ liệu được giữ.

## 02 · Thiết kế dự kiến

Mô tả hợp đồng console và ví dụ một phiên làm việc. Vẽ luồng Mermaid. Mô tả quan hệ, trách nhiệm, nơi kiểm tra quy tắc và lưu trữ.

| Dữ liệu | Kiểu và đơn vị | Hợp lệ | Vòng đời hoặc nơi lưu |
|---|---|---|---|
| … | … | … | … |

| File hoặc module | Trách nhiệm | Hàm hoặc phương thức dự kiến | Dữ liệu trả về và lỗi |
|---|---|---|---|
| … | … | … | … |

## 03 · Kế hoạch thực hiện

| Task | Mục tiêu và bước làm | File dự kiến | Phụ thuộc | FR/BR | TC và điều kiện hoàn tất |
|---|---|---|---|---|---|
| TASK-01 | … | … | … | … | … |

Nêu thứ tự demo, trạng thái việc chưa làm, phần đang chờ quyết định và hành động đầu tiên.

## 04 · Thiết kế kiểm thử

| TC | Mức và ưu tiên | Liên kết | Trạng thái đầu | Input và thao tác | Output và trạng thái cuối | Tình trạng |
|---|---|---|---|---|---|---|
| TC-01 | … | … | … | … | … | Chưa chạy |

Nêu cách chuẩn bị dữ liệu, cách kiểm tra sau thao tác, cách cô lập và khôi phục nếu cần.

## 05 · Truy vết và đánh giá

| FR hoặc NFR | BR | UC | AC | Thành phần dự kiến | TASK | TC | Khoảng trống |
|---|---|---|---|---|---|---|---|
| … | … | … | … | … | … | … | … |

Kết luận việc có thể bắt đầu, quyết định còn mở và giới hạn kiểm chứng.
