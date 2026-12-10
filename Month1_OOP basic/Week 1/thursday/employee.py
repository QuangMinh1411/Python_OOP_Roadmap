"""Bài thực hành Week 1 - Thursday (Class Attribute vs. Instance Attribute): Lớp Employee.

Áp dụng các nguyên lý từ Class.md (Chương 2):
- Khai báo và khởi tạo đầy đủ thuộc tính trong `__init__()` (Mục 2.3.3).
- Chú thích kiểu dữ liệu (Type hints) đầy đủ với `ClassVar` để vượt qua kiểm tra `mypy` (Mục 2.3.2 & 2.3.3).
- Phân biệt rõ Class Attribute (`company_name`, `employee_count`) dùng chung cho toàn bộ lớp
  và Instance Attribute (`name`, `salary`) riêng biệt của từng đối tượng.
"""

from __future__ import annotations

from typing import ClassVar


class Employee:
    """Đại diện cho một nhân viên thuộc công ty.

    Class Attributes:
        company_name: Tên công ty dùng chung cho mọi nhân viên.
        employee_count: Bộ đếm tổng số nhân viên đã được khởi tạo (tự động tăng).

    Instance Attributes:
        name: Tên của từng nhân viên.
        salary: Mức lương riêng của từng nhân viên.
    """

    company_name: ClassVar[str] = "TechCorp Vietnam"
    employee_count: ClassVar[int] = 0

    def __init__(self, name: str, salary: float) -> None:
        """Khởi tạo một nhân viên mới và tự động tăng `employee_count`.

        Args:
            name: Tên nhân viên (không được để trống).
            salary: Mức lương của nhân viên (không được âm).

        Raises:
            ValueError: Nếu `name` rỗng hoặc `salary` < 0.
        """
        if not name.strip():
            raise ValueError("Tên nhân viên không được để trống.")
        if salary < 0:
            raise ValueError("Lương nhân viên không được âm.")

        self.name: str = name.strip()
        self.salary: float = float(salary)

        # Tăng trên lớp `Employee` (không dùng `self.employee_count += 1` vì sẽ tạo
        # instance attribute mới che khuất class attribute của đối tượng đó).
        Employee.employee_count += 1

    def give_raise(self, amount: float) -> None:
        """Tăng lương cho riêng nhân viên hiện tại.

        Args:
            amount: Khoản tiền tăng thêm (phải lớn hơn 0).

        Raises:
            ValueError: Nếu `amount` <= 0.
        """
        if amount <= 0:
            raise ValueError("Số tiền tăng lương phải lớn hơn 0.")
        self.salary += float(amount)

    @classmethod
    def change_company(cls, new_name: str) -> None:
        """Cập nhật tên công ty (class attribute) cho toàn bộ lớp."""
        if not new_name.strip():
            raise ValueError("Tên công ty không được để trống.")
        cls.company_name = new_name.strip()

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"name={self.name!r}, "
            f"salary={self.salary:,.0f}, "
            f"company_name={self.company_name!r})"
        )


if __name__ == "__main__":
    # 1. Trước khi tạo nhân viên nào, employee_count = 0
    assert Employee.employee_count == 0
    print(f"Ban đầu -> Công ty: {Employee.company_name}, Số nhân viên: {Employee.employee_count}")

    # 2. Khởi tạo các nhân viên và kiểm tra employee_count tự tăng
    emp1 = Employee("Minh Quang", 18_000_000)
    assert Employee.employee_count == 1
    assert emp1.employee_count == 1
    assert emp1.salary == 18_000_000.0

    emp2 = Employee("Lan Anh", 22_000_000)
    assert Employee.employee_count == 2
    assert emp1.employee_count == 2
    assert emp2.employee_count == 2
    assert emp2.salary == 22_000_000.0

    print("Nhân viên 1:", emp1)
    print("Nhân viên 2:", emp2)

    # 3. Instance attribute `salary` độc lập giữa các đối tượng
    emp1.give_raise(2_000_000)
    assert emp1.salary == 20_000_000.0
    assert emp2.salary == 22_000_000.0
    print(f"Sau khi tăng lương emp1 -> emp1: {emp1.salary:,.0f}, emp2: {emp2.salary:,.0f}")

    # 4. Class attribute `company_name` dùng chung; đổi trên lớp sẽ phản ánh ở mọi instance
    Employee.change_company("Antigravity Solutions")
    assert emp1.company_name == "Antigravity Solutions"
    assert emp2.company_name == "Antigravity Solutions"
    print(f"Sau khi đổi tên công ty -> emp1: {emp1.company_name}, emp2: {emp2.company_name}")

    # 5. Kiểm chứng vị trí lưu trữ trong __dict__ (Class vs. Instance)
    assert "company_name" in Employee.__dict__
    assert "employee_count" in Employee.__dict__
    assert "salary" in emp1.__dict__
    assert "company_name" not in emp1.__dict__
    assert "employee_count" not in emp1.__dict__

    # 6. Kiểm tra validation: khởi tạo lỗi KHÔNG làm tăng employee_count
    count_before_error = Employee.employee_count
    for case_name, action in [
        ("Tên rỗng", lambda: Employee("   ", 10_000_000)),
        ("Lương âm", lambda: Employee("Test", -5_000_000)),
        ("Tăng lương <= 0", lambda: emp1.give_raise(0)),
        ("Đổi tên công ty rỗng", lambda: Employee.change_company("  ")),
    ]:
        try:
            action()
            raise AssertionError(f"Mong đợi ValueError cho trường hợp: {case_name}")
        except ValueError as err:
            print(f"[OK] {case_name} -> bắt được ValueError: {err}")

    assert Employee.employee_count == count_before_error
    print(f"\nTổng số nhân viên cuối cùng: {Employee.employee_count}")
    print("Tất cả kiểm thử cho Employee đều đạt!")
