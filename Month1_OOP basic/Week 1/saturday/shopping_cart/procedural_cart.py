"""TRƯỚC KHI REFACTOR (Before): Script quản lý giỏ hàng viết theo kiểu thủ tục (Procedural).

Mục đích: Minh họa các vấn đề thiết kế thường gặp khi viết mã theo kiểu kịch bản thủ tục
(tham chiếu `OOP Design.md` - Mục 1.8.1):
1. Lạm dụng biến toàn cục (`CATALOG`, `CART`, `ACTIVE_COUPON`) -> không thể quản lý nhiều giỏ hàng độc lập.
2. Dữ liệu lưu bằng `dict` thô -> dễ sai tên khóa (key typo), không có đóng gói hay kiểm tra ràng buộc tập trung.
3. Chuỗi `if/elif` cứng nhắc cho mã giảm giá -> vi phạm Open/Closed Principle (OCP).
4. Trộn lẫn logic nghiệp vụ, tính thuế/giảm giá, trừ tồn kho và định dạng in hóa đơn (`print`) trong cùng các hàm -> vi phạm Single Responsibility Principle (SRP).
"""

from __future__ import annotations

VAT_RATE = 0.08

# Biến toàn cục (Global mutable state)
CATALOG: dict[str, dict[str, object]] = {
    "KB-001": {"name": "Bàn phím cơ Keychron K2", "price": 1_850_000.0, "stock": 5},
    "MS-002": {"name": "Chuột Logitech MX Master 3S", "price": 2_200_000.0, "stock": 3},
    "PD-003": {"name": "Lót chuột cỡ lớn", "price": 180_000.0, "stock": 10},
}

CART: list[dict[str, object]] = []
ACTIVE_COUPON: str | None = None


def add_to_cart(sku: str, quantity: int) -> None:
    if quantity <= 0:
        raise ValueError("Số lượng phải lớn hơn 0.")
    if sku not in CATALOG:
        raise KeyError(f"Không tìm thấy sản phẩm mã '{sku}'.")

    product = CATALOG[sku]
    stock = int(product["stock"])  # type: ignore[arg-type]

    for item in CART:
        if item["sku"] == sku:
            new_qty = int(item["quantity"]) + quantity  # type: ignore[arg-type]
            if new_qty > stock:
                raise ValueError(f"Vượt quá tồn kho cho '{sku}' (còn {stock}).")
            item["quantity"] = new_qty
            return

    if quantity > stock:
        raise ValueError(f"Vượt quá tồn kho cho '{sku}' (còn {stock}).")

    CART.append(
        {
            "sku": sku,
            "name": product["name"],
            "unit_price": float(product["price"]),  # type: ignore[arg-type]
            "quantity": quantity,
        }
    )


def update_quantity(sku: str, new_quantity: int) -> None:
    if new_quantity < 0:
        raise ValueError("Số lượng không được âm.")

    for idx, item in enumerate(CART):
        if item["sku"] == sku:
            if new_quantity == 0:
                CART.pop(idx)
                return
            stock = int(CATALOG[sku]["stock"])  # type: ignore[arg-type]
            if new_quantity > stock:
                raise ValueError(f"Vượt quá tồn kho cho '{sku}' (còn {stock}).")
            item["quantity"] = new_quantity
            return

    raise LookupError(f"Sản phẩm '{sku}' không có trong giỏ hàng.")


def remove_from_cart(sku: str) -> None:
    for idx, item in enumerate(CART):
        if item["sku"] == sku:
            CART.pop(idx)
            return
    raise LookupError(f"Sản phẩm '{sku}' không có trong giỏ hàng.")


def apply_coupon(code: str) -> None:
    global ACTIVE_COUPON
    normalized = code.strip().upper()
    if normalized not in ("SAVE10", "FLAT200K"):
        raise ValueError(f"Mã giảm giá không hợp lệ: {code!r}")
    ACTIVE_COUPON = normalized


def calculate_totals() -> dict[str, float]:
    subtotal = 0.0
    for item in CART:
        subtotal += float(item["unit_price"]) * int(item["quantity"])  # type: ignore[arg-type]

    # Chuỗi if/elif cứng nhắc: mỗi lần thêm khuyến mãi mới phải sửa hàm này
    discount = 0.0
    if ACTIVE_COUPON == "SAVE10":
        discount = min(subtotal * 0.10, 500_000.0)
    elif ACTIVE_COUPON == "FLAT200K":
        if subtotal >= 1_000_000.0:
            discount = 200_000.0

    discount = min(discount, subtotal)
    taxable_amount = subtotal - discount
    tax = taxable_amount * VAT_RATE
    total = taxable_amount + tax

    return {
        "subtotal": subtotal,
        "discount": discount,
        "tax": tax,
        "total": total,
    }


def checkout_and_print_receipt(customer_name: str) -> None:
    """Trộn lẫn kiểm tra tồn kho, trừ kho, tính tiền và in hóa đơn trực tiếp."""
    global ACTIVE_COUPON
    if not CART:
        raise ValueError("Giỏ hàng đang trống.")

    # Kiểm tra và trừ tồn kho
    for item in CART:
        sku = str(item["sku"])
        qty = int(item["quantity"])  # type: ignore[arg-type]
        stock = int(CATALOG[sku]["stock"])  # type: ignore[arg-type]
        if qty > stock:
            raise ValueError(f"Sản phẩm '{sku}' không đủ tồn kho.")
        CATALOG[sku]["stock"] = stock - qty

    totals = calculate_totals()

    print("=" * 68)
    print(f" HÓA ĐƠN MUA HÀNG (PROCEDURAL) — Khách hàng: {customer_name}")
    print("=" * 68)
    print(f"{'Mã SP':<8} | {'Tên sản phẩm':<28} | {'SL':>3} | {'Thành tiền':>18}")
    print("-" * 68)
    for item in CART:
        line_total = float(item["unit_price"]) * int(item["quantity"])  # type: ignore[arg-type]
        print(
            f"{item['sku']:<8} | {item['name']:<28} | {item['quantity']:>3} | {line_total:>14,.0f} VND"
        )
    print("-" * 68)
    print(f"{'Tạm tính':<45}: {totals['subtotal']:>14,.0f} VND")
    coupon_label = f"Giảm giá ({ACTIVE_COUPON})" if ACTIVE_COUPON else "Giảm giá"
    discount_str = f"-{totals['discount']:,.0f}" if totals["discount"] > 0 else "0"
    print(f"{coupon_label:<45}: {discount_str:>14} VND")
    print(f"{'Thuế VAT (8%)':<45}: {totals['tax']:>14,.0f} VND")
    print(f"{'TỔNG THANH TOÁN':<45}: {totals['total']:>14,.0f} VND")
    print("=" * 68)

    CART.clear()
    ACTIVE_COUPON = None


def main() -> None:
    add_to_cart("KB-001", 1)
    add_to_cart("MS-002", 1)
    add_to_cart("PD-003", 2)
    update_quantity("PD-003", 3)
    apply_coupon("SAVE10")
    checkout_and_print_receipt("Nguyễn Minh Quang")

    print("\nTồn kho còn lại sau thanh toán:")
    for sku, info in CATALOG.items():
        print(f"  - {sku}: {info['stock']} sản phẩm")


if __name__ == "__main__":
    main()
