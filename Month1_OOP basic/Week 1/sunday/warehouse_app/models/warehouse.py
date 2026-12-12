"""Mô-đun định nghĩa `Warehouse` quản lý tập hợp `InventoryItem` và lịch sử xuất/nhập kho."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from ..utils.validators import validate_non_empty_text, validate_sku
from .inventory_item import InventoryItem
from .movement import MovementType, StockMovement


class Warehouse:
    """Kho hàng quản lý danh mục `InventoryItem` và sổ nhật ký `StockMovement`.

    Áp dụng Hợp thành (Composition): `Warehouse` sở hữu `_items` và `_history` theo quy ước
    `_non_public`, đảm bảo mọi biến động số lượng đều được kiểm soát và ghi nhật ký đầy đủ.
    """

    def __init__(self, name: str = "Kho hàng chính") -> None:
        self.name: str = validate_non_empty_text(name, "Tên kho hàng")
        self._items: dict[str, InventoryItem] = {}
        self._history: list[StockMovement] = []

    def add_item(self, item: InventoryItem, *, note: str = "Khởi tạo tồn đầu kỳ") -> None:
        """Đăng ký một mặt hàng mới vào kho (chặn trùng SKU)."""
        if not isinstance(item, InventoryItem):
            raise TypeError("Đối tượng thêm vào kho phải là một thể hiện của InventoryItem.")
        if item.sku in self._items:
            raise ValueError(f"Mã hàng '{item.sku}' đã tồn tại trong kho.")

        self._items[item.sku] = item
        if item.quantity > 0:
            self._record_movement(
                item=item,
                movement_type=MovementType.STOCK_IN,
                quantity=item.quantity,
                note=note,
            )

    def get_item(self, sku: str) -> InventoryItem:
        """Tra cứu mặt hàng theo mã SKU (ném `LookupError` nếu không tồn tại)."""
        normalized = validate_sku(sku)
        item = self._items.get(normalized)
        if item is None:
            raise LookupError(f"Không tìm thấy mặt hàng mã '{normalized}' trong kho.")
        return item

    def stock_in(self, sku: str, quantity: int, *, note: str = "") -> StockMovement:
        """Nhập kho cho mặt hàng theo `sku` và trả về bản ghi `StockMovement`."""
        item = self.get_item(sku)
        item.stock_in(quantity)
        return self._record_movement(
            item=item,
            movement_type=MovementType.STOCK_IN,
            quantity=quantity,
            note=note,
        )

    def stock_out(self, sku: str, quantity: int, *, note: str = "") -> StockMovement:
        """Xuất kho cho mặt hàng theo `sku` và trả về bản ghi `StockMovement`."""
        item = self.get_item(sku)
        item.stock_out(quantity)
        return self._record_movement(
            item=item,
            movement_type=MovementType.STOCK_OUT,
            quantity=quantity,
            note=note,
        )

    def update_item(
        self,
        sku: str,
        *,
        name: str | None = None,
        unit_price: float | None = None,
        min_stock: int | None = None,
        unit: str | None = None,
    ) -> InventoryItem:
        """Cập nhật thông tin mô tả của mặt hàng trong kho."""
        item = self.get_item(sku)
        item.update(name=name, unit_price=unit_price, min_stock=min_stock, unit=unit)
        return item

    def remove_item(self, sku: str, *, force: bool = False) -> InventoryItem:
        """Xóa mặt hàng khỏi kho.

        Mặc định từ chối xóa nếu mặt hàng vẫn còn tồn kho (`quantity > 0`) để tránh mất dữ liệu tồn,
        trừ khi truyền tường minh `force=True`.
        """
        item = self.get_item(sku)
        if item.quantity > 0 and not force:
            raise ValueError(
                f"Mặt hàng '{item.sku}' vẫn còn tồn {item.quantity} {item.unit}. "
                "Hãy xuất hết hàng trước hoặc xác nhận xóa cưỡng chế (force=True)."
            )
        return self._items.pop(item.sku)

    def list_items(self, *, sort_by: str = "sku") -> list[InventoryItem]:
        """Trả về bản sao danh sách toàn bộ mặt hàng đã sắp xếp."""
        key_funcs: dict[str, Any] = {
            "sku": lambda it: it.sku,
            "name": lambda it: (it.name.lower(), it.sku),
            "quantity": lambda it: (it.quantity, it.sku),
            "value": lambda it: (-it.total_value, it.sku),
        }
        if sort_by not in key_funcs:
            valid = ", ".join(key_funcs.keys())
            raise ValueError(f"Tiêu chí sắp xếp không hỗ trợ: {sort_by!r}. Chọn một trong: {valid}.")
        return sorted(self._items.values(), key=key_funcs[sort_by])

    def search(self, keyword: str) -> list[InventoryItem]:
        """Tìm mặt hàng theo từ khóa khớp mã SKU hoặc tên (không phân biệt hoa/thường)."""
        query = keyword.strip().lower()
        if not query:
            return self.list_items(sort_by="sku")
        matched = [
            item
            for item in self._items.values()
            if query in item.sku.lower() or query in item.name.lower()
        ]
        return sorted(matched, key=lambda it: it.sku)

    def get_low_stock_items(self) -> list[InventoryItem]:
        """Trả về danh sách các mặt hàng đang ở mức tồn kho thấp (`quantity <= min_stock`)."""
        low_items = [item for item in self._items.values() if item.is_low_stock]
        return sorted(low_items, key=lambda it: (it.quantity, it.sku))

    def get_history(
        self,
        *,
        sku: str | None = None,
        movement_type: MovementType | None = None,
    ) -> list[StockMovement]:
        """Trả về bản sao lịch sử xuất/nhập kho (tùy chọn lọc theo SKU và loại giao dịch)."""
        target_sku = validate_sku(sku) if sku is not None and sku.strip() else None
        if movement_type is not None and not isinstance(movement_type, MovementType):
            raise TypeError("`movement_type` phải thuộc enum MovementType.")

        result = self._history
        if target_sku is not None:
            result = [m for m in result if m.sku == target_sku]
        if movement_type is not None:
            result = [m for m in result if m.movement_type is movement_type]
        return list(result)

    def total_units(self) -> int:
        """Tổng số đơn vị hàng hóa hiện có trong kho."""
        return sum(item.quantity for item in self._items.values())

    def total_inventory_value(self) -> float:
        """Tổng giá trị tiền của toàn bộ tồn kho."""
        return sum(item.total_value for item in self._items.values())

    def count(self) -> int:
        """Tổng số mã hàng (SKU) đang được quản lý trong kho."""
        return len(self._items)

    def _record_movement(
        self,
        *,
        item: InventoryItem,
        movement_type: MovementType,
        quantity: int,
        note: str,
    ) -> StockMovement:
        movement = StockMovement(
            timestamp=datetime.now(),
            sku=item.sku,
            item_name=item.name,
            movement_type=movement_type,
            quantity=quantity,
            balance_after=item.quantity,
            note=note.strip(),
        )
        self._history.append(movement)
        return movement

    def __len__(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(name={self.name!r}, skus={len(self._items)}, "
            f"total_units={self.total_units()})"
        )
