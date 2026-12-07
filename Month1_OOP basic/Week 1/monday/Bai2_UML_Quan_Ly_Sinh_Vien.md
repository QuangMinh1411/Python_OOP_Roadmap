# 🎓 Ghi chú Thực hành — Bài 2: Sơ đồ Lớp UML cho Hệ thống Quản lý Sinh viên

> **Đề bài:** Vẽ sơ đồ lớp (**UML Class Diagram** dạng text/Mermaid) cho hệ thống quản lý sinh viên.
> **Tài liệu tham chiếu:** [OOP Design.md](../OOP%20Design.md) — *Chương 1: Sơ đồ lớp UML, Liên kết (Association), Bội số (Multiplicity), Hợp thành (Composition) và Kế thừa (Inheritance)*.

---

## 1. Mục tiêu bài học & Ôn nhanh ký hiệu UML

Sau khi hoàn thành bài này, người học nắm được cách:
1. Biểu diễn **Sơ đồ lớp UML (Class Diagram)** bằng cả **dạng Text (ASCII)** và **Mermaid (`classDiagram`)**.
2. Phân biệt và sử dụng chính xác 4 loại quan hệ phổ biến trong UML: **Kế thừa (`<|--`)**, **Liên kết (`--`)**, **Tụ hợp (`o--`)** và **Hợp thành (`*--`)**.
3. Ghi đúng vị trí **Bội số (Multiplicity)** và **mũi tên hướng đọc (`>`)** để tránh hiểu nhầm mô hình *(Mục 1.3 & Mục 6.2, OOP Design.md)*.
4. Hiểu cách dùng **lớp trung gian (`Enrollment`)** để giải quyết quan hệ Nhiều–Nhiều (`*` – `*`) giữa Sinh viên và Môn học.

### Bảng tra cứu nhanh ký hiệu UML trong bài

| Thành phần / Quan hệ | Ký hiệu Text / Mermaid | Ý nghĩa |
| :--- | :---: | :--- |
| **Phạm vi truy cập** | `+` / `-` | `+` Công khai (**Public Interface**), `-` Nội bộ (**Information Hiding**). |
| **Kế thừa (Inheritance)** | `<\|--` | Quan hệ **"là-một" (*is-a*)** — lớp con kế thừa thuộc tính & hành vi của lớp cha. |
| **Liên kết (Association)** | `--` | Quan hệ tương tác cơ bản giữa các lớp độc lập (ví dụ *teaches*, *registers*). |
| **Hợp thành (Composition)** | `*--` | Quan hệ **"gồm-có" chặt chẽ (*has-a*)** — phần con gắn liền vòng đời với phần cha. |
| **Bội số (Multiplicity)** | `1`, `*`, `1..*`, `0..1` | Số lượng thể hiện tối thiểu..tối đa của lớp **nằm sát ký hiệu đó**. |

---

## 2. Phân tích nghiệp vụ & Chốt các Class (OOA $\rightarrow$ OOD)

### 2.1. Mô tả bài toán
> *"Trong một **Học kỳ (`Semester`)**, nhà trường mở nhiều **Môn học (`Course`)**. Mỗi Môn học do một **Giảng viên (`Instructor`)** phụ trách. **Sinh viên (`Student`)** đăng ký học nhiều Môn học, và mỗi lượt đăng ký sẽ có một bản ghi **Đăng ký & Điểm số (`Enrollment`)** riêng."*

### 2.2. Các quyết định thiết kế quan trọng
1. **Dùng Kế thừa (`Person` $\leftarrow$ `Student`, `Instructor`):** Cả Sinh viên và Giảng viên đều **là một** `Person` có chung thông tin định danh (`person_id`, `full_name`, `email`) và hành vi xem hồ sơ (`get_profile()`), giúp tránh lặp mã nguồn *(Mục 1.7, OOP Design.md)*.
2. **Tách lớp trung gian `Enrollment` (Đăng ký & Điểm số):**
   * Quan hệ giữa `Student` và `Course` là **Nhiều – Nhiều**: 1 sinh viên học nhiều môn, 1 môn có nhiều sinh viên.
   * Điểm số (`_score`) **không thể** đặt trực tiếp vào `Student` (vì sinh viên có nhiều môn) và cũng **không thể** đặt vào `Course` (vì môn có nhiều sinh viên). Do đó, tách lớp `Enrollment` lưu cặp `(student, course)` kèm ngày đăng ký và điểm số là cách thiết kế chuẩn OOD.
3. **Bảo vệ dữ liệu nhạy cảm (Information Hiding):**
   * `-_gpa` trong `Student` và `-_score` trong `Enrollment` được ẩn khỏi truy cập trực tiếp bên ngoài để đảm bảo điểm số chỉ nằm trong thang hợp lệ (`0.0` – `10.0`) và GPA luôn được tính toán nhất quán.

### 2.3. Tóm tắt 6 Class trong hệ thống

| STT | Class | Vai trò chính (SRP) | Quan hệ nổi bật |
| :-: | :--- | :--- | :--- |
| 1 | `Person` | Lớp cơ sở lưu thông tin cá nhân dùng chung | Lớp cha của `Student`, `Instructor` |
| 2 | `Student` | Đại diện sinh viên đăng ký môn và tính GPA | Kế thừa `Person`; liên kết `*` `Enrollment` |
| 3 | `Instructor` | Đại diện giảng viên phụ trách môn và nhập điểm | Kế thừa `Person`; giảng dạy `*` `Course` |
| 4 | `Semester` | Quản lý thời gian và danh sách môn mở trong học kỳ | Hợp thành `1..*` `Course` |
| 5 | `Course` | Quản lý thông tin học phần, sĩ số và danh sách đăng ký | Thuộc `1` `Semester`; có `*` `Enrollment` |
| 6 | `Enrollment` | Lưu kết quả đăng ký và điểm của 1 sinh viên tại 1 môn | Kết nối `1` `Student` với `1` `Course` |

---

## 3. Sơ đồ lớp UML dạng Text (ASCII Diagram)

Dạng text cực kỳ hữu ích khi ghi chú nhanh trong mã nguồn, tài liệu thuần văn bản hoặc thảo luận nhóm không cần công cụ đồ họa.

### 3.1. Sơ đồ tổng quan mối quan hệ (Text)

```text
                        +-----------------------------+
                        |           Person            |
                        +-----------------------------+
                        | + person_id: str            |
                        | + full_name: str            |
                        | + email: str                |
                        +-----------------------------+
                        | + get_profile() -> str      |
                        +--------------+--------------+
                                       ^
                          (is-a)       |       (is-a)
                     +-----------------+-----------------+
                     |                                   |
     +---------------+---------------+   +---------------+---------------+
     |            Student            |   |          Instructor           |
     +-------------------------------+   +-------------------------------+
     | + student_code: str           |   | + employee_code: str          |
     | + major: str                  |   | + department: str             |
     | - _gpa: float                 |   | + courses: list[Course]       |
     | + enrollments: list[Enroll.]  |   +-------------------------------+
     +-------------------------------+   | + assign_course(course)       |
     | + enroll(course) -> Enroll.   |   | + enter_grade(enroll., score) |
     | + drop_course(course) -> None |   +---------------+---------------+
     | + calculate_gpa() -> float    |                   | 1
     | + get_gpa() -> float          |                   | teaches
     +---------------+---------------+                   | *
                     | 1                                 v
                     | registers         +-------------------------------+
                     | *                 |            Course             |
                     v                   +-------------------------------+
     +---------------+---------------+   | + course_code: str            |
     |          Enrollment           |   | + title: str                  |
     +-------------------------------+ * | + credits: int                |
     | + enrollment_id: str          |<==| + max_students: int           |
     | + student: Student            | 1 | + instructor: Instructor      |
     | + course: Course              |   | + semester: Semester          |
     | + enrolled_at: date           |   | + enrollments: list[Enroll.]  |
     | - _score: float | None        |   +-------------------------------+
     +-------------------------------+   | + has_available_slot() -> bool|
     | + set_score(score) -> None    |   | + add_enrollment(e) -> None   |
     | + get_score() -> float | None |   | + get_average_score() -> float|
     | + get_letter_grade() -> str   |   +---------------+---------------+
     | + is_passed() -> bool         |                   ^ 1..*
     +-------------------------------+                   | offers (Composition)
                                                         | 1
                                         +---------------+---------------+
                                         |           Semester            |
                                         +-------------------------------+
                                         | + semester_id: str            |
                                         | + name: str                   |
                                         | + start_date: date            |
                                         | + end_date: date              |
                                         | + courses: list[Course]       |
                                         +-------------------------------+
                                         | + add_course(course) -> None  |
                                         | + is_active(today) -> bool    |
                                         +-------------------------------+

Chú thích ký hiệu ASCII:
  ^---  : Kế thừa (Inheritance / is-a)
  --->  : Liên kết (Association)
  <===  : Hợp thành (Composition / has-a chặt chẽ)
```

---

## 4. Sơ đồ lớp UML dạng Mermaid (`classDiagram`)

```mermaid
classDiagram
    class Person {
        +str person_id
        +str full_name
        +str email
        +get_profile() str
    }

    class Student {
        +str student_code
        +str major
        -float _gpa
        +list~Enrollment~ enrollments
        +enroll(course: Course) Enrollment
        +drop_course(course: Course) None
        +calculate_gpa() float
        +get_gpa() float
    }

    class Instructor {
        +str employee_code
        +str department
        +list~Course~ courses
        +assign_course(course: Course) None
        +enter_grade(enrollment: Enrollment, score: float) None
    }

    class Semester {
        +str semester_id
        +str name
        +date start_date
        +date end_date
        +list~Course~ courses
        +add_course(course: Course) None
        +is_active(today: date) bool
    }

    class Course {
        +str course_code
        +str title
        +int credits
        +int max_students
        +Instructor instructor
        +Semester semester
        +list~Enrollment~ enrollments
        +has_available_slot() bool
        +add_enrollment(enrollment: Enrollment) None
        +get_average_score() float
    }

    class Enrollment {
        +str enrollment_id
        +Student student
        +Course course
        +date enrolled_at
        -float _score
        +set_score(score: float) None
        +get_score() float
        +get_letter_grade() str
        +is_passed() bool
    }

    Person <|-- Student
    Person <|-- Instructor
    Semester "1" *-- "1..*" Course : offers >
    Instructor "1" -- "*" Course : teaches >
    Student "1" -- "*" Enrollment : registers >
    Course "1" *-- "*" Enrollment : tracks >
```

---

## 5. Giải thích chi tiết Quan hệ & Bội số (Multiplicity)

> **Quy tắc kiểm tra Bội số *(Mục 6.2, OOP Design.md)*:** Đứng ở **1 đối tượng bên trái**, nhìn sang ký hiệu nằm sát **lớp bên phải** để biết số lượng tương ứng (và ngược lại).

| Quan hệ trong Mermaid | Loại quan hệ | Cách đọc xuôi & ngược | Ý nghĩa nghiệp vụ |
| :--- | :--- | :--- | :--- |
| `Person <\|-- Student` | **Inheritance** (*is-a*) | `Student` là một `Person`. | Sinh viên thừa hưởng `person_id`, `full_name`, `email`, `get_profile()`. |
| `Person <\|-- Instructor` | **Inheritance** (*is-a*) | `Instructor` là một `Person`. | Giảng viên thừa hưởng thông tin cá nhân chung từ `Person`. |
| `Semester "1" *-- "1..*" Course` | **Composition** (*has-a*) | 1 `Semester` mở ít nhất 1 (`1..*`) `Course`; 1 `Course` thuộc đúng `1` `Semester`. | Mỗi học kỳ phải tổ chức ít nhất một môn học; môn mở thuộc về đúng học kỳ đó. |
| `Instructor "1" -- "*" Course` | **Association** | 1 `Instructor` dạy nhiều (`*`) `Course`; 1 `Course` do `1` `Instructor` phụ trách. | Giảng viên có thể phụ trách 0 hoặc nhiều môn (ví dụ đang nghỉ nghiên cứu = 0). |
| `Student "1" -- "*" Enrollment` | **Association** | 1 `Student` có nhiều (`*`) `Enrollment`; 1 `Enrollment` thuộc đúng `1` `Student`. | Sinh viên đăng ký nhiều môn qua các kỳ, mỗi phiếu đăng ký gắn với 1 sinh viên. |
| `Course "1" *-- "*" Enrollment` | **Composition** (*has-a*) | 1 `Course` theo dõi nhiều (`*`) `Enrollment`; 1 `Enrollment` thuộc đúng `1` `Course`. | Môn mới mở có thể có `0` sinh viên (`*`), nếu môn bị hủy thì các phiếu đăng ký của môn cũng không còn ý nghĩa. |

---

## 6. Kiểm tra thiết kế theo Chương 1 (*OOP Design.md*)

1. **So sánh Composition vs. Inheritance ngay trong bài:**
   * **Inheritance (`<|--`)** chỉ dùng cho `Student` / `Instructor` với `Person` vì quan hệ *"là-một"* (*is-a*) đúng về mặt bản chất và tuân thủ **LSP (Liskov Substitution Principle)** — bất kỳ chỗ nào cần `Person.get_profile()` đều truyền được `Student` hoặc `Instructor`.
   * **Composition (`*--`)** dùng cho `Semester` – `Course` và `Course` – `Enrollment` vì đây là quan hệ *"gồm-có"* (*has-a*) để phân rã cấu trúc lớn thành các thành phần nhỏ cộng tác với nhau.
2. **Đóng gói (Encapsulation) & Che giấu thông tin (Information Hiding):**
   * `Enrollment._score` chỉ được thay đổi thông qua `set_score()` (kiểm tra `0.0 <= score <= 10.0`), và thường chỉ được gọi thông qua `Instructor.enter_grade()`.
   * `Student._gpa` chỉ được cập nhật thông qua `calculate_gpa()` dựa trên các môn đã có điểm và số tín chỉ (`credits`).
3. **Đơn trách nhiệm (SRP):**
   * `Enrollment` tự biết cách quy đổi điểm số sang điểm chữ (`A`, `B`, `C`, `D`, `F`) và kiểm tra đậu/rớt (`is_passed()`).
   * `Course` tự kiểm tra còn chỗ trống (`has_available_slot()`) và tính điểm trung bình của lớp (`get_average_score()`).

---

## 7. Minh họa ánh xạ từ UML sang Python (Prototype)

Đoạn mã dưới đây cho thấy cách dịch 1-1 sơ đồ UML trên sang mã nguồn Python:

```python
from datetime import date


class Person:
    """Lớp cơ sở đại diện cho một cá nhân trong trường học."""

    def __init__(self, person_id: str, full_name: str, email: str) -> None:
        self.person_id = person_id
        self.full_name = full_name
        self.email = email

    def get_profile(self) -> str:
        return f"{self.full_name} ({self.email})"


class Student(Person):
    """Đại diện cho sinh viên kế thừa từ Person."""

    def __init__(
        self,
        person_id: str,
        full_name: str,
        email: str,
        student_code: str,
        major: str,
    ) -> None:
        super().__init__(person_id, full_name, email)
        self.student_code = student_code
        self.major = major
        self._gpa: float = 0.0
        self.enrollments: list["Enrollment"] = []

    def enroll(self, course: "Course") -> "Enrollment":
        if not course.has_available_slot():
            raise ValueError(f"Môn '{course.title}' đã đủ sĩ số.")
        enrollment_id = f"ENR-{self.student_code}-{course.course_code}"
        enrollment = Enrollment(enrollment_id=enrollment_id, student=self, course=course)
        self.enrollments.append(enrollment)
        course.add_enrollment(enrollment)
        return enrollment

    def drop_course(self, course: "Course") -> None:
        target = next((e for e in self.enrollments if e.course == course), None)
        if target is None:
            raise ValueError("Sinh viên chưa đăng ký môn học này.")
        self.enrollments.remove(target)
        course.enrollments.remove(target)

    def calculate_gpa(self) -> float:
        graded = [e for e in self.enrollments if e.get_score() is not None]
        if not graded:
            self._gpa = 0.0
            return self._gpa
        total_weighted = sum((e.get_score() or 0.0) * e.course.credits for e in graded)
        total_credits = sum(e.course.credits for e in graded)
        self._gpa = round(total_weighted / total_credits, 2)
        return self._gpa

    def get_gpa(self) -> float:
        return self._gpa


class Instructor(Person):
    """Đại diện cho giảng viên kế thừa từ Person."""

    def __init__(
        self,
        person_id: str,
        full_name: str,
        email: str,
        employee_code: str,
        department: str,
    ) -> None:
        super().__init__(person_id, full_name, email)
        self.employee_code = employee_code
        self.department = department
        self.courses: list["Course"] = []

    def assign_course(self, course: "Course") -> None:
        if course not in self.courses:
            self.courses.append(course)

    def enter_grade(self, enrollment: "Enrollment", score: float) -> None:
        if enrollment.course not in self.courses:
            raise PermissionError("Giảng viên không phụ trách môn học này.")
        enrollment.set_score(score)


class Semester:
    """Đại diện cho một học kỳ quản lý các môn học được mở."""

    def __init__(
        self,
        semester_id: str,
        name: str,
        start_date: date,
        end_date: date,
    ) -> None:
        self.semester_id = semester_id
        self.name = name
        self.start_date = start_date
        self.end_date = end_date
        self.courses: list["Course"] = []

    def add_course(self, course: "Course") -> None:
        if course not in self.courses:
            self.courses.append(course)

    def is_active(self, today: date) -> bool:
        return self.start_date <= today <= self.end_date


class Course:
    """Đại diện cho một môn học được mở trong một học kỳ cụ thể."""

    def __init__(
        self,
        course_code: str,
        title: str,
        credits: int,
        max_students: int,
        instructor: Instructor,
        semester: Semester,
    ) -> None:
        self.course_code = course_code
        self.title = title
        self.credits = credits
        self.max_students = max_students
        self.instructor = instructor
        self.semester = semester
        self.enrollments: list["Enrollment"] = []

        instructor.assign_course(self)
        semester.add_course(self)

    def has_available_slot(self) -> bool:
        return len(self.enrollments) < self.max_students

    def add_enrollment(self, enrollment: "Enrollment") -> None:
        if not self.has_available_slot():
            raise ValueError("Lớp học đã đạt sĩ số tối đa.")
        self.enrollments.append(enrollment)

    def get_average_score(self) -> float:
        scores = [e.get_score() for e in self.enrollments if e.get_score() is not None]
        return round(sum(scores) / len(scores), 2) if scores else 0.0


class Enrollment:
    """Lớp trung gian lưu thông tin đăng ký và điểm của 1 sinh viên tại 1 môn."""

    def __init__(self, enrollment_id: str, student: Student, course: Course) -> None:
        self.enrollment_id = enrollment_id
        self.student = student
        self.course = course
        self.enrolled_at: date = date.today()
        self._score: float | None = None

    def set_score(self, score: float) -> None:
        if not (0.0 <= score <= 10.0):
            raise ValueError("Điểm số phải nằm trong khoảng 0.0 đến 10.0.")
        self._score = score

    def get_score(self) -> float | None:
        return self._score

    def get_letter_grade(self) -> str:
        if self._score is None:
            return "N/A"
        if self._score >= 8.5:
            return "A"
        if self._score >= 7.0:
            return "B"
        if self._score >= 5.5:
            return "C"
        if self._score >= 4.0:
            return "D"
        return "F"

    def is_passed(self) -> bool:
        return self._score is not None and self._score >= 4.0


# --- Chạy thử mô hình ---
if __name__ == "__main__":
    hk1 = Semester("2026-HK1", "Học kỳ 1 năm 2026", date(2026, 9, 1), date(2026, 12, 31))
    gv = Instructor("P001", "TS. Nguyễn Văn An", "an.nv@uni.edu.vn", "GV01", "CNTT")
    oop = Course("CS201", "Lập trình Hướng Đối tượng", credits=3, max_students=40, instructor=gv, semester=hk1)
    dsa = Course("CS202", "Cấu trúc Dữ liệu & Giải thuật", credits=4, max_students=40, instructor=gv, semester=hk1)

    sv = Student("P101", "Trần Minh Quang", "quang.tm@uni.edu.vn", "SV202601", "Khoa học Máy tính")
    enr_oop = sv.enroll(oop)
    enr_dsa = sv.enroll(dsa)

    gv.enter_grade(enr_oop, 9.0)
    gv.enter_grade(enr_dsa, 8.0)

    print(f"Sinh viên: {sv.get_profile()} | Ngành: {sv.major}")
    print(f"- {oop.title}: {enr_oop.get_score()} ({enr_oop.get_letter_grade()}) - Đậu: {enr_oop.is_passed()}")
    print(f"- {dsa.title}: {enr_dsa.get_score()} ({enr_dsa.get_letter_grade()}) - Đậu: {enr_dsa.is_passed()}")
    print(f"GPA tích lũy (theo tín chỉ): {sv.calculate_gpa()}")
```

**Kết quả mong đợi khi chạy:**

```text
Sinh viên: Trần Minh Quang (quang.tm@uni.edu.vn) | Ngành: Khoa học Máy tính
- Lập trình Hướng Đối tượng: 9.0 (A) - Đậu: True
- Cấu trúc Dữ liệu & Giải thuật: 8.0 (B) - Đậu: True
GPA tích lũy (theo tín chỉ): 8.43
```

---

## 8. Câu hỏi tự kiểm tra & Bài tập mở rộng

1. **Tư duy tách lớp trung gian:** Nếu bỏ lớp `Enrollment` và nối trực tiếp `Student "*" -- "*" Course`, ta sẽ gặp khó khăn gì khi cần lưu điểm thi (`_score`) và ngày đăng ký (`enrolled_at`)?
2. **Nâng cấp thiết kế (Vòng lặp OOD tiếp theo):** Trong thực tế, cùng một môn học `CS201 - Lập trình Hướng Đối tượng` có thể mở **3 lớp học phần** khác nhau trong cùng một học kỳ (do các giảng viên khác nhau dạy ở các phòng học khác nhau). Hãy thử tách lớp `Course` hiện tại thành 2 lớp: `Course` (thông tin học phần chuẩn) và `CourseSection` (lớp học phần mở trong học kỳ), rồi cập nhật lại sơ đồ Mermaid!
3. **Bổ sung Khoa/Ngành (`Department`):** Nếu thêm lớp `Department` quản lý nhiều `Instructor` và nhiều `Student`, mối liên kết và bội số giữa `Department` với hai lớp đó nên là gì?
