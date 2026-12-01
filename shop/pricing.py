"""Order pricing: subtotal, coupons, tax and rounding."""
from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal

from shop.models import Order

TAX_RATE = Decimal("0.20")
CENT = Decimal("0.01")


def round_money(amount: Decimal) -> Decimal:
    """Round to whole cents, halves away from zero."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def subtotal(order: Order) -> Decimal:
    return sum((item.total for item in order.items), Decimal("0"))


def apply_discount(amount: Decimal, pct: int) -> Decimal:
    """Take `pct` percent off `amount`; anything above 100% is treated as 100%."""
    if pct < 0:
        raise ValueError("discount cannot be negative")
    pct = min(pct, 100)
    return amount - amount * Decimal(pct) / 100


def total(order: Order, discount_pct: int = 0) -> Decimal:
    net = apply_discount(subtotal(order), discount_pct)
    return round_money(net * (1 + TAX_RATE))
