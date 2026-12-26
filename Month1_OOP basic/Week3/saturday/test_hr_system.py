"""Kiểm thử tính lương, quản lý nhân sự và xuất CSV."""

import csv
import unittest
from io import StringIO

if __package__:
    from .hr_system import FullTimeEmployee, HRSystem, Intern, PartTimeEmployee
else:
    from hr_system import FullTimeEmployee, HRSystem, Intern, PartTimeEmployee


class HRSystemTests(unittest.TestCase):
    def setUp(self) -> None:
        self.hr = HRSystem()
        self.hr.add(FullTimeEmployee("NV01", "Nguyễn Lan", 20_000_000))
        self.hr.add(PartTimeEmployee("NV02", "Trần, Minh", 80_000, 60))
        self.hr.add(Intern("NV03", "Lê An", 3_000_000))

    def test_report_and_total_payroll(self) -> None:
        output = StringIO()
        self.hr.export_report(output)
        output.seek(0)
        self.assertEqual(
            list(csv.reader(output)),
            [
                ["Mã nhân viên", "Họ tên", "Loại nhân viên", "Thu nhập (VND)"],
                ["NV01", "Nguyễn Lan", "FullTimeEmployee", "20000000"],
                ["NV02", "Trần, Minh", "PartTimeEmployee", "4800000"],
                ["NV03", "Lê An", "Intern", "3000000"],
            ],
        )
        self.assertEqual(self.hr.total_payroll(), 27_800_000)

    def test_empty_registry_is_independent(self) -> None:
        empty = HRSystem()
        output = StringIO()
        empty.export_report(output)
        self.assertEqual(len(output.getvalue().splitlines()), 1)
        self.assertEqual(empty.total_payroll(), 0)

    def test_duplicate_id_keeps_original_employee(self) -> None:
        original = self.hr.find("NV01")
        with self.assertRaises(ValueError):
            self.hr.add(Intern(" NV01 ", "Bình", 0))
        self.assertIs(self.hr.find("NV01"), original)

    def test_remove_updates_payroll(self) -> None:
        person = self.hr.find("NV02")
        self.assertIs(self.hr.remove("NV02"), person)
        self.assertIsNone(self.hr.find("NV02"))
        self.assertEqual(self.hr.total_payroll(), 23_000_000)
        with self.assertRaises(KeyError):
            self.hr.remove("NV02")

    def test_zero_hours(self) -> None:
        person = PartTimeEmployee("NV04", "Bình", 80_000, 0)
        self.assertEqual(person.calculate_salary(), 0)

    def test_invalid_employee_data(self) -> None:
        with self.assertRaises(ValueError):
            Intern(" ", "An", 0)
        with self.assertRaises(ValueError):
            Intern("NV04", " ", 0)
        with self.assertRaises(ValueError):
            FullTimeEmployee("NV04", "An", -1)
        with self.assertRaises(ValueError):
            PartTimeEmployee("NV04", "An", 80_000, -1)
        with self.assertRaises(ValueError):
            PartTimeEmployee("NV04", "An", -1, 60)
        with self.assertRaises(ValueError):
            Intern("NV04", "An", -1)


if __name__ == "__main__":
    unittest.main()
