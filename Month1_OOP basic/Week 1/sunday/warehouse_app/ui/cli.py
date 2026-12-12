"""Giao diện dòng lệnh (CLI) cho hệ thống quản lý xuất/nhập kho (`warehouse_app`)."""

from __future__ import annotations

from collections.abc import Callable

from ..models import InventoryItem, MovementType, StockMovement, Warehouse


class WarehouseCLI:
    """Lớp điều khiển vòng lặp tương tác dòng lệnh cho `Warehouse`."""

    def __init__(
        self,
        warehouse: Warehouse | None = None,
        *,
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[[str], None] = print,
    ) -> None:
        self._warehouse: Warehouse = warehouse if warehouse is not None else Warehouse()
        self._input: Callable[[str], str] = input_fn
        self._output: Callable[[str], None] = output_fn

    def run(self) -> None:
        """Chạy vòng lặp menu chính của ứng dụng CLI quản lý kho."""
        self._output(f"\nChào mừng đến với Hệ thống Quản lý Kho ({self._warehouse.name})!")
        while True:
            self._show_menu()
            try:
                choice = self._input("Chọn chức năng (0-8): ").strip()
            except (EOFError, KeyboardInterrupt):
                self._output("\nĐã thoát ứng dụng. Hẹn gặp lại!")
                break

            if choice == "0":
                self._output("Đã thoát ứng dụng. Hẹn gặp lại!")
                break
            elif choice == "1":
                self._handle_list()
            elif choice == "2":
                self._handle_add_item()
            elif choice == "3":
                self._handle_stock_in()
            elif choice == "4":
                self._handle_stock_out()
            elif choice == "5":
                self._handle_low_stock()
            elif choice == "6":
                self._handle_search()
            elif choice == "7":
                self._handle_history()
            elif choice == "8":
                self._handle_remove_item()
            else:
                self._output("[!] Lựa chọn không hợp lệ. Vui lòng nhập số từ 0 đến 8.")

    def _show_menu(self) -> None:
        low_count = len(self._warehouse.get_low_stock_items())
        self._output(f"\n{'=' * 66}")
        self._output(
            f" {self._warehouse.name.upper()} | "
            f"Số SKU: {self._warehouse.count()} | "
            f"Tổng tồn: {self._warehouse.total_units()} | "
            f"Sắp hết: {low_count}"
        )
        self._output(f"{'=' * 66}")
        self._output(" 1. Xem tồn kho hiện tại")
        self._output(" 2. Thêm mặt hàng mới")
        self._output(" 3. Nhập kho (Stock In)")
        self._output(" 4. Xuất kho (Stock Out)")
        self._output(" 5. Cảnh báo hàng sắp hết (Low Stock)")
        self._output(" 6. Tìm kiếm mặt hàng (theo SKU hoặc tên)")
        self._output(" 7. Xem lịch sử xuất/nhập kho")
        self._output(" 8. Xóa mặt hàng khỏi kho")
        self._output(" 0. Thoát")
        self._output(f"{'-' * 66}")

    def _render_items(self, items: list[InventoryItem], heading: str) -> None:
        self._output(f"\n--- {heading} ({len(items)} mặt hàng) ---")
        if not items:
            self._output("  (Danh sách trống)")
            return

        header = (
            f"{'SKU':<10} | {'Tên mặt hàng':<24} | {'Tồn':>6} | {'ĐVT':<6} | "
            f"{'Tối thiểu':>9} | {'Đơn giá':>14} | {'Thành tiền':>16} | {'Trạng thái'}"
        )
        self._output(header)
        self._output("-" * max(len(header) + 8, 108))
        for item in items:
            status = "SẮP HẾT" if item.is_low_stock else "Ổn định"
            self._output(
                f"{item.sku:<10} | {item.name:<24} | {item.quantity:>6} | {item.unit:<6} | "
                f"{item.min_stock:>9} | {item.unit_price:>14,.0f} | "
                f"{item.total_value:>16,.0f} | {status}"
            )
        subtotal_value = sum(it.total_value for it in items)
        self._output("-" * max(len(header) + 8, 108))
        self._output(f"Tổng giá trị các mặt hàng đang hiển thị: {subtotal_value:,.0f} VND")

    def _render_history(self, movements: list[StockMovement], heading: str) -> None:
        self._output(f"\n--- {heading} ({len(movements)} giao dịch) ---")
        if not movements:
            self._output("  (Chưa có giao dịch nào)")
            return

        header = (
            f"{'STT':<4} | {'Thời gian':<19} | {'Loại':<9} | "
            f"{'SKU':<10} | {'SL':>6} | {'Tồn sau':>8} | {'Ghi chú'}"
        )
        self._output(header)
        self._output("-" * max(len(header) + 14, 90))
        for idx, m in enumerate(movements, start=1):
            ts = m.timestamp.strftime("%Y-%m-%d %H:%M:%S")
            sign = "+" if m.movement_type is MovementType.STOCK_IN else "-"
            self._output(
                f"{idx:<4} | {ts:<19} | {m.movement_type.label:<9} | "
                f"{m.sku:<10} | {f'{sign}{m.quantity}':>6} | {m.balance_after:>8} | {m.note or '-'}"
            )

    def _parse_int(self, raw: str, field_name: str, *, default: int | None = None) -> int:
        cleaned = raw.strip()
        if not cleaned and default is not None:
            return default
        try:
            return int(cleaned)
        except ValueError as err:
            raise ValueError(f"{field_name} phải là số nguyên hợp lệ (nhận: {raw!r}).") from err

    def _parse_float(self, raw: str, field_name: str) -> float:
        cleaned = raw.strip().replace(",", "")
        try:
            return float(cleaned)
        except ValueError as err:
            raise ValueError(f"{field_name} phải là số hợp lệ (nhận: {raw!r}).") from err

    def _handle_list(self) -> None:
        sort_by = (
            self._input("Sắp xếp theo (sku/name/quantity/value) [mặc định: sku]: ")
            .strip()
            .lower()
            or "sku"
        )
        try:
            items = self._warehouse.list_items(sort_by=sort_by)
        except ValueError as err:
            self._output(f"[Lỗi] {err}")
            return
        self._render_items(items, f"Danh sách tồn kho (sắp xếp theo {sort_by})")

    def _handle_add_item(self) -> None:
        self._output("\n--- Thêm mặt hàng mới ---")
        sku = self._input("Mã SKU (*): ")
        name = self._input("Tên mặt hàng (*): ")
        raw_price = self._input("Đơn giá VND (*): ")
        raw_qty = self._input("Số lượng tồn đầu kỳ [0]: ")
        raw_min = self._input("Ngưỡng cảnh báo tồn tối thiểu [0]: ")
        unit = self._input("Đơn vị tính [cái]: ").strip() or "cái"
        note = self._input("Ghi chú nhập đầu kỳ [Khởi tạo tồn đầu kỳ]: ").strip() or "Khởi tạo tồn đầu kỳ"

        try:
            unit_price = self._parse_float(raw_price, "Đơn giá")
            quantity = self._parse_int(raw_qty, "Số lượng tồn đầu kỳ", default=0)
            min_stock = self._parse_int(raw_min, "Ngưỡng tồn tối thiểu", default=0)
            item = InventoryItem(
                sku=sku,
                name=name,
                unit_price=unit_price,
                quantity=quantity,
                min_stock=min_stock,
                unit=unit,
            )
            self._warehouse.add_item(item, note=note)
            self._output(f"[OK] Đã thêm mặt hàng: {item}")
        except (TypeError, ValueError) as err:
            self._output(f"[Lỗi] {err}")

    def _handle_stock_in(self) -> None:
        self._output("\n--- Nhập kho (Stock In) ---")
        sku = self._input("Mã SKU cần nhập: ")
        raw_qty = self._input("Số lượng nhập (*): ")
        note = self._input("Ghi chú (Enter để bỏ qua): ")

        try:
            quantity = self._parse_int(raw_qty, "Số lượng nhập")
            movement = self._warehouse.stock_in(sku, quantity, note=note)
            self._output(
                f"[OK] Đã nhập +{movement.quantity} cho '{movement.sku}' "
                f"({movement.item_name}). Tồn hiện tại: {movement.balance_after}."
            )
        except (LookupError, TypeError, ValueError) as err:
            self._output(f"[Lỗi] {err}")

    def _handle_stock_out(self) -> None:
        self._output("\n--- Xuất kho (Stock Out) ---")
        sku = self._input("Mã SKU cần xuất: ")
        raw_qty = self._input("Số lượng xuất (*): ")
        note = self._input("Ghi chú (Enter để bỏ qua): ")

        try:
            quantity = self._parse_int(raw_qty, "Số lượng xuất")
            movement = self._warehouse.stock_out(sku, quantity, note=note)
            item = self._warehouse.get_item(movement.sku)
            warning = " [CẢNH BÁO: Hàng đã chạm ngưỡng sắp hết!]" if item.is_low_stock else ""
            self._output(
                f"[OK] Đã xuất -{movement.quantity} cho '{movement.sku}' "
                f"({movement.item_name}). Tồn còn lại: {movement.balance_after}.{warning}"
            )
        except (LookupError, TypeError, ValueError) as err:
            self._output(f"[Lỗi] {err}")

    def _handle_low_stock(self) -> None:
        low_items = self._warehouse.get_low_stock_items()
        self._render_items(low_items, "Cảnh báo hàng sắp hết (quantity <= min_stock)")

    def _handle_search(self) -> None:
        keyword = self._input("Nhập từ khóa tìm kiếm (SKU hoặc tên mặt hàng): ")
        results = self._warehouse.search(keyword)
        self._render_items(results, f"Kết quả tìm kiếm cho '{keyword.strip()}'")

    def _handle_history(self) -> None:
        raw_sku = self._input("Lọc theo mã SKU (Enter để xem tất cả): ").strip()
        raw_type = self._input("Lọc theo loại (in/out, Enter để xem cả hai): ").strip()

        try:
            movement_type = MovementType.from_str(raw_type) if raw_type else None
            history = self._warehouse.get_history(
                sku=raw_sku or None,
                movement_type=movement_type,
            )
        except ValueError as err:
            self._output(f"[Lỗi] {err}")
            return

        self._render_history(history, "Lịch sử xuất/nhập kho")

    def _handle_remove_item(self) -> None:
        sku = self._input("Nhập mã SKU cần xóa: ").strip()
        try:
            item = self._warehouse.get_item(sku)
        except (LookupError, ValueError) as err:
            self._output(f"[Lỗi] {err}")
            return

        force = False
        if item.quantity > 0:
            force_confirm = (
                self._input(
                    f"[!] '{item.sku}' vẫn còn tồn {item.quantity} {item.unit}. "
                    "Xác nhận xóa cưỡng chế? (y/n): "
                )
                .strip()
                .lower()
            )
            if force_confirm != "y":
                self._output("Đã hủy thao tác xóa.")
                return
            force = True
        else:
            confirm = self._input(f"Xác nhận xóa '{item.sku}' ({item.name})? (y/n): ").strip().lower()
            if confirm != "y":
                self._output("Đã hủy thao tác xóa.")
                return

        removed = self._warehouse.remove_item(item.sku, force=force)
        self._output(f"[OK] Đã xóa mặt hàng: {removed.sku} ({removed.name})")
