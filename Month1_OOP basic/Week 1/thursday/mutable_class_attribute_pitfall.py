"""Minh họa lỗi phổ biến khi dùng mutable object (list/dict) làm Class Attribute và cách sửa.

Bối cảnh (Week 1 - Thursday: Class Attribute vs. Instance Attribute):
- Khi khai báo `skills: list[str] = []` hoặc `bonuses: dict[str, float] = {}` trực tiếp
  trong thân lớp (class body), Python chỉ tạo DUY NHẤT một đối tượng list/dict và lưu
  trong `Class.__dict__`.
- Mọi thực thể (instance) khi thực hiện thao tác thay đổi tại chỗ (in-place mutation như
  `.append()`, `dict[key] = value`) sẽ vô tình sửa chung một đối tượng trong bộ nhớ, gây
  rò rỉ trạng thái giữa các đối tượng độc lập.
- Cách sửa chuẩn: Khởi tạo đối tượng `list`/`dict` mới trong `__init__()` (và dùng `None`
  làm giá trị mặc định cho tham số tùy chọn, tránh bẫy mutable default argument).
"""

from __future__ import annotations


# =============================================================================
# 1. CÁCH VIẾT SAI (ANTI-PATTERN): Dùng mutable list/dict làm class attribute
# =============================================================================
class BuggyEmployee:
    """Lớp MINH HỌA LỖI: dùng list và dict làm class attribute cho dữ liệu riêng của từng nhân viên."""

    # LỖI: Cả `skills` và `bonuses` được tạo MỘT LẦN DUY NHẤT khi định nghĩa lớp,
    # sau đó bị chia sẻ chung giữa TẤT CẢ các instance của BuggyEmployee.
    skills: list[str] = []
    bonuses: dict[str, float] = {}

    def __init__(self, name: str) -> None:
        self.name: str = name

    def add_skill(self, skill: str) -> None:
        # `self.skills` không có trong `self.__dict__` nên Python tra cứu lên `BuggyEmployee.skills`
        # rồi gọi `.append()` làm thay đổi trực tiếp list dùng chung!
        self.skills.append(skill)

    def add_bonus(self, quarter: str, amount: float) -> None:
        # Tương tự: mutate trực tiếp dict dùng chung trên lớp!
        self.bonuses[quarter] = amount

    def __repr__(self) -> str:
        return f"BuggyEmployee(name={self.name!r}, skills={self.skills}, bonuses={self.bonuses})"


# =============================================================================
# 2. CÁCH SỬA ĐÚNG (BEST PRACTICE): Khởi tạo list/dict mới trong __init__
# =============================================================================
class FixedEmployee:
    """Lớp ĐÃ SỬA: mỗi nhân viên sở hữu bản sao `skills` (list) và `bonuses` (dict) riêng."""

    def __init__(
        self,
        name: str,
        skills: list[str] | None = None,
        bonuses: dict[str, float] | None = None,
    ) -> None:
        """Khởi tạo nhân viên với danh sách kỹ năng và thưởng hoàn toàn độc lập.

        Lưu ý: Không viết `skills: list[str] = []` ngay trong chữ ký hàm vì sẽ vướng
        lỗi tương tự (mutable default argument). Thay vào đó dùng `None` và tạo mới
        (hoặc sao chép nông `list(...)` / `dict(...)`) bên trong `__init__`.
        """
        if not name.strip():
            raise ValueError("Tên nhân viên không được để trống.")

        self.name: str = name.strip()
        self.skills: list[str] = list(skills) if skills is not None else []
        self.bonuses: dict[str, float] = dict(bonuses) if bonuses is not None else {}

    def add_skill(self, skill: str) -> None:
        self.skills.append(skill)

    def add_bonus(self, quarter: str, amount: float) -> None:
        self.bonuses[quarter] = amount

    def __repr__(self) -> str:
        return f"FixedEmployee(name={self.name!r}, skills={self.skills}, bonuses={self.bonuses})"


def demo_buggy_version() -> None:
    """Chứng minh rò rỉ dữ liệu khi dùng list/dict làm class attribute."""
    print("=== 1. MINH HỌA LỖI (BuggyEmployee) ===")
    emp1 = BuggyEmployee("Minh Quang")
    emp2 = BuggyEmployee("Lan Anh")

    emp1.add_skill("Python")
    emp1.add_bonus("Q1", 5_000_000)

    emp2.add_skill("SQL")
    emp2.add_bonus("Q2", 3_000_000)

    print("emp1:", emp1)
    print("emp2:", emp2)
    print(f"id(emp1.skills) == id(emp2.skills) == id(BuggyEmployee.skills)? "
          f"{emp1.skills is emp2.skills is BuggyEmployee.skills}")
    print(f"id(emp1.bonuses) == id(emp2.bonuses) == id(BuggyEmployee.bonuses)? "
          f"{emp1.bonuses is emp2.bonuses is BuggyEmployee.bonuses}")
    print("emp1.__dict__:", emp1.__dict__)  # Chỉ có 'name', KHÔNG có 'skills' hay 'bonuses'!

    # Xác nhận lỗi rò rỉ trạng thái đã thực sự xảy ra:
    assert emp1.skills is emp2.skills is BuggyEmployee.skills
    assert emp1.bonuses is emp2.bonuses is BuggyEmployee.bonuses
    assert emp1.skills == ["Python", "SQL"]  # emp1 bị dính kỹ năng 'SQL' của emp2!
    assert emp2.bonuses == {"Q1": 5_000_000, "Q2": 3_000_000}  # emp2 bị dính thưởng Q1 của emp1!
    assert "skills" not in emp1.__dict__
    assert "bonuses" not in emp1.__dict__

    # Bẫy phụ: gán lại bằng `=` (rebind) chỉ tách riêng instance hiện tại,
    # còn instance khác vẫn trỏ về class attribute đã bị nhiễm dữ liệu.
    emp1.skills = ["Go"]
    assert emp1.skills is not emp2.skills
    assert "skills" in emp1.__dict__
    assert emp2.skills == ["Python", "SQL"]
    print("Sau khi rebind `emp1.skills = ['Go']`:")
    print("  emp1.__dict__:", emp1.__dict__)
    print("  emp2.skills vẫn trỏ lên class attribute:", emp2.skills)


def demo_fixed_version() -> None:
    """Chứng minh dữ liệu tách biệt hoàn toàn khi khởi tạo trong __init__()."""
    print("\n=== 2. CÁCH SỬA ĐÚNG (FixedEmployee) ===")
    emp1 = FixedEmployee("Minh Quang")
    emp2 = FixedEmployee("Lan Anh")

    emp1.add_skill("Python")
    emp1.add_bonus("Q1", 5_000_000)

    emp2.add_skill("SQL")
    emp2.add_bonus("Q2", 3_000_000)

    print("emp1:", emp1)
    print("emp2:", emp2)
    print(f"emp1.skills is emp2.skills? {emp1.skills is emp2.skills}")
    print(f"emp1.bonuses is emp2.bonuses? {emp1.bonuses is emp2.bonuses}")
    print("emp1.__dict__:", emp1.__dict__)
    print("emp2.__dict__:", emp2.__dict__)

    # Xác nhận hai instance hoàn toàn độc lập:
    assert emp1.skills is not emp2.skills
    assert emp1.bonuses is not emp2.bonuses
    assert emp1.skills == ["Python"]
    assert emp2.skills == ["SQL"]
    assert emp1.bonuses == {"Q1": 5_000_000}
    assert emp2.bonuses == {"Q2": 3_000_000}
    assert "skills" in emp1.__dict__ and "bonuses" in emp1.__dict__

    # Xác nhận thêm: truyền list/dict từ bên ngoài vào cũng không bị ảnh hưởng ngược
    external_skills = ["Docker"]
    emp3 = FixedEmployee("Hoàng Nam", skills=external_skills)
    external_skills.append("Kubernetes")
    assert emp3.skills == ["Docker"]
    print("emp3 (cô lập khỏi external_skills):", emp3)


if __name__ == "__main__":
    demo_buggy_version()
    demo_fixed_version()
    print("\nTất cả kiểm chứng minh họa lỗi và cách sửa đều đạt!")
