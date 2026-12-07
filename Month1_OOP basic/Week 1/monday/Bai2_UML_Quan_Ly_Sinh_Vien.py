"""Minh họa ánh xạ từ UML sang Python (Prototype) - Hệ thống Quản lý Sinh viên.

Tài liệu tham chiếu: Bai2_UML_Quan_Ly_Sinh_Vien.md (Mục 7).
"""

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
        enrollment = Enrollment(
            enrollment_id=enrollment_id, student=self, course=course
        )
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
        total_weighted = sum(
            (e.get_score() or 0.0) * e.course.credits for e in graded
        )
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
        scores = [
            score
            for e in self.enrollments
            if (score := e.get_score()) is not None
        ]
        return round(sum(scores) / len(scores), 2) if scores else 0.0


class Enrollment:
    """Lớp trung gian lưu thông tin đăng ký và điểm của 1 sinh viên tại 1 môn."""

    def __init__(
        self, enrollment_id: str, student: Student, course: Course
    ) -> None:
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
    hk1 = Semester(
        "2026-HK1", "Học kỳ 1 năm 2026", date(2026, 9, 1), date(2026, 12, 31)
    )
    gv = Instructor(
        "P001", "TS. Nguyễn Văn An", "an.nv@uni.edu.vn", "GV01", "CNTT"
    )
    oop = Course(
        "CS201",
        "Lập trình Hướng Đối tượng",
        credits=3,
        max_students=40,
        instructor=gv,
        semester=hk1,
    )
    dsa = Course(
        "CS202",
        "Cấu trúc Dữ liệu & Giải thuật",
        credits=4,
        max_students=40,
        instructor=gv,
        semester=hk1,
    )

    sv = Student(
        "P101",
        "Trần Minh Quang",
        "quang.tm@uni.edu.vn",
        "SV202601",
        "Khoa học Máy tính",
    )
    enr_oop = sv.enroll(oop)
    enr_dsa = sv.enroll(dsa)

    gv.enter_grade(enr_oop, 9.0)
    gv.enter_grade(enr_dsa, 8.0)

    print(f"Sinh viên: {sv.get_profile()} | Ngành: {sv.major}")
    print(
        f"- {oop.title}: {enr_oop.get_score()} ({enr_oop.get_letter_grade()}) - Đậu: {enr_oop.is_passed()}"
    )
    print(
        f"- {dsa.title}: {enr_dsa.get_score()} ({enr_dsa.get_letter_grade()}) - Đậu: {enr_dsa.is_passed()}"
    )
    print(f"GPA tích lũy (theo tín chỉ): {sv.calculate_gpa()}")
