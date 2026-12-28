# Chọn độ sâu phân tích

Áp dụng một chế độ chính. Tôn trọng yêu cầu bổ sung, ví dụ “Learning kèm bảng quyết định” hoặc “Advanced gói trong một file”. Giữ cùng một bộ quy tắc nghiệp vụ khi chuyển chế độ. Giữ ID cũ khi mở rộng.

## Learning · học qua bài tập

- Chọn theo từ khóa Learning, học từng bước, tự code, gợi ý. Điều chỉnh ngôn ngữ theo trình độ. Giải thích thuật ngữ lần đầu bằng một hành động cụ thể trong bài.
- Mở đầu bằng một phiên console mẫu ngắn có dữ liệu vào, phản hồi dự kiến và thay đổi trạng thái. Đánh dấu phần minh họa tự chọn.
- Chia theo các mốc chạy được. Mỗi mốc cần có mục tiêu kiến thức, việc người học tự làm, một gợi ý nhỏ, lỗi hay mắc, cách tự kiểm tra với đầu vào và kết quả cụ thể. Mốc sau dùng kết quả mốc trước. Mỗi ca tự kiểm tra chỉ được đòi hành vi đã học tính đến mốc đó. Tách ca nghiệm thu toàn chương trình khỏi ca thử từng mốc.
- Đặt ít nhất một câu hỏi tự kiểm tra về một nhánh lỗi hoặc giá trị biên. Tách gợi ý khỏi đáp án. Không cung cấp lời giải hoàn chỉnh. Chỉ dùng giả mã ngắn khi hữu ích và được phép.
- Giải thích một lựa chọn cấu trúc bằng một thay đổi yêu cầu giả định. Ví dụ, tách hàm tính phí khỏi đọc bàn phím để kiểm tra với ba giá trị biên. Không ép bài toán nhỏ phải có hệ thống lớp.
- Giữ đủ phần cốt lõi trong một ghi chú ngắn, ưu tiên một luồng Mermaid, một bảng ca thử và các mốc tự làm. Kết thúc bằng hành động đầu tiên người học có thể thực hiện.

## Standard · kế hoạch triển khai

- Dùng mặc định. Bao quát yêu cầu, tiêu chí nghiệm thu, dữ liệu, quy tắc, tác nhân và luồng chính, thay thế, ngoại lệ. Cho mỗi nhánh quan trọng một kết quả quan sát được.
- Chọn cấu trúc tối giản. Vẽ sơ đồ quy trình và thêm sơ đồ cho quan hệ lớp, tương tác hoặc trạng thái nếu giúp quyết định thiết kế.
- Chia task theo tính năng có thể kiểm chứng. Chỉ rõ thành phần dự kiến, phụ thuộc, đầu ra, ca kiểm tra và điều kiện hoàn tất. Kèm bảng truy vết gọn hoặc đặt mã liên kết ngay trong các bảng.
- Với nhiều chức năng, nhóm theo mốc có thể demo độc lập. Duy trì danh sách vấn đề mở và các phần bị ảnh hưởng.

## Advanced · kiểm tra thiết kế và độ bao phủ

Thực hiện toàn bộ Standard và các bước sau. Với kỹ thuật không phù hợp, giải thích ngắn lý do bỏ qua.

1. Phân tích bất biến và chuyển trạng thái hợp lệ/không hợp lệ. Lập bảng quyết định cho nghiệp vụ cốt lõi, kể cả trường hợp chỉ có một điều kiện. Xét thứ tự báo lỗi khi nhiều điều kiện cùng sai.
2. So sánh hai phương án thiết kế khả thi theo độ phức tạp, thay đổi dự kiến và khả năng kiểm thử. Ghi quyết định cùng hệ quả. Đánh giá từng nguyên tắc SOLID ở phần có ý nghĩa, chỉ ra tình huống cụ thể. Đánh giá ít nhất một Design Pattern theo vấn đề nó giải quyết, chi phí và lý do chọn hoặc loại. Ưu tiên hàm thuần hoặc lớp nhỏ khi đủ.
3. Xác định ranh giới I/O và điểm thay thế cho đồng hồ, ID, file, stdin/stdout khi có. Mô tả lỗi giữa các bước, tính nhất quán, khả năng phục hồi, rủi ro và cách kiểm chứng. Đánh dấu giải pháp kỹ thuật là đề xuất.
4. Lập kế hoạch TDD theo từng lát chức năng. Red nêu tên test và lý do dự kiến thất bại. Green nêu hành vi nhỏ nhất cần đạt. Refactor nêu cải tiến, bất biến được giữ và nhóm hồi quy cần chạy. Gắn TC, TASK và cấp test. Chưa chạy test.
5. Tạo ma trận truy vết đầy đủ hai chiều. Đếm riêng yêu cầu có ca đã thiết kế và quy tắc có ca đã thiết kế trên tổng đã xác nhận, liệt kê khoảng trống, không tính các giả định. Mẫu số 0 thì ghi “không áp dụng”. Đây là độ bao phủ kế hoạch, không phải code coverage.
6. Đánh giá thiết kế bằng một thay đổi giả định, liệt kê thành phần và ca hồi quy chịu ảnh hưởng. Nêu điều kiện sẵn sàng triển khai, rủi ro còn lại, quyết định cần chốt và việc có thể làm ngay.
