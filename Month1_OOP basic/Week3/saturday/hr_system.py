"""Bài 1. Quản lý nhân sự và xuất báo cáo thu nhập tháng."""

import argparse
import csv
import sys
from abc import ABC, abstractmethod
from pathlib import Path
from typing import TextIO


def non_negative(value: int, field: str) -> int:
    if type(value) is not int or value < 0:
        raise ValueError(f"{field} phải là số nguyên không âm.")
    return value


class Employee(ABC):
    def __init__(self, employee_id: str, name: str) -> None:
        if not employee_id.strip() or not name.strip():
            raise ValueError("Mã và tên nhân viên không được để trống.")
        self._employee_id = employee_id.strip()
        self.name = name.strip()

    @property
    def employee_id(self) -> str:
        """Mã dùng để tra cứu nhân viên trong danh sách."""
        return self._employee_id

    @abstractmethod
    def calculate_salary(self) -> int:
        """Trả về thu nhập trong tháng, tính bằng VND."""


class FullTimeEmployee(Employee):
    def __init__(self, employee_id: str, name: str, monthly_salary: int) -> None:
        super().__init__(employee_id, name)
        self.monthly_salary = non_negative(monthly_salary, "Lương tháng")

    def calculate_salary(self) -> int:
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(
        self, employee_id: str, name: str, hourly_rate: int, hours_worked: int
    ) -> None:
        super().__init__(employee_id, name)
        self.hourly_rate = non_negative(hourly_rate, "Đơn giá mỗi giờ")
        self.hours_worked = non_negative(hours_worked, "Số giờ làm")

    def calculate_salary(self) -> int:
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, employee_id: str, name: str, stipend: int) -> None:
        super().__init__(employee_id, name)
        self.stipend = non_negative(stipend, "Trợ cấp tháng")

    def calculate_salary(self) -> int:
        return self.stipend


class EmployeeRegistry:
    def __init__(self) -> None:
        self._employees: dict[str, Employee] = {}

    def add(self, employee: Employee) -> None:
        if employee.employee_id in self._employees:
            raise ValueError(f"Mã nhân viên đã tồn tại: {employee.employee_id}")
        self._employees[employee.employee_id] = employee

    def find(self, employee_id: str) -> Employee | None:
        return self._employees.get(employee_id.strip())

    def remove(self, employee_id: str) -> Employee:
        return self._employees.pop(employee_id.strip())

    def total_payroll(self) -> int:
        return sum(person.calculate_salary() for person in self._employees.values())


class ReportMixin:
    """Xuất CSV từ danh sách nhân viên do lớp chủ quản lý."""

    _employees: dict[str, Employee]

    def export_report(self, output: TextIO) -> None:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(["Mã nhân viên", "Họ tên", "Loại nhân viên", "Thu nhập (VND)"])
        for person in self._employees.values():
            writer.writerow(
                [
                    person.employee_id,
                    person.name,
                    type(person).__name__,
                    person.calculate_salary(),
                ]
            )


class HRSystem(ReportMixin, EmployeeRegistry):
    """Kết hợp quản lý nhân sự và xuất báo cáo."""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, help="Đường dẫn lưu báo cáo CSV")
    args = parser.parse_args()

    hr = HRSystem()
    hr.add(FullTimeEmployee("NV01", "Nguyễn Lan", monthly_salary=20_000_000))
    hr.add(PartTimeEmployee("NV02", "Trần Minh", hourly_rate=80_000, hours_worked=60))
    hr.add(Intern("NV03", "Lê An", stipend=3_000_000))

    if args.csv:
        with args.csv.open("w", encoding="utf-8-sig", newline="") as output:
            hr.export_report(output)
        print(f"Đã lưu báo cáo tại {args.csv}")
    else:
        hr.export_report(sys.stdout)
    print(f"\nTổng thu nhập tháng: {hr.total_payroll():,} VND")
    print("MRO:", " -> ".join(cls.__name__ for cls in HRSystem.__mro__))


if __name__ == "__main__":
    main()
