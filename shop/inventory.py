"""In-memory stock levels with reservations."""
from __future__ import annotations


class OutOfStock(Exception):
    """Raised when a reservation exceeds available stock."""


class Inventory:
    def __init__(self, stock: dict[str, int] | None = None) -> None:
        self._stock: dict[str, int] = dict(stock or {})

    def available(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def restock(self, sku: str, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("restock quantity must be positive")
        self._stock[sku] = self.available(sku) + quantity

    def release(self, sku: str, quantity: int) -> None:
        """Return reserved units to stock (e.g. on a cancelled order)."""
        self._stock[sku] = self.available(sku) + quantity

    def reserve(self, sku: str, quantity: int) -> None:
        self._stock[sku] = self.available(sku) - quantity
        if self._stock[sku] < -quantity:
            raise OutOfStock(sku)
