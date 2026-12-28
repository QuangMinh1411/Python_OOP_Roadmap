# Bài 1 · Một cách gọi, hai nơi lưu dữ liệu

**Python · Chế độ Learning · Chương 13 — Interfaces, Protocols and ABCs**

Thử dự đoán kết quả của phiên Python dưới đây. Giả sử `kho` là một `MemoryStorage` mới. Đây là ví dụ tự chọn, các dòng bắt đầu bằng `>>>` là thao tác bạn nhập.

```pycon
>>> kho.load()
>>> kho.save("Học OOP")
>>> kho.load()
'Học OOP'
>>> kho.save("")
>>> kho.load()
''
```

Trong Python console, kết quả `None` không hiện ra. Kho đã chuyển từ **chưa có dữ liệu** sang **có văn bản**, rồi sang **có văn bản rỗng**. Nếu thay `kho` bằng một `LocalFileStorage` trỏ đến tệp chưa tồn tại, bạn có muốn sửa dòng nào trong phiên trên không?

## 1. Đọc đề từ góc nhìn người gọi

Trong [bài exporter hôm thứ Hai](../monday/exporters.py), `export_all` gọi `export(data)` trên từng đối tượng. Đó là *duck typing*. Bài này cũng có một nơi gọi chung, nhưng bạn sẽ học thêm cách mô tả các thao tác mà nơi gọi cần và cách ràng buộc các lớp con.

**Đã xác nhận từ đề Bài 1**

- **FR-01** — Định nghĩa `StorageBackend(ABC)`. Cả `save` và `load` đều có `@abstractmethod`.
- **FR-02** — Cài đặt `MemoryStorage` để lưu và đọc trong bộ nhớ.
- **FR-03** — Cài đặt `LocalFileStorage` để lưu và đọc từ tệp cục bộ.
- **FR-04** — Vận dụng Interface, ABC và Protocol. Cách dùng Protocol cho một hàm chỉ đọc ở bước 4 là gợi ý thiết kế.

**Suy ra từ vai trò của hai lớp** — Cả hai cùng kế thừa `StorageBackend`. Đoạn mã sử dụng kho có thể gọi cùng một cặp phương thức vì hai lớp cùng thực hiện một giao diện (*interface*). Bạn không cần thêm lớp tên `Interface`.

**Quy ước đề xuất để tự kiểm tra** — Đề để mở kiểu dữ liệu, số lượng bản ghi và cách báo chưa có dữ liệu. Bạn có thể chọn khác, khi đó hãy điều chỉnh các ca thử tương ứng.

| Giả định | Hợp đồng dùng trong tài liệu |
|---|---|
| A-01 | Mỗi kho giữ một chuỗi. `save(self, data: str) -> None` thay nội dung cũ khi lưu thành công (BR-01). |
| A-02 | `load(self) -> str \| None` trả về nội dung gần nhất, giữ nguyên dữ liệu sau khi đọc. Chưa lưu thì trả `None`, đã lưu chuỗi rỗng thì trả `""` (BR-02). |
| A-03 | Mỗi đối tượng bộ nhớ có dữ liệu riêng. Kho tệp nhận đường dẫn khi khởi tạo, dùng UTF-8 và thư mục cha đã tồn tại. Hai đối tượng cùng đường dẫn đọc cùng một tệp (BR-03). |

### Luồng dự kiến khi lưu và đọc

Người gọi là hàm demo hoặc đoạn tự kiểm tra. Với **UC-01**, người gọi đưa chuỗi vào `save` (BR-01). Với **UC-02**, người gọi có thể gọi `load` bất cứ lúc nào (BR-02). Nơi giữ dữ liệu phụ thuộc vào kho đã tạo (BR-03).

```mermaid
flowchart TD
    A["Người gọi đã chọn kho"] --> B{"Thao tác nào?"}
    B -->|save| C["Ghi chuỗi vào bộ nhớ hoặc tệp"]
    C -->|Thành công| D["Nội dung mới thay nội dung cũ"]
    C -->|Lỗi ghi| E["Báo lỗi cho người gọi"]
    B -->|load| F{"Kết quả đọc?"}
    F -->|Có dữ liệu| G["Trả chuỗi, kể cả chuỗi rỗng"]
    F -->|Chưa lưu| H["Trả None"]
    F -->|Lỗi đọc khác| E
```

**Cách tổ chức gợi ý** — Một tệp `storage.py` là đủ. Đặt việc chọn kho và `print` ở phần demo. Hai lớp tự lo việc lưu và đọc. Chỉ `LocalFileStorage` cần biết đường dẫn. Đề không yêu cầu menu hay nhập liệu bằng `input()`.

## 2. Bốn bước tự làm

### Bước 1 · Làm cho Python phát hiện lớp còn thiếu phương thức

**TASK-01 · FR-01** — Bắt đầu tại đây. Đọc [Chương 13](../Ch13_interfaces_protocols_and_abcs.md), mục 3.2 và sơ đồ `Tombola` ở mục 4.3.

**Kiến thức.** `ABC` là lớp cơ sở trừu tượng. Khi một lớp con còn phương thức trừu tượng chưa được triển khai, Python cho phép định nghĩa lớp đó nhưng chặn việc tạo đối tượng từ lớp.

**Tự làm.** Tìm `ABC` và `abstractmethod` trong mô-đun `abc`. Viết hai chữ ký theo A-01 và A-02 trong `StorageBackend`. Tạo lớp con nháp chỉ triển khai `save`, sau đó thử tạo đối tượng.

- **Gợi ý.** So sánh thời điểm Python đọc định nghĩa lớp với thời điểm bạn gọi tên lớp kèm `()`.
- **Lỗi hay gặp.** Chỉ viết `raise NotImplementedError` trong thân hàm. Khi đó lỗi có thể chỉ xuất hiện lúc gọi hàm. ABC cũng không tự kiểm tra chữ ký hay nội dung của hàm ghi đè.
- **Tự kiểm tra TC-01.** Thử tạo `StorageBackend()`, rồi tạo đối tượng lớp nháp. Cả hai lần đều phải gặp `TypeError` do còn phương thức trừu tượng. Đổi lớp nháp sang chỉ triển khai `load` để kiểm tra chiều ngược lại.

### Bước 2 · Lưu trong bộ nhớ và theo dõi trạng thái

**TASK-02 · FR-02 · Sau TASK-01** — Tự viết `MemoryStorage` để tái hiện phiên console đầu bài.

**Kiến thức.** Thuộc tính của đối tượng giữ trạng thái qua nhiều lần gọi phương thức. Biến cục bộ trong `save` chỉ tồn tại trong lần gọi đó. Ghi đè (*override*) cho phép lớp con quyết định cách lưu mà vẫn giữ cách gọi đã thống nhất.

**Tự làm.** Vẽ hai ô A và B tượng trưng cho hai đối tượng. Điền giá trị ban đầu vào từng ô. Sau mỗi lần lưu vào A, dự đoán cả hai ô rồi mới viết `__init__`, `save` và `load`.

- **Gợi ý.** Giá trị ban đầu nào phân biệt được với mọi chuỗi hợp lệ?
- **Lỗi hay gặp.** Dùng điều kiện kiểm tra đúng/sai để kết luận kho trống. Cả `None` và `""` đều được xem là sai trong điều kiện `if`.
- **Tự kiểm tra TC-02.** Lưu `"Mèo"` vào A. Đọc A hai lần đều được `"Mèo"`, đọc B vẫn được `None`. Lưu `""` vào A rồi đọc lại phải được `""`.

### Bước 3 · Đổi nơi lưu sang tệp

**TASK-03 · FR-03 · Sau TASK-02** — Dùng lại các thao tác ở bước 2 với `LocalFileStorage`.

**Kiến thức.** Dữ liệu trong tệp có thể tồn tại sau khi đối tượng ghi bị bỏ đi. Đường dẫn xác định tệp cần mở. UTF-8 quy định cách chuyển văn bản có dấu thành byte và đọc ngược lại.

**Tự làm.** Chọn một tệp thử `note.txt` trong thư mục tạm. Cho lớp nhận đường dẫn khi tạo đối tượng. Tìm hiểu `pathlib.Path.read_text` và `Path.write_text`. Xác định nơi xử lý trường hợp tệp chưa có.

**Dừng lại và dự đoán.** Nếu lần đầu đọc thấy tệp chưa tồn tại, còn lần sau đọc thấy tệp 0 byte, hai lần có cùng kết quả không? Thao tác đọc lần đầu có nên tạo tệp không?

- **Gợi ý.** Đối chiếu hai trường hợp với BR-02. Phân biệt `FileNotFoundError` với `PermissionError`.
- **Lỗi hay gặp.** Bắt mọi ngoại lệ rồi trả `None` sẽ che mất lỗi quyền truy cập hoặc lỗi giải mã. Cũng hãy kiểm tra kiểu trả về của `write_text` trước khi dùng kết quả đó cho `save`.
- **Tự kiểm tra TC-03.** Đọc khi chưa có tệp được `None` và tệp vẫn chưa tồn tại. Lưu `"Cà phê"`, tạo đối tượng khác cùng đường dẫn và đọc được `"Cà phê"`. Lưu `""` rồi đọc được `""`, tệp vẫn tồn tại.

### Bước 4 · Dùng Protocol cho nơi chỉ cần đọc

**TASK-04 · FR-04 · Sau TASK-03** — Đọc lại mục 3.3, ví dụ 3 và bảng so sánh ở mục 7 của Chương 13.

**Kiến thức.** Giả sử cần thêm màn hình xem trước. Nó chỉ gọi `load()`. Với `typing.Protocol`, bạn có thể mô tả đúng khả năng đó để công cụ kiểm tra kiểu đối chiếu chữ ký phương thức. Đây là *định kiểu cấu trúc*. Một lớp có thể đáp ứng Protocol dù không kế thừa nó.

**Tự làm.** Tự khai báo một Protocol tên `ReadableStorage` và dùng nó làm kiểu tham số cho hàm `preview`. Hàm trả lại kết quả đọc để phần demo hiển thị. Thử truyền vào hai kho đã viết, sau đó thử một đối tượng chỉ đọc do bạn tự tạo, không kế thừa `StorageBackend`.

- **Gợi ý.** Nếu sau này nguồn xem trước là một bản lưu chỉ đọc, việc yêu cầu nó có cả `save` sẽ gây khó khăn gì?
- **Lỗi hay gặp.** Nghĩ rằng chú thích kiểu tự chặn đối số sai khi chạy. Hãy phân biệt cảnh báo của công cụ kiểm tra kiểu với lỗi lúc Python gọi phương thức. Bài này không cần `@runtime_checkable`.
- **Tự kiểm tra TC-04.** Cho đối tượng chỉ đọc có `load() -> str` trả `"Bản nháp"`. `preview` phải trả `"Bản nháp"`. Với một lớp chỉ có `save`, công cụ như mypy hoặc Pyright sẽ báo thiếu `load` khi kiểm tra lời gọi đã định kiểu. Nếu chỉ chạy Python, lỗi `AttributeError` xuất hiện khi hàm gọi `load`.

## 3. Tự nghiệm thu sau khi hoàn thành cả bốn bước

Các ca dưới đây **chưa chạy**. Dùng đối tượng mới cho mỗi ca và tệp thử riêng trong `tempfile.TemporaryDirectory`. Với ca dùng cả hai kho, lặp lại cùng thao tác cho từng kho. So sánh giá trị trả về bằng `repr` để nhìn rõ chuỗi rỗng, dấu cách và `None`.

| Ca thử | Thao tác | Kết quả mong đợi |
|---|---|---|
| TC-05 · AC-01 · FR-01 | Thử tạo lớp thiếu từng phương thức như TC-01, rồi tạo hai lớp cụ thể với đủ tham số. | Lớp thiếu bị chặn. Cả hai kho tạo được và đều là thể hiện của `StorageBackend` khi kiểm tra bằng `isinstance`. |
| TC-06 · AC-02 · FR-02, FR-03 · BR-01, BR-02 | Với từng kho mới, đọc lần đầu, lưu `"abcdef"`, lưu tiếp `"Đ"`, rồi đọc hai lần. | Ban đầu là `None`. Mỗi lần lưu trả `None`. Hai lần đọc cuối đều được đúng `"Đ"`, không còn đuôi chuỗi cũ. |
| TC-07 · AC-02 · BR-02 | Lần lượt lưu và đọc lại `""`, `"   "` (ba dấu cách) và `"Hà Nội\nHuế"` trên cả hai kho. | Mỗi lần đọc trả đúng chuỗi vừa lưu, kể cả khoảng trắng và dấu xuống dòng. |
| TC-08 · AC-03 · FR-02, FR-03 · BR-03 | Lưu `"A"` vào kho bộ nhớ và `"B"` vào kho tệp. Tạo kho bộ nhớ mới và kho tệp mới cùng đường dẫn cũ. | Hai kho mới lần lượt đọc được `None` và `"B"`. Kho bộ nhớ ban đầu vẫn trả `"A"`. |
| TC-09 · AC-04 · FR-04 | Dùng cùng hàm `preview` với hai kho chứa `"Chào"` và đối tượng chỉ đọc ở TC-04. | Kết quả lần lượt là `"Chào"`, `"Chào"`, `"Bản nháp"`. Hàm không cần rẽ nhánh theo tên lớp. |

**Thử thêm nếu muốn luyện xử lý lỗi tệp** (FR-03, ngoài yêu cầu bắt buộc). Theo quy ước để lỗi I/O truyền ra cho người gọi, **TC-10** dùng tệp tạm chứa byte `0xFF` để kiểm tra `load` báo `UnicodeDecodeError` và tệp không đổi. **TC-11** mô phỏng thao tác ghi ném `PermissionError` trước khi ghi. Người gọi phải nhận được lỗi, nội dung cũ vẫn nguyên. Không cần thay đổi quyền của tệp thật.

**Việc đầu tiên** — Trong `tuesday/storage.py`, hãy tự viết riêng `StorageBackend` và một lớp nháp chỉ có `save`. Dự đoán dòng nào gây `TypeError` trước khi thử TC-01.
