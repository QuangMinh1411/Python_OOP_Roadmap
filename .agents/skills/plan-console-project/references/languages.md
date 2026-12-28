# Lập kế hoạch theo ngôn ngữ

Tách logic nghiệp vụ khỏi tương tác console. Xét một lần nhập, nhập lại, hủy, EOF, vòng đời menu và thoát. Với CLI chạy một lệnh, quy định đối số, stdin/stdout/stderr và mã thoát khi yêu cầu có liên quan. Không tự gán menu cho mọi bài. Giữ giao thức vào/ra chính xác cho bài chấm tự động, không tự thêm lời nhắc hay log.

## Java

- Tìm phiên bản JDK, package, Maven/Gradle hoặc Java thuần từ cấu hình. Tôn trọng thư viện được phép, cách tổ chức hiện tại và quy ước của bài. Dự án mới có thể bắt đầu bằng Main và một lớp hoặc hàm xử lý.
- Đề xuất đường dẫn phù hợp, ví dụ Maven dùng src/main/java và src/test/java với package tương ứng. Nêu tên lớp UpperCamelCase và method lowerCamelCase, kiểu trả về, dữ liệu vào, lỗi và nơi chịu trách nhiệm.
- Xem xét đọc trọn dòng rồi parse số, tránh nuốt dòng sau khi trộn nextInt với nextLine. Phân biệt lỗi định dạng, tràn kiểu và vi phạm nghiệp vụ. Đề xuất Reader/Writer hoặc luồng thay thế khi cần kiểm thử console.
- Dùng số nguyên theo đơn vị nhỏ nhất hoặc BigDecimal từ chuỗi cho tiền khi phù hợp. Làm rõ quy tắc làm tròn. Dùng LocalDate cho ngày không có giờ và Clock nếu cần kiểm thử thời gian.
- Lập kế hoạch JUnit Jupiter theo công cụ sẵn có, có thể dùng parameterized tests, @TempDir và dữ liệu giả. Với bài cấm thư viện, lập bảng kiểm thủ công hoặc harness Java thuần. JSON thường cần chọn thư viện hoặc giải pháp thích hợp, ghi nhận xung đột nếu bị cấm thêm phụ thuộc.
- Chỉ nêu lệnh tương thích. Ví dụ khi có wrapper trên Windows dùng `.\mvnw.cmd test` hoặc `.\gradlew.bat test`, trên Unix dùng `./mvnw test` hoặc `./gradlew test`. Nếu chưa có công cụ, nêu điều kiện áp dụng.

## Python

- Đọc pyproject.toml, cấu hình test, cấu trúc package và phiên bản Python nếu có. Với bài nhỏ ưu tiên main.py cùng các hàm thuần, tách module theo trách nhiệm khi cần. Chọn dataclass khi có lợi. Không chuyển máy móc từng class Java sang Python.
- Dùng snake_case cho hàm/module và PascalCase cho lớp. Nêu đầu vào, kiểu trả về, ngoại lệ và bên chịu trách nhiệm xử lý. Tránh chạy menu ngay khi import. Tách input/print khỏi hàm tính toán.
- Xét ValueError, EOFError, trường hợp chuỗi rỗng, ký tự Unicode, quy tắc phân biệt hoa thường và số âm. Dùng Decimal từ chuỗi hoặc số nguyên cho tiền, datetime.date cho ngày, pathlib và json cho file khi phù hợp.
- Nếu cho phép pytest, đề xuất parametrize, tmp_path, capsys hoặc luồng giả. Khi giới hạn thư viện chuẩn, dùng unittest, subTest, tempfile.TemporaryDirectory, io.StringIO hoặc unittest.mock khi có ích.
- Nêu lệnh tương ứng với môi trường dự kiến như `python -m pytest` hoặc `python -m unittest discover -s tests` nếu đúng thư mục. Kiểm tra quy ước tìm test và interpreter, không tự cài thư viện.

## Khi người dùng muốn cả hai

Dùng chung đặc tả, mã định danh nghiệp vụ, dữ liệu ví dụ, sơ đồ nghiệp vụ và kết quả kỳ vọng. Thêm cột Java/Python cho file, chữ ký dự kiến, xử lý lỗi, framework và lệnh. Đưa vào ít nhất một ca đối chiếu cùng đầu vào giữa hai bản, lưu ý khác biệt tràn số, chia nguyên, Unicode hoặc định dạng số khi liên quan.
