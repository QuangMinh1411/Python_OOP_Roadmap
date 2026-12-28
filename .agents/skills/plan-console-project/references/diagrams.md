# Vẽ sơ đồ trong Markdown

Chọn sơ đồ theo câu hỏi cần trả lời. Mỗi khối dùng hàng rào mermaid riêng, có tiêu đề và dẫn chiếu UC/BR tương ứng trong phần văn bản. Dùng tên nút ASCII ổn định, nhãn tiếng Việt trong dấu nháy kép, tối đa khoảng 5 nút mỗi hàng. Chia sơ đồ lớn theo use case.

- Ai làm gì? Dùng flowchart nhóm actor và chức năng, ghi rõ đây là sơ đồ chức năng mô phỏng use case.
- Điều gì xảy ra khi nhập sai? Dùng flowchart TD cho rẽ nhánh, quay lại, lỗi, kết thúc. Đặt nhãn Có/Không đúng chiều, mọi nhánh đều có đích.
- Đối tượng nào giữ dữ liệu? Dùng classDiagram cho OOP có ý nghĩa. Phân biệt sở hữu, liên kết, phụ thuộc tạm và kế thừa. Không tự gán bội số hoặc composition.
- Ai gọi ai? Dùng sequenceDiagram cho tương tác từ người dùng đến logic, I/O và phản hồi. Dùng alt/else cho lỗi có tác động khác nhau. Chỉ báo thành công sau khi lưu thành công nếu bắt buộc lưu.
- Chuyển trạng thái nào hợp lệ? Dùng stateDiagram-v2 cho vòng đời một thực thể. Phân biệt trạng thái lưu và trạng thái tính theo thời gian.
- Dữ liệu liên hệ thế nào? Dùng erDiagram khi có mô hình quan hệ rõ. Với JSON, dùng bảng schema hoặc ví dụ cấu trúc nếu phù hợp hơn. Không tự thêm CSDL.
- Module phụ thuộc theo chiều nào? Dùng flowchart cho kiến trúc. Chỉ dùng gantt khi có dữ liệu lịch và người dùng cần.

Ví dụ cú pháp cho một menu có quyền hủy. Điều chỉnh theo đề thực tế.

```mermaid
flowchart TD
    A["Nhập lựa chọn"] --> B{"Yêu cầu thoát?"}
    B -->|Có| C["Kết thúc"]
    B -->|Không| D{"Lựa chọn hợp lệ?"}
    D -->|Không| E["Báo lỗi"]
    E --> A
    D -->|Có| F["Xử lý và in kết quả"]
    F --> A
```

Đối chiếu thứ tự, luồng lỗi và cập nhật dữ liệu với đặc tả. Khi có công cụ xác thực Mermaid cục bộ phù hợp, có thể dùng để kiểm tra cú pháp trong phạm vi được phép. Nếu chỉ rà thủ công, ghi rõ chưa render. Không gửi nội dung dự án lên dịch vụ bên ngoài.
