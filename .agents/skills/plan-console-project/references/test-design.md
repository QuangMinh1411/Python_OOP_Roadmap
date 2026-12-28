# Từ quy tắc đến test case

## Lập bảng quyết định

1. Chọn một thao tác. Tách điều kiện, hành động và dữ liệu dẫn xuất. Dùng tên điều kiện khẳng định và giới hạn có đơn vị.
2. Liệt kê tổ hợp khả thi. Gộp khi các điều kiện không ảnh hưởng kết quả, đánh dấu bằng “–”. Giải thích tổ hợp bất khả thi. Nếu số tổ hợp quá lớn, tách thành các nhóm và công bố phần chưa xét.
3. Khi có nhiều lỗi đồng thời, tách quyết định có cho phép hay không khỏi quyết định thông báo nào hiện trước. Không đoán ưu tiên.
4. Đưa mỗi dòng kết quả khả thi vào ít nhất một TC hoặc đánh dấu đang chờ. Với nhánh thất bại, mô tả dữ liệu nào phải giữ nguyên.

Ví dụ riêng cho một bài giả định. Mỗi giao dịch mua một vé cần còn chỗ và đủ điểm. Giá 10 điểm. Không trừ điểm khi từ chối.

| Dòng | Còn chỗ | Điểm ≥ 10 | Kết quả | Sau thao tác | Ca |
|---|---|---|---|---|---|
| D1 | Có | Có | Cấp vé | Trừ 10 điểm và 1 chỗ | TC-01 |
| D2 | Có | Không | Từ chối | Giữ nguyên | TC-02 |
| D3 | Không | – | Từ chối | Giữ nguyên | TC-03, TC-04 |

TC-01 dùng 1 chỗ, 10 điểm, còn 0 chỗ và 0 điểm. TC-02 dùng 1 chỗ, 9 điểm. TC-03 dùng 0 chỗ, 11 điểm. TC-04 dùng 0 chỗ, 9 điểm. Thông báo ưu tiên ở TC-04 cần xác nhận nếu là tiêu chí nghiệm thu. Không đưa quy tắc ví dụ này vào bài khác.

## Chọn ca theo rủi ro

- Phân vùng hợp lệ và từng nhóm lỗi có hành vi khác nhau. Với ngưỡng n, thử ngay dưới, đúng, ngay trên theo bước nhỏ nhất có nghĩa. Nếu giới hạn được kiểm tra sau thao tác, ghi cả trạng thái trước và sau. Ví dụ giới hạn 3, mượn thêm 1 khi đang có 2 thì đạt 3, khi đang có 3 thì từ chối.
- Chuyển trạng thái, thao tác lặp, hủy giữa chừng, trả hai lần, xóa khi có tham chiếu. Dùng ngày cố định, quy định rõ biên hết hạn có bao gồm ngày cuối hay không.
- Console tương tác cần một phiên đầy đủ, ví dụ nhập sai rồi sửa và thoát. Viết riêng từng dòng stdin, quan sát stdout, stderr hoặc hành vi kết thúc khi phù hợp. Với bài chấm tự động, ghi rõ khoảng trắng, xuống dòng và cách xử lý nhiều bộ input.
- Nếu có lưu trữ, lập ca file thiếu, rỗng, sai định dạng, lỗi quyền ghi, mở lại sau lưu. Phân biệt file chưa từng tạo với dữ liệu bị hỏng. Dùng fixture tạm, không đụng dữ liệu thật.
- Không gắn lỗi tự suy đoán thành yêu cầu bắt buộc. Nếu kết quả chưa được chốt, đánh dấu TC chờ Q và mô tả các phương án. Tách kỳ vọng đã biết khỏi phần còn mở.
- Chọn cấp kiểm thử nhỏ nhất chứng minh được hành vi. Unit cho logic thuần, integration cho lưu/đọc hoặc phối hợp, end-to-end cho phiên console. Nêu cách cô lập dữ liệu và dọn dẹp.
- Ở ma trận, dùng mã đầy đủ như FR-01 và BR-01, tránh chỉ ghi số gây nhầm loại. Kiểm tra từ FR/BR qua UC, AC, TASK tới TC và ngược lại. Test kỹ thuật có thể gắn NFR hoặc rủi ro thay vì FR giả. Không dùng các kết quả chung chung như “chạy đúng”. Trạng thái mặc định là chưa chạy.
