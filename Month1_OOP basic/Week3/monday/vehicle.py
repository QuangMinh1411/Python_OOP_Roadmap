"""Thực hành kế thừa đơn: Vehicle -> Car, Motorcycle.

Tham chiếu when_objects_are_alike.md: kế thừa, quan hệ "is-a",
super().__init__() và đa hình.
"""


class Vehicle:
    """Phương tiện với các thuộc tính và hành vi dùng chung."""

    def __init__(self, brand: str, model: str, year: int) -> None:
        self.brand = brand
        self.model = model
        self.year = year
        self.is_running = False

    def start(self) -> str:
        """Khởi động phương tiện; lớp con kế thừa nguyên phương thức này."""
        self.is_running = True
        return f"{self.brand} {self.model} đã khởi động."

    def stop(self) -> str:
        """Tắt động cơ."""
        self.is_running = False
        return f"{self.brand} {self.model} đã tắt động cơ."

    def get_info(self) -> str:
        return f"{self.brand} {self.model} ({self.year})"


class Car(Vehicle):
    """Ô tô là một Vehicle, bổ sung số cửa và hành vi mở cốp."""

    def __init__(
        self, brand: str, model: str, year: int, number_of_doors: int = 4
    ) -> None:
        # Tái sử dụng phần khởi tạo chung, tránh lặp lại các phép gán.
        super().__init__(brand, model, year)
        self.number_of_doors = number_of_doors

    def open_trunk(self) -> str:
        return f"Đã mở cốp xe {self.brand} {self.model}."

    def get_info(self) -> str:
        """Mở rộng thông tin của lớp cha bằng thuộc tính riêng của ô tô."""
        return f"Ô tô: {super().get_info()}, {self.number_of_doors} cửa"


class Motorcycle(Vehicle):
    """Xe máy là một Vehicle, bổ sung dung tích động cơ và chân chống."""

    def __init__(
        self, brand: str, model: str, year: int, engine_capacity: int
    ) -> None:
        super().__init__(brand, model, year)
        self.engine_capacity = engine_capacity  # Đơn vị: cc.
        self.kickstand_down = False

    def lower_kickstand(self) -> str:
        """Hạ chân chống khi đã tắt động cơ trong mô phỏng này."""
        if self.is_running:
            raise ValueError("Hãy tắt động cơ trước khi hạ chân chống.")
        self.kickstand_down = True
        return f"Đã hạ chân chống xe {self.brand} {self.model}."

    def start(self) -> str:
        """Thu chân chống rồi tái sử dụng hành vi khởi động của lớp cha."""
        self.kickstand_down = False
        return super().start()

    def get_info(self) -> str:
        return f"Xe máy: {super().get_info()}, {self.engine_capacity} cc"


def main() -> None:
    car = Car("Toyota", "Corolla", 2024)
    motorcycle = Motorcycle("Honda", "Wave", 2023, 110)

    # Đa hình: cùng lời gọi get_info(), mỗi lớp con trả thông tin riêng.
    vehicles: list[Vehicle] = [car, motorcycle]
    for vehicle in vehicles:
        print(vehicle.get_info())
        print(vehicle.start())
        print(vehicle.stop())

    # Hành vi riêng được gọi trên đối tượng tương ứng.
    print(car.open_trunk())
    print(motorcycle.lower_kickstand())


if __name__ == "__main__":
    main()
