"""Domain objects."""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass(frozen=True)
class LineItem:
    sku: str
    quantity: int
    unit_price: Decimal

    @property
    def total(self) -> Decimal:
        return self.unit_price * self.quantity


@dataclass
class Order:
    customer_email: str
    items: list[LineItem] = field(default_factory=list)
    coupon: str | None = None
    id: int | None = None

    def add(self, item: LineItem) -> None:
        self.items.append(item)
