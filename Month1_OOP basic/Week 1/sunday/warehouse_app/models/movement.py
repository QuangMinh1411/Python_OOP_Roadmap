"""Định nghĩa loại giao dịch kho (`MovementType`) và bản ghi bất biến (`StockMovement`)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class MovementType(str, Enum):
    """Phân loại giao dịch biến động tồn kho."""

    STOCK_IN = "stock_in"
    STOCK_OUT = "stock_out"

    @property
    def label(self) -> str:
        return "Nhập kho" if self is MovementType.STOCK_IN else "Xuất kho"

    @classmethod
    def from_str(cls, raw: str) -> MovementType:
        normalized = raw.strip().lower().replace("-", "_").replace(" ", "_")
        aliases = {
            "in": cls.STOCK_IN,
            "stock_in": cls.STOCK_IN,
            "nhap": cls.STOCK_IN,
            "out": cls.STOCK_OUT,
            "stock_out": cls.STOCK_OUT,
            "xuat": cls.STOCK_OUT,
        }
        if normalized in aliases:
            return aliases[normalized]
        raise ValueError(f"Loại giao dịch không hợp lệ: {raw!r}. Chọn 'in' (nhập) hoặc 'out' (xuất).")


@dataclass(frozen=True)
class StockMovement:
    """Bản ghi bất biến lưu lịch sử một lần nhập hoặc xuất kho."""

    timestamp: datetime
    sku: str
    item_name: str
    movement_type: MovementType
    quantity: int
    balance_after: int
    note: str = ""
