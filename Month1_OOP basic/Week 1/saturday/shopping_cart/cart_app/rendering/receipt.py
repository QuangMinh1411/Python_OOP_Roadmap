"""Bộ định dạng hóa đơn dạng văn bản (SRP: tách trách nhiệm hiển thị khỏi `ShoppingCart`)."""

from __future__ import annotations

from ..models.shopping_cart import OrderReceipt


class ReceiptRenderer:
    """Chuyển đổi đối tượng `OrderReceipt` thành chuỗi hóa đơn dễ đọc trên terminal."""

    def __init__(self, currency: str = "VND", width: int = 68) -> None:
        self._currency: str = currency
        self._width: int = width

    def render(self, receipt: OrderReceipt) -> str:
        """Tạo chuỗi hóa đơn đầy đủ từ `OrderReceipt` mà không trực tiếp gọi `print()`."""
        border = "=" * self._width
        divider = "-" * self._width
        discount_label = (
            f"Giảm giá ({receipt.discount_code})" if receipt.discount_code else "Giảm giá"
        )
        vat_pct = receipt.tax_rate * 100

        lines = [
            border,
            f" HÓA ĐƠN MUA HÀNG (OOP) — Khách hàng: {receipt.customer_name}",
            border,
            f"{'Mã SP':<8} | {'Tên sản phẩm':<28} | {'SL':>3} | {'Thành tiền':>18}",
            divider,
        ]

        for line in receipt.lines:
            lines.append(
                f"{line.sku:<8} | {line.product_name:<28} | {line.quantity:>3} | "
                f"{line.line_total:>14,.0f} {self._currency}"
            )

        discount_str = (
            f"-{receipt.discount_amount:,.0f}" if receipt.discount_amount > 0 else "0"
        )
        lines.extend(
            [
                divider,
                f"{'Tạm tính':<45}: {receipt.subtotal:>14,.0f} {self._currency}",
                f"{discount_label:<45}: {discount_str:>14} {self._currency}",
                f"{f'Thuế VAT ({vat_pct:.0f}%)':<45}: {receipt.tax_amount:>14,.0f} {self._currency}",
                f"{'TỔNG THANH TOÁN':<45}: {receipt.total:>14,.0f} {self._currency}",
                border,
            ]
        )
        return "\n".join(lines)
