"""Minh họa chuyển từ OOD sang Python (Prototype) - Hệ thống Quán Cà phê.

Tài liệu tham chiếu: Bai1_He_Thong_Quan_Ca_Phe.md (Mục 6 - Bước 5).
"""

from datetime import datetime


class MenuItem:
    """Đại diện cho một món đồ uống/thức ăn trong thực đơn quán cà phê."""

    SIZE_SURCHARGE = {"S": -5_000.0, "M": 0.0, "L": 8_000.0}

    def __init__(
        self,
        item_id: str,
        name: str,
        base_price: float,
        size: str = "M",
        is_available: bool = True,
    ) -> None:
        self.item_id = item_id
        self.name = name
        self.base_price = base_price
        self.size = size
        self.is_available = is_available

    def calculate_price(self) -> float:
        surcharge = self.SIZE_SURCHARGE.get(self.size, 0.0)
        return max(0.0, self.base_price + surcharge)

    def set_availability(self, status: bool) -> None:
        self.is_available = status

    def get_description(self) -> str:
        return f"{self.name} (Size {self.size}) - {self.calculate_price():,.0f} VND"


class Customer:
    """Đại diện cho khách hàng đến quán đặt đồ uống và tích điểm."""

    def __init__(self, customer_id: str, name: str, phone: str) -> None:
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self._loyalty_points: int = 0

    def place_order(self, order_id: str, items: list[MenuItem]) -> "Order":
        order = Order(order_id=order_id, customer=self)
        for item in items:
            order.add_item(item)
        return order

    def add_points(self, points: int) -> None:
        if points > 0:
            self._loyalty_points += points

    def redeem_points(self, points: int) -> float:
        if points <= 0 or points > self._loyalty_points:
            raise ValueError("Số điểm quy đổi không hợp lệ.")
        self._loyalty_points -= points
        return points * 1_000.0  # 1 điểm = 1.000 VND

    def get_points(self) -> int:
        return self._loyalty_points


class Order:
    """Đại diện cho một đơn hàng gắn với khách hàng và danh sách món."""

    def __init__(self, order_id: str, customer: Customer) -> None:
        self.order_id = order_id
        self.customer = customer
        self.items: list[MenuItem] = []
        self.status: str = "pending"
        self.created_at: datetime = datetime.now()

    def add_item(self, item: MenuItem) -> None:
        if self.status != "pending":
            raise ValueError(
                "Chỉ có thể thêm món khi đơn hàng đang ở trạng thái pending."
            )
        if not item.is_available:
            raise ValueError(f"Món '{item.name}' hiện đang tạm hết.")
        self.items.append(item)

    def remove_item(self, item: MenuItem) -> None:
        if self.status != "pending":
            raise ValueError("Không thể xóa món sau khi đơn đã xử lý.")
        self.items.remove(item)

    def calculate_total(self, discount: float = 0.0) -> float:
        subtotal = sum(item.calculate_price() for item in self.items)
        return max(0.0, subtotal - discount)

    def update_status(self, new_status: str) -> None:
        self.status = new_status


class Payment:
    """Xử lý giao dịch thanh toán và tạo biên lai cho đơn hàng."""

    def __init__(
        self, payment_id: str, order: Order, amount: float, method: str
    ) -> None:
        self.payment_id = payment_id
        self.order = order
        self.amount = amount
        self.method = method
        self._is_paid: bool = False

    def process_payment(self) -> bool:
        if self._is_paid or not self.order.items:
            return False
        self._is_paid = True
        self.order.update_status("paid")
        earned_points = int(self.amount // 10_000)  # 10.000 VND = 1 điểm
        self.order.customer.add_points(earned_points)
        return True

    def refund(self) -> bool:
        if not self._is_paid:
            return False
        self._is_paid = False
        self.order.update_status("cancelled")
        return True

    def generate_receipt(self) -> str:
        item_lines = "\n".join(
            f"  - {item.get_description()}" for item in self.order.items
        )
        return (
            f"=== HÓA ĐƠN #{self.payment_id} ===\n"
            f"Đơn hàng: {self.order.order_id} | Khách: {self.order.customer.name}\n"
            f"{item_lines}\n"
            f"Phương thức: {self.method.upper()} | Tổng thanh toán: {self.amount:,.0f} VND\n"
            f"Trạng thái: {'ĐÃ THANH TOÁN' if self._is_paid else 'CHƯA THANH TOÁN'}"
        )


class Barista:
    """Nhân viên tiếp nhận, pha chế và hoàn tất đơn hàng."""

    def __init__(self, employee_id: str, name: str) -> None:
        self.employee_id = employee_id
        self.name = name
        self.active_orders: list[Order] = []
        self.is_available: bool = True

    def accept_order(self, order: Order) -> None:
        if order.status != "paid":
            raise ValueError("Barista chỉ nhận đơn hàng đã thanh toán.")
        self.active_orders.append(order)

    def prepare_order(self, order: Order) -> None:
        if order in self.active_orders:
            order.update_status("preparing")

    def complete_order(self, order: Order) -> None:
        if order in self.active_orders:
            order.update_status("ready")
            self.active_orders.remove(order)


# --- Chạy thử kịch bản nghiệp vụ ---
if __name__ == "__main__":
    # 1. Khởi tạo thực đơn
    coffee = MenuItem("CF01", "Cà phê sữa đá", base_price=30_000, size="L")
    tea = MenuItem("TR02", "Trà đào cam sả", base_price=40_000, size="M")

    # 2. Khách hàng đặt đơn
    customer = Customer("CUS01", "Minh Quang", "0901234567")
    order = customer.place_order("ORD001", [coffee, tea])

    # 3. Thanh toán & in hóa đơn
    total = order.calculate_total()
    payment = Payment("PAY001", order, amount=total, method="qr")
    payment.process_payment()
    print(payment.generate_receipt())
    print(f"Điểm tích lũy hiện tại của {customer.name}: {customer.get_points()} điểm\n")

    # 4. Barista tiếp nhận và pha chế
    barista = Barista("BAR01", "Lan Anh")
    barista.accept_order(order)
    barista.prepare_order(order)
    barista.complete_order(order)
    print(f"Trạng thái đơn {order.order_id} sau khi pha chế: {order.status}")
