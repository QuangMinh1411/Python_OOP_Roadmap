# 📚 Ghi chú Bài giảng: Chương 1 - Thiết kế Hướng Đối tượng (Object-Oriented Design)

> **Tài liệu nguồn:** *Object-Oriented Design — Python Object-Oriented Programming (Fifth Edition)*, Chương 1 (Trang 1 – Trang 26).
> **Ghi chú biên soạn:**
> * Tài liệu phân biệt rõ **\[Nội dung giáo trình\]** (có trích dẫn mục và số trang cụ thể) và **\[Kiến thức bổ sung\]** (do giảng viên thêm vào để hỗ trợ thực hành, không nằm trong tài liệu gốc).
> * **Tình trạng đọc tài liệu:** Toàn bộ văn bản và các hình vẽ UML từ trang 1 đến trang 26 đều đọc được rõ ràng. **Lưu ý nhỏ:** Ở **Trang 22** (Mục 1.8.1), một số dòng code ở lề phải của đoạn script mẫu bị cắt mất vài ký tự cuối trong bản PDF gốc (ví dụ: `message = f"{env_name} failed {command} {a`, `env_outcome = f"{env_outcome}, {messag`). Ngoài ra, trong hình UML 1.4 (Trang 10) và 1.5 (Trang 11), bản gốc có lỗi đánh máy nhỏ là `List[Orange}` thay vì `List[Orange]`.

---

## 1. Mục tiêu học tập và các kiến thức tiên quyết

### 1.1. Mục tiêu học tập (Learning Objectives)
Sau khi hoàn thành chương này, sinh viên có khả năng *(Mục 1, Trang 1; Mục 1.9, Trang 24)*:
1. Hiểu đúng bản chất của lập trình hướng đối tượng (Object-Oriented Programming - OOP) và sự khác biệt giữa Phân tích (OOA), Thiết kế (OOD) và Lập trình (OOP).
2. Phân biệt rõ ràng giữa Lớp (Class), Đối tượng (Object), Thuộc tính (Attribute) và Hành vi (Behavior).
3. Đọc và vẽ được các sơ đồ lớp cơ bản bằng Ngôn ngữ Mô hình hóa Thống nhất (Unified Modeling Language - UML) để giao tiếp trong nhóm.
4. Nắm vững các khái niệm cốt lõi về giao diện công khai (Public Interface), Đóng gói (Encapsulation), Che giấu thông tin (Information Hiding) và Trừu tượng hóa (Abstraction).
5. Hiểu và bước đầu vận dụng 5 nguyên lý thiết kế **SOLID** cùng hai cơ chế cộng tác chính là Hợp thành (Composition) và Kế thừa (Inheritance).
6. Nhận diện được sự phức tạp của các đoạn mã dạng kịch bản (Script) dài và tư duy tái cấu trúc (Refactoring) sang hướng đối tượng.

### 1.2. Kiến thức tiên quyết (Prerequisites)
* **\[Nội dung giáo trình\]** *(Mục 1.1, Trang 1; Mục 1.8.1, Trang 21–24)*:
  * Môi trường cài đặt Python 3.12 hoặc 3.13 và công cụ quản lý/kiểm thử `uv` (`uvx tox`).
  * Biết đọc hiểu cú pháp Python cơ bản: hàm (`def`), vòng lặp (`for`), cấu trúc rẽ nhánh (`if/else`), kiểu dữ liệu dựng sẵn (`dict`, `list`, `str`) và các module chuẩn như `json`, `pathlib`.
* **\[Kiến thức bổ sung\]:** Có tư duy phân tích bài toán thực tế thành các thực thể và hành động; không yêu cầu phải thành thạo cú pháp viết `class` trong Python trước khi học chương này (giáo trình cố tình tách tư duy thiết kế ra trước khi học cú pháp ở Chương 2 *(Trang 4)*).

---

## 2. Các khái niệm quan trọng, định nghĩa chính xác

Tất cả các định nghĩa dưới đây được trích xuất chính xác từ **\[Nội dung giáo trình\]**:

* **Đối tượng (Object):** Là một tập hợp dữ liệu (data) định nghĩa trạng thái bên trong (internal state) đi kèm với các hành vi liên quan (associated behaviors) *(Mục 1.2, Trang 2; Mục 1.3, Trang 4)*.
* **Lớp (Class):** Là bản thiết kế (blueprint) mô tả một loại/nhóm các đối tượng có chung trạng thái và hành vi, dùng để tạo ra các thể hiện (instances) riêng lẻ *(Mục 1.3, Trang 4)*.
* **Phân tích Hướng Đối tượng (Object-Oriented Analysis - OOA):** Quá trình khảo sát bài toán để xác định các đối tượng và sự tương tác giữa chúng. Trọng tâm là trả lời câu hỏi **làm cái gì (*what* needs to be done)**, đầu ra là bản đặc tả yêu cầu (requirements) *(Mục 1.2, Trang 2)*.
* **Thiết kế Hướng Đối tượng (Object-Oriented Design - OOD):** Quá trình chuyển đổi các yêu cầu từ OOA thành bản đặc tả cài đặt (implementation specification) như tên lớp, hành vi, sơ đồ trạng thái/cộng tác. Trọng tâm là trả lời câu hỏi **làm như thế nào (*how* it should be done)** *(Mục 1.2, Trang 3)*.
* **Lập trình Hướng Đối tượng (Object-Oriented Programming - OOP):** Quá trình chuyển đổi bản thiết kế (OOD) thành chương trình chạy được *(Mục 1.2, Trang 3)*.
* **Liên kết (Association) & Bội số (Multiplicity):**
  * *Association* là mối quan hệ cơ bản nhất giữa các đối tượng (ví dụ quan hệ "có-một" / *has-a*) *(Mục 1.3, Trang 5, 7)*.
  * *Multiplicity* chỉ ra khoảng số lượng thể hiện được phép liên kết giữa lớp này với lớp kia (ví dụ `*` nghĩa là nhiều, `1` nghĩa là đúng một), khác với *Cardinality* (chỉ số lượng đếm chính xác tại một thời điểm) *(Mục 1.3, Trang 7)*.
* **Thuộc tính (Attribute) & Hành vi (Behavior):**
  * *Attribute* (còn gọi là *member*, *property*, hoặc *instance variable* trong Python) biểu diễn dữ liệu/trạng thái riêng của từng đối tượng *(Mục 1.4.1, Trang 8–9)*.
  * *Behavior* là các hành động có thể xảy ra trên đối tượng, được cài đặt dưới dạng các **Phương thức (Methods)** *(Mục 1.4.2, Trang 10)*.
* **Giao diện công khai (Public Interface):** Tập hợp các thuộc tính và phương thức mà các đối tượng khác được phép truy cập để tương tác với đối tượng hiện tại *(Mục 1.5, Trang 12–13)*.
* **Đóng gói (Encapsulation), Che giấu thông tin (Information Hiding) & Trừu tượng hóa (Abstraction):**
  * *Encapsulation:* Tạo ra một "lớp vỏ" (capsule/wrapper) bọc lấy dữ liệu và hành vi *(Trang 13)*.
  * *Information Hiding:* Quá trình che giấu các chi tiết cài đặt bên trong của đối tượng *(Trang 13)*.
  * *Abstraction:* Làm việc ở mức độ chi tiết phù hợp nhất cho một tác vụ cụ thể; là quá trình trích xuất một giao diện công khai tách biệt khỏi chi tiết nội bộ *(Trang 14–15)*.

---

## 3. Giải thích nguyên lý hoạt động từng bước

### 3.1. Quy trình phát triển phần mềm lặp (Iterative Development) *(Mục 1.2, Trang 3–4)*
Trong thực tế, OOA, OOD và OOP không diễn ra tuần tự cứng nhắc theo mô hình Thác nước (Waterfall) mà đan xen, lặp lại (như trong Scrum):
1. **Bước 1 - Khám phá & Phân tích (OOA / Exploration):** Phỏng vấn khách hàng, tìm hiểu quy trình, loại bỏ phương án sai và rút ra danh sách yêu cầu (danh từ là đối tượng, động từ là hành động) *(Trang 2–3)*.
2. **Bước 2 - Thiết kế (OOD):** Chuyển yêu cầu thành các lớp, xác định thuộc tính, phương thức, phân bổ trách nhiệm (responsibility allocation) và vẽ sơ đồ UML để thống nhất trong nhóm *(Trang 3, 12)*.
3. **Bước 3 - Lập trình (OOP):** Chuyển bản thiết kế thành mã nguồn chạy được *(Trang 3)*.
4. **Bước 4 - Đánh giá & Lặp lại (Review & Iterate):** Xem xét phần tăng trưởng sản phẩm (product increment). Trong lúc thiết kế hoặc lập trình, nếu phát hiện điểm chưa rõ, quay lại phân tích/thiết kế tiếp cho đến khi chi phí cải tiến vượt quá lợi ích mang lại *(Trang 3–4)*.

### 3.2. Cách tiếp cận thực tế với 5 nguyên lý SOLID *(Mục 1.6, Trang 15–18)*
Giáo trình đề xuất một trình tự thực hành dễ hiểu hơn thay vì thứ tự chữ cái S-O-L-I-D:
1. **Interface Segregation Principle (ISP - Phân tách giao diện):** Giữ giao diện của lớp càng nhỏ càng tốt để các lớp cộng tác không bị ép phụ thuộc vào những phương thức chúng không dùng *(Trang 16)*.
2. **Open/Closed Principle (OCP - Đóng/Mở):** Lớp phải **mở để mở rộng** (qua kế thừa hoặc hợp thành) nhưng **đóng để sửa đổi** mã nguồn cũ *(Trang 16)*.
3. **Liskov Substitution Principle (LSP - Thay thế Liskov):** Mọi lớp con (ví dụ `Barrel`, `Basket`) phải có cùng giao diện với lớp cha (`Container`) để có thể thay thế hoàn toàn lớp cha ở bất cứ đâu *(Trang 17)*.
4. **Dependency Inversion Principle (DIP - Đảo ngược sự phụ thuộc):** Lớp không nên phụ thuộc cứng vào một lớp cụ thể (ví dụ `Apple` phụ thuộc trực tiếp `Barrel`), mà chỉ nên phụ thuộc vào lớp cơ sở trừu tượng (`Container`). Mối quan hệ cụ thể được cấu hình lúc chạy (runtime) *(Trang 17–18)*.
5. **Single Responsibility Principle (SRP - Đơn trách nhiệm):** Là kết quả tổng hợp của 4 nguyên lý trên — sau khi tách giao diện, mở rộng hợp lý và đảo ngược phụ thuộc, mỗi lớp sẽ chỉ đảm nhiệm một trách nhiệm duy nhất, rõ ràng *(Trang 18)*.

---

## 4. Thuật toán, kiến trúc, bảng và sơ đồ quan trọng

### 4.1. Sơ đồ 1: Chu trình OOA – OOD – OOP trong Phát triển Lặp *(Mục 1.2, Trang 2–4)*

```mermaid
flowchart LR
    A[OOA: Phân tích<br/>Xác định 'What' & Yêu cầu] --> B[OOD: Thiết kế<br/>Xác định 'How' & Sơ đồ UML]
    B --> C[OOP: Lập trình<br/>Mã nguồn Python]
    C --> D[Review Product Increment]
    D -- Cải tiến / Thêm tính năng --> A
    B -. Cần làm rõ yêu cầu .-> A
    C -. Cần chỉnh sửa thiết kế .-> B
```

### 4.2. Sơ đồ 2: Sơ đồ lớp UML bài toán Nông trại Trái cây *(Mục 1.3–1.4, Hình 1.5, Trang 11)*

```mermaid
classDiagram
    class Orange {
        +float weight
        +str orchard
        +date date_picked
        +Basket basket
        +pick(basket: Basket) None
        +squeeze() float
    }
    class Basket {
        +str location
        +list~Orange~ oranges
        +sell(customer: Customer) None
        +discard() None
    }
    Orange "*" -- "1" Basket : go in >
```

### 4.3. Sơ đồ 3: Hai mức độ Trừu tượng hóa (Abstraction) của đối tượng `Car` *(Mục 1.5, Hình 1.6, Trang 14)*

```mermaid
classDiagram
    class Driver
    class Car_DriverView["Car (Góc nhìn Tài xế)"] {
        +brakes
        +gas_pedal
        +steer()
        +change_gears()
        +apply_brake()
    }
    class Mechanic
    class Car_MechanicView["Car (Góc nhìn Thợ máy)"] {
        +DiscBrakes brakes
        +gas_pedal
        +FuelInjected engine
        +FiveSpeed transmission
        +adjust_brake()
        +change_oil()
    }
    Driver -- Car_DriverView : drives >
    Mechanic -- Car_MechanicView : maintains >
```

### 4.4. Bảng tổng hợp các ký hiệu UML cơ bản trong Chương 1 *(Trang 5–15)*

| Thành phần UML | Ký hiệu / Quy ước | Ý nghĩa trong giáo trình |
| :--- | :--- | :--- |
| **Tên lớp (Class)** | Hình chữ nhật (ô trên cùng) | Biểu diễn bản thiết kế của một nhóm đối tượng *(Trang 5)*. |
| **Thuộc tính & Phương thức** | Ô giữa (Attributes), ô dưới (Methods) | Mô tả trạng thái và hành vi kèm kiểu dữ liệu (tùy chọn) *(Trang 9–11)*. |
| **Phạm vi truy cập** | `+` (Public), `-` (Non-public/Private) | Phân biệt thành phần thuộc giao diện công khai hay nội bộ *(Trang 15)*. |
| **Liên kết (Association)** | Đường thẳng nối 2 lớp, có mũi tên hướng đọc | Biểu diễn quan hệ tương tác giữa các đối tượng *(Trang 5, 7)*. |
| **Bội số (Multiplicity)** | `1`, `*` đặt gần đầu mỗi lớp | Số lượng thể hiện của lớp ở đầu đó ứng với 1 thể hiện ở đầu kia *(Trang 7)*. |

---

## 5. Ví dụ code có giải thích từng phần và kết quả mong đợi

### Ví dụ duy nhất trong Chương 1: Đoạn Script xử lý JSON phức tạp *(Mục 1.8.1, Trang 21–22)*
**\[Nội dung giáo trình\]** — Giáo trình đưa ra một đoạn script dài gần 50 dòng đọc các file kết quả kiểm thử `.json` của công cụ `tox` để minh họa cho "một mớ hỗn độn tiềm tàng" (a potential mess) khi không áp dụng thiết kế hướng đối tượng:

```python
import json
from pathlib import Path
import shlex

def main():
    optional = {"type"}
    result_dir = Path.cwd() / "data"
    for file in result_dir.glob("*.json"):
        # 1. Load file
        result = json.loads(file.read_text())
        # 2. Set Outcome
        app_name = file.stem
        env_outcome = None
        # 3. Examine environments
        for env_name, env in result['testenvs'].items():
            # 2a. Skip special names
            if env_name.startswith("."):
                continue
            # 2b. Accumulate outcomes
            if env:
                if env['result']['success']:
                    if env_outcome is None:
                        env_outcome = "ok"
                else:
                    for step in env['test']:
                        if step['retcode'] != 0:
                            command = Path(step['command'][0]).stem
                            args = shlex.join(step['command'][1:])
                            # [Lưu ý PDF Trang 22 bị cắt lề phải ở các dòng ghép chuỗi bên dưới]
                            message = f"{env_name} failed {command} {args}"
                            if env_outcome is None or env_outcome == "ok":
                                env_outcome = message
                            else:
                                env_outcome = f"{env_outcome}, {message}"
            else:
                if env_outcome is None:
                    env_outcome = f"{env_name} did not run"
                elif env_outcome == "ok" and env_name in optional:
                    env_outcome = f"ok (except {env_name})"
                else:
                    env_outcome = f"{env_outcome}, {env_name} did not run"
        # 4. Write summary
        print(f"{app_name:20s} {env_outcome}")
```

* **Giải thích từng phần** *(Trang 22–24)*:
  * **Phần 1 (`# 1. Load file`):** Dùng `pathlib.Path` tìm tất cả file `.json` trong thư mục `data` và đọc nội dung thành `dict` qua `json.loads()`.
  * **Phần 2 & 3 (`# 2. Set Outcome`, `# 3. Examine environments`):** Lặp lồng nhau sâu nhiều tầng qua từng môi trường (`testenvs`) và từng bước chạy lệnh (`test`) để gom chuỗi trạng thái lỗi/thành công vào biến `env_outcome`.
  * **Phần 4 (`# 4. Write summary`):** In tên ứng dụng và kết quả tổng hợp ra màn hình.
  * **Nhận xét thiết kế của giáo trình:** Đoạn code liên tục chuyển đổi ngữ cảnh (từ đường dẫn file $\rightarrow$ JSON $\rightarrow$ môi trường $\rightarrow$ câu lệnh), rất khó đọc và khó viết unit test. Thay vì viết một hàm dài, bài toán này thực chất chứa **3 lớp đối tượng miền (domain classes)**: `Application`, `Environment`, và `Command` *(Trang 23)*.
* **Kết quả mong đợi (\[Kiến thức bổ sung\] minh họa định dạng đầu ra):**
  ```text
  my_web_app           ok
  data_pipeline        3.13 failed pytest tests/test_api.py
  legacy_tool          ok (except type)
  ```

---

## 6. Các lỗi phổ biến và cách tránh

1. **Vội vàng tìm điểm chung để kế thừa quá sớm (Premature generalization):**
   * *Lỗi:* Ngay khi thấy `Basket` và `Barrel` đều chứa trái cây, lập tức gom chúng thành một lớp cha chung mà chưa phân tích kỹ sự khác biệt tinh tế giữa chúng *(Mục 1.3, Trang 8)*.
   * *Cách tránh:* Tạm thời mô hình hóa các lớp độc lập trước, chỉ trích xuất lớp cha khi đã hiểu rõ nghiệp vụ và hành vi chung.
2. **Nhầm lẫn vị trí đặt ký hiệu Bội số (Multiplicity) trong UML:**
   * *Lỗi:* Đặt `*` và `1` ngược đầu dây nối, dẫn đến hiểu sai "nhiều giỏ chứa 1 quả cam" *(Mục 1.3, Trang 7)*.
   * *Cách tránh:* Nhớ quy tắc: ký hiệu bội số nằm gần lớp nào thì chỉ số lượng đối tượng của **chính lớp đó** tương ứng với 1 đối tượng ở đầu bên kia.
3. **Thay đổi Giao diện công khai (Public Interface) tùy tiện:**
   * *Lỗi:* Đổi tên thuộc tính công khai, đổi thứ tự hoặc kiểu tham số của phương thức sau khi các lớp khác đã phụ thuộc vào nó, khiến toàn bộ mã nguồn khách (client code) bị hỏng *(Mục 1.5, Trang 13–14)*.
   * *Cách tránh:* Thiết kế Public Interface đơn giản, dễ dùng (ưu tiên người dùng hơn là dễ viết code), và đánh dấu các thành phần nội bộ bằng dấu gạch dưới `_` ở đầu tên trong Python *(Trang 14)*.
4. **Phụ thuộc cứng vào lớp cụ thể (Vi phạm DIP & OCP):**
   * *Lỗi:* Cho lớp `Apple` gọi trực tiếp tên lớp `Barrel` trong mã nguồn. Khi cần thêm thùng hàng mới (`PackingCrate`), phải sửa lại mã nguồn của `Apple` *(Mục 1.6.4, Trang 17–18)*.
   * *Cách tránh:* Cho `Apple` chỉ phụ thuộc vào lớp cơ sở `Container` và truyền thể hiện cụ thể vào lúc chạy.
5. **Viết một kịch bản (Script) dài với nhiều vòng lặp lồng nhau:**
   * *Lỗi:* Nhồi nhét việc đọc file, phân tích JSON, kiểm tra logic nghiệp vụ và in báo cáo vào chung một hàm `main()` *(Mục 1.8.1, Trang 21–23)*.
   * *Cách tránh:* Áp dụng tư duy chia nhỏ (*chunking*), tách các khái niệm miền bài toán thành các lớp riêng biệt với trách nhiệm rõ ràng *(Trang 21, 24)*.

---

## 7. So sánh các công nghệ hoặc phương pháp liên quan

### 7.1. So sánh Mô hình Thác nước (Waterfall) vs. Phát triển Lặp (Iterative / Scrum) *(Mục 1.2, Trang 3–4)*

| Tiêu chí | Mô hình Thác nước (Waterfall) | Phát triển Lặp (Iterative / Scrum) |
| :--- | :--- | :--- |
| **Cách thực hiện** | Hoàn thành trọn vẹn OOA $\rightarrow$ rồi mới sang OOD $\rightarrow$ rồi mới sang OOP. | Chia nhỏ bài toán; mỗi chu kỳ đều thực hiện OOA, OOD, OOP cho một phần nhỏ. |
| **Khả năng thích ứng** | Kém; thực tế luôn phát sinh yêu cầu cần phân tích lại khi đang thiết kế/code. | Cao; liên tục đánh giá phần tăng trưởng sản phẩm và điều chỉnh kịp thời. |
| **Đánh giá của giáo trình** | Không hiệu quả trong thực tế phát triển phần mềm hiện đại. | Phù hợp và hiệu quả hơn trong thế giới thực. |

### 7.2. So sánh Hợp thành (Composition) vs. Kế thừa (Inheritance) *(Mục 1.7, Trang 19–20)*

| Tiêu chí | Hợp thành (Composition) | Kế thừa (Inheritance) |
| :--- | :--- | :--- |
| **Mối quan hệ** | Quan hệ **"có-một" (*has-a*)**. | Quan hệ **"là-một" (*is-a*)**. |
| **Mục đích** | Phân rã một đối tượng phức tạp thành nhóm các đối tượng đơn giản hơn cộng tác với nhau. | Tránh lặp lại mã nguồn (copy-paste) cho các lớp có chung đặc điểm/giao diện. |
| **Ví dụ trong giáo trình** | Chiếc xe hơi (`Car`) được hợp thành từ động cơ (`Engine`), hộp số (`Transmission`), đèn pha (`Headlights`). | Đèn pha và hệ thống giải trí đều **là** thiết bị được bảo vệ bởi cầu chì (kế thừa lớp `Fused`). |

---

## 8. 10 câu hỏi ôn tập kèm đáp án

1. **Câu hỏi:** Trong quy trình phát triển phần mềm, sự khác biệt cốt lõi giữa OOA, OOD và OOP là gì?
   * **Đáp án:** OOA xác định *làm cái gì* (what - yêu cầu), OOD chuyển đổi thành *làm như thế nào* (how - đặc tả cài đặt), và OOP chuyển bản thiết kế thành *chương trình chạy được* *(Mục 1.2, Trang 2–3)*.
2. **Câu hỏi:** Phân biệt đối tượng (Object) và lớp (Class).
   * **Đáp án:** Đối tượng là một thực thể cụ thể chứa dữ liệu (trạng thái) và hành vi; còn Lớp là bản thiết kế (blueprint) mô tả chung cho một nhóm các đối tượng có cùng thuộc tính và hành vi *(Mục 1.3, Trang 4)*.
3. **Câu hỏi:** Tại sao nhiều lập trình viên chê UML tốn thời gian nhưng giáo trình vẫn khuyên dùng?
   * **Đáp án:** Vì UML là công cụ giao tiếp nhanh, nhất quán giữa các thành viên trong nhóm và đặc biệt hữu ích để ghi nhớ quyết định thiết kế cho "chính bạn trong tương lai". Hơn nữa, hầu hết chi tiết trong UML là tùy chọn nên có thể vẽ đơn giản tùy ngữ cảnh *(Mục 1.3, Trang 5–6)*.
4. **Câu hỏi:** Multiplicity và Cardinality trong UML khác nhau như thế nào?
   * **Đáp án:** Cardinality là con số đếm chính xác các phần tử, còn Multiplicity định nghĩa khoảng giá trị cho phép của số lượng phần tử trong một mối liên kết (ví dụ `*` hoặc `1`) *(Mục 1.3, Trang 7)*.
5. **Câu hỏi:** Phân biệt Parameter (tham số) và Argument value (giá trị đối số) của một phương thức.
   * **Đáp án:** Parameter là tên biến được khai báo trong định nghĩa phương thức để chỉ ra dữ liệu cần truyền vào; Argument value là các đối tượng thực tế được truyền vào khi gọi phương thức *(Mục 1.4.2, Trang 10–11)*.
6. **Câu hỏi:** Hãy tóm tắt mối liên hệ giữa Abstraction, Encapsulation và Information Hiding trong 1–2 câu theo giáo trình.
   * **Đáp án:** Trừu tượng hóa (Abstraction) là quá trình đóng gói (Encapsulation) thông tin đi kèm với một giao diện công khai (Public Interface) tách biệt. Các thành phần riêng tư bên trong có thể áp dụng che giấu thông tin (Information Hiding) *(Mục 1.5, Trang 15)*.
7. **Câu hỏi:** Khi phân tích một bài toán để đặt tên trong OOP, quy tắc chung về từ loại cho Lớp, Phương thức và Thuộc tính là gì?
   * **Đáp án:** Lớp/Đối tượng thường là **danh từ (nouns)**, phương thức là **động từ (verbs)**, còn thuộc tính có thể là **tính từ (adjectives)** hoặc danh từ *(Mục 1.5, Trang 15)*.
8. **Câu hỏi:** Nguyên lý Thay thế Liskov (LSP) yêu cầu điều gì đối với kế thừa?
   * **Đáp án:** Mọi lớp con phải cung cấp cùng một giao diện như lớp cơ sở để bất kỳ lớp con nào cũng có thể được dùng thay thế cho lớp cơ sở mà không làm hỏng chương trình *(Mục 1.6.3, Trang 17)*.
9. **Câu hỏi:** Kỹ thuật "Chunking" (chia nhỏ) giải thích tại sao nhiều lớp nhỏ lại dễ hiểu hơn một hàm dài như thế nào?
   * **Đáp án:** Não người xử lý thông tin phức tạp tốt hơn khi chia thành các khối nhỏ có ý nghĩa (như cách ngắt số điện thoại thành 3 cụm). Tương tự, việc gom dữ liệu và hàm liên quan thành các lớp giúp giảm tải nhận thức so với đọc một script dài *(Mục 1.8, Trang 21)*.
10. **Câu hỏi:** Đoạn script đọc JSON ở Mục 1.8.1 đã sử dụng những lớp hướng đối tượng dựng sẵn nào của Python dù bản thân nó không có thiết kế OOP tốt?
    * **Đáp án:** Nó đã sử dụng `pathlib.Path`, `dict` (tạo bởi module `json`) và `list` *(Mục 1.8.1, Trang 24)*.

---

## 9. 5 bài tập thực hành tăng dần độ khó

> **Lưu ý:** Các bài tập dưới đây là **\[Kiến thức bổ sung\]** do giảng viên thiết kế dựa trên tinh thần bài tập tự luận của Mục 1.10 *(Trang 25–26)*.

1. **Bài 1 (Cơ bản - Phân tích OOA):** Đọc mô tả: *"Sinh viên đăng ký nhiều Môn học trong một Học kỳ. Mỗi Môn học do một Giảng viên phụ trách và có Danh sách điểm."* Hãy liệt kê tất cả các **Lớp (danh từ)**, **Thuộc tính** và **Hành vi (động từ)** có thể có.
2. **Bài 2 (Trung bình thấp - Vẽ UML & Multiplicity):** Sử dụng cú pháp Mermaid (`classDiagram`), vẽ sơ đồ lớp cho hệ thống quản lý bãi đỗ xe gồm `ParkingLot`, `ParkingSpot`, `Vehicle` và `Ticket`. Ghi rõ bội số (Multiplicity) và mũi tên hướng đọc cho từng mối liên kết.
3. **Bài 3 (Trung bình - Abstraction & Public Interface):** Giống như ví dụ `Car` (Tài xế vs. Thợ máy) ở Hình 1.6 *(Trang 14)*, hãy thiết kế 2 mức độ trừu tượng hóa khác nhau cho đối tượng `CoffeeMachine` (Máy pha cà phê) dưới góc nhìn của **Khách hàng (`Customer`)** và **Kỹ thuật viên bảo trì (`Technician`)**.
4. **Bài 4 (Khá - Áp dụng SOLID):** Một lập trình viên viết lớp `OrderProcessor` vừa tính tiền, vừa kết nối trực tiếp MySQL để lưu đơn hàng, vừa gửi email xác nhận. Hãy chỉ ra các nguyên lý SOLID bị vi phạm và đề xuất sơ đồ lớp mới áp dụng SRP, OCP và DIP.
5. **Bài 5 (Nâng cao - Tái cấu trúc Script Mục 1.8.1):** Dựa trên phân tích 3 lớp miền `Application`, `Environment`, `Command` ở Trang 23, hãy vẽ sơ đồ lớp UML hoàn chỉnh (gồm thuộc tính, phương thức và mối quan hệ hợp thành) để thay thế cho đoạn script 50 dòng ở Trang 21–22.

---

## 10. Mini Project áp dụng kiến thức của chương

> **Lưu ý:** Đây là **\[Kiến thức bổ sung\]** giúp sinh viên thực hành chuyển từ tư duy Thiết kế (OOD) sang bản mẫu (Prototype) bằng Python.

### Đề bài: Thiết kế & Mô phỏng Hệ thống Tổng hợp Kết quả Kiểm thử (`Tox Report Analyzer`)
Áp dụng trực tiếp ý tưởng tái cấu trúc đoạn script ở **Mục 1.8.1 (Trang 21–24)** thành kiến trúc Hướng Đối tượng tuân thủ **SRP** và **Composition**:

1. **Giai đoạn 1 (OOD - Sơ đồ lớp):**
   * `CommandResult`: Lưu tên lệnh, tham số và mã trả về (`retcode`). Trách nhiệm: tự biết mình thành công hay thất bại và tự định dạng thông báo lỗi.
   * `EnvironmentResult`: Chứa tên môi trường và danh sách các `CommandResult` (Composition). Trách nhiệm: tổng hợp trạng thái của một môi trường.
   * `ApplicationReport`: Chứa tên ứng dụng và danh sách các `EnvironmentResult`. Trách nhiệm: xuất dòng tóm tắt cuối cùng.
2. **Giai đoạn 2 (OOP - Cài đặt khung lớp bằng Python):**

```python
from pathlib import Path
import shlex

class CommandResult:
    """Đại diện cho một bước chạy lệnh (Command) trong môi trường kiểm thử."""
    def __init__(self, command: list[str], retcode: int) -> None:
        self.command = command
        self.retcode = retcode

    @property
    def is_failed(self) -> bool:
        return self.retcode != 0

    def format_failure(self) -> str:
        cmd_name = Path(self.command[0]).stem
        args = shlex.join(self.command[1:])
        return f"failed {cmd_name} {args}".strip()


class EnvironmentResult:
    """Đại diện cho một môi trường (Environment) chứa nhiều CommandResult."""
    def __init__(self, name: str, success: bool, steps: list[CommandResult], optional: bool = False) -> None:
        self.name = name
        self.success = success
        self.steps = steps
        self.optional = optional

    def summarize(self) -> str:
        if self.success:
            return "ok"
        failures = [f"{self.name} {step.format_failure()}" for step in self.steps if step.is_failed]
        return ", ".join(failures) if failures else f"{self.name} did not run"


class ApplicationReport:
    """Đại diện cho một ứng dụng (Application) tổng hợp nhiều EnvironmentResult."""
    def __init__(self, app_name: str, environments: list[EnvironmentResult]) -> None:
        self.app_name = app_name
        self.environments = environments

    def render_summary(self) -> str:
        failed_msgs = [env.summarize() for env in self.environments if not env.success]
        outcome = ", ".join(failed_msgs) if failed_msgs else "ok"
        return f"{self.app_name:20s} {outcome}"


# --- Kiểm thử nhanh mô hình ---
if __name__ == "__main__":
    cmd_ok = CommandResult(["pytest", "tests/"], retcode=0)
    cmd_fail = CommandResult(["ruff", "check", "src/"], retcode=1)

    env_312 = EnvironmentResult("py312", success=True, steps=[cmd_ok])
    env_lint = EnvironmentResult("lint", success=False, steps=[cmd_fail])

    report = ApplicationReport("fruit_inventory", [env_312, env_lint])
    print(report.render_summary())
```