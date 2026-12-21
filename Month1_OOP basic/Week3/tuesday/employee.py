"""Kế thừa và ghi đè phương thức: Employee -> Manager.

Tham chiếu when_objects_are_alike.md: kế thừa, super() và đa hình.
"""


class Employee:
    """Nhân viên có tên, mức lương và thưởng tính theo tỷ lệ lương."""

    def __init__(self, name: str, salary: float) -> None:
        if not name.strip():
            raise ValueError("Tên nhân viên không được để trống.")
        if not salary >= 0:
            raise ValueError("Lương không được âm.")
        self.name = name.strip()
        self.salary = salary

    def calculate_bonus(self, bonus_rate: float = 0.1) -> float:
        """Tính thưởng cơ bản; 0.1 tương ứng 10% lương."""
        if not 0 <= bonus_rate <= 1:
            raise ValueError("Tỷ lệ thưởng phải nằm trong khoảng từ 0 đến 1.")
        return self.salary * bonus_rate

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, salary={self.salary!r})"


class Manager(Employee):
    """Quản lý có thêm phòng ban và phụ cấp quản lý cố định."""

    def __init__(
        self,
        name: str,
        salary: float,
        department: str,
        management_allowance: float,
    ) -> None:
        super().__init__(name, salary)
        if not department.strip():
            raise ValueError("Tên phòng ban không được để trống.")
        if not management_allowance >= 0:
            raise ValueError("Phụ cấp quản lý không được âm.")
        self.department = department.strip()
        self.management_allowance = management_allowance

    def calculate_bonus(self, bonus_rate: float = 0.1) -> float:
        """Lấy thưởng cơ bản từ lớp cha rồi cộng phụ cấp quản lý."""
        return super().calculate_bonus(bonus_rate) + self.management_allowance

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(name={self.name!r}, salary={self.salary!r}, "
            f"department={self.department!r}, "
            f"management_allowance={self.management_allowance!r})"
        )


def main() -> None:
    employee = Employee("Lan", 20_000_000)
    manager = Manager("Minh", 30_000_000, "Kỹ thuật", 5_000_000)

    # Cùng lời gọi nhưng Manager dùng phương thức đã ghi đè.
    employees: list[Employee] = [employee, manager]
    for person in employees:
        print(person)
        print(f"Thưởng mặc định (10%): {person.calculate_bonus():,.0f} VND")
        print(f"Thưởng với tỷ lệ 20%: {person.calculate_bonus(0.2):,.0f} VND")
        print()


if __name__ == "__main__":
    main()
