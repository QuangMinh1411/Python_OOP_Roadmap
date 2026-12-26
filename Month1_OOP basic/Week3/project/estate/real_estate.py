"""Bài ôn luyện 1. Quản lý nhà riêng và căn hộ cho thuê hoặc bán."""

from dataclasses import dataclass
from math import isfinite


def positive_int(value: int, label: str) -> int:
    if type(value) is not int or value <= 0:
        raise ValueError(f"{label} phải là số nguyên dương.")
    return value


@dataclass(frozen=True)
class Lease:
    tenant: str
    monthly_rent: int
    months: int

    @property
    def total_rent(self) -> int:
        return self.monthly_rent * self.months


@dataclass(frozen=True)
class Sale:
    buyer: str
    price: int


class Property:
    """Một tài sản có tối đa một giao dịch tại một thời điểm."""

    def __init__(self, property_id: str, address: str, area_m2: float) -> None:
        super().__init__()
        if not property_id.strip() or not address.strip():
            raise ValueError("Mã và địa chỉ bất động sản không được để trống.")
        if type(area_m2) not in (int, float) or not isfinite(area_m2) or area_m2 <= 0:
            raise ValueError("Diện tích phải là số dương hữu hạn.")
        self._property_id = property_id.strip()
        self.address = address.strip()
        self.area_m2 = area_m2
        self._transaction: Lease | Sale | None = None

    @property
    def property_id(self) -> str:
        return self._property_id

    @property
    def transaction(self) -> Lease | Sale | None:
        return self._transaction

    @property
    def is_available(self) -> bool:
        return self.transaction is None

    @property
    def status(self) -> str:
        """Trạng thái mặc định khi các mixin đã chuyển tiếp đến Property."""
        return "Còn trống" if self.is_available else "Đã giao dịch"

    def _record(self, transaction: Lease | Sale) -> None:
        if not self.is_available:
            raise ValueError(f"{self.property_id} không còn trống ({self.status}).")
        self._transaction = transaction

    def describe(self) -> str:
        return f"{self.property_id} | {self.address} | {self.area_m2:g} m²"


class RentalMixin:
    """Thêm thao tác cho thuê và kết thúc hợp đồng cho bất động sản."""

    @property
    def status(self) -> str:
        if isinstance(self.transaction, Lease):
            return "Đang cho thuê"
        return super().status

    def rent(self, tenant: str, monthly_rent: int, months: int) -> Lease:
        if not tenant.strip():
            raise ValueError("Tên người thuê không được để trống.")
        lease = Lease(
            tenant.strip(),
            positive_int(monthly_rent, "Tiền thuê mỗi tháng"),
            positive_int(months, "Số tháng thuê"),
        )
        self._record(lease)
        return lease

    def end_lease(self) -> None:
        if not isinstance(self.transaction, Lease):
            raise ValueError("Bất động sản không có hợp đồng thuê còn hiệu lực.")
        self._transaction = None


class SaleMixin:
    """Ghi nhận giao dịch bán và nhận diện trạng thái đã bán."""

    @property
    def status(self) -> str:
        if isinstance(self.transaction, Sale):
            return "Đã bán"
        return super().status

    def sell(self, buyer: str, price: int) -> Sale:
        if not buyer.strip():
            raise ValueError("Tên người mua không được để trống.")
        sale = Sale(buyer.strip(), positive_int(price, "Giá bán"))
        self._record(sale)
        return sale


class House(RentalMixin, SaleMixin, Property):
    def __init__(
        self, property_id: str, address: str, area_m2: float, floors: int
    ) -> None:
        super().__init__(property_id=property_id, address=address, area_m2=area_m2)
        self.floors = positive_int(floors, "Số tầng của nhà")

    def describe(self) -> str:
        return f"{super().describe()} | Nhà riêng {self.floors} tầng"


class Apartment(RentalMixin, SaleMixin, Property):
    def __init__(
        self, property_id: str, address: str, area_m2: float, floor: int
    ) -> None:
        super().__init__(property_id=property_id, address=address, area_m2=area_m2)
        self.floor = positive_int(floor, "Tầng của căn hộ")

    def describe(self) -> str:
        return f"{super().describe()} | Căn hộ tầng {self.floor}"


class PropertyRegistry:
    def __init__(self) -> None:
        self._properties: dict[str, Property] = {}

    def add(self, item: Property) -> None:
        if item.property_id in self._properties:
            raise ValueError(f"Mã bất động sản đã tồn tại: {item.property_id}")
        self._properties[item.property_id] = item

    def find(self, property_id: str) -> Property | None:
        return self._properties.get(property_id.strip())

    def available(self) -> list[Property]:
        return [item for item in self._properties.values() if item.is_available]


def main() -> None:
    registry = PropertyRegistry()
    house = House("N01", "12 Nguyễn Du", 120, floors=3)
    apartment = Apartment("CH01", "Chung cư An Bình", 68.5, floor=8)
    registry.add(house)
    registry.add(apartment)

    print("Bất động sản còn trống ban đầu")
    for item in registry.available():
        print(item.describe())

    lease = house.rent("Lan", monthly_rent=12_000_000, months=6)
    print(
        f"\n{house.property_id} | {house.status} | {lease.tenant} | "
        f"{lease.months} tháng | Tổng tiền thuê {lease.total_rent:,} VND"
    )

    sale = apartment.sell("Minh", price=2_500_000_000)
    print(
        f"{apartment.property_id} | {apartment.status} | {sale.buyer} | "
        f"Giá bán {sale.price:,} VND"
    )

    house.end_lease()
    print("\nBất động sản còn trống sau khi kết thúc hợp đồng thuê")
    for item in registry.available():
        print(item.describe())

    print()
    for model in (House, Apartment):
        print("MRO:", " -> ".join(cls.__name__ for cls in model.__mro__))


if __name__ == "__main__":
    main()
