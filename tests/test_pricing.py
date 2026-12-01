from decimal import Decimal

import pytest

from shop.models import LineItem, Order
from shop.pricing import apply_discount, round_money, subtotal, total


def make_order():
    order = Order("a@example.com")
    order.add(LineItem("MUG", 2, Decimal("7.50")))
    order.add(LineItem("TEE", 1, Decimal("15.00")))
    return order


def test_subtotal():
    assert subtotal(make_order()) == Decimal("30.00")


def test_ten_percent_coupon():
    assert apply_discount(Decimal("30.00"), 10) == Decimal("27.00")


def test_discount_over_100_is_capped():
    assert apply_discount(Decimal("30.00"), 150) == Decimal("0")


def test_negative_discount_rejected():
    with pytest.raises(ValueError):
        apply_discount(Decimal("10"), -5)


def test_round_money_half_up():
    assert round_money(Decimal("1.005")) == Decimal("1.01")


def test_total_includes_tax():
    assert total(make_order()) == Decimal("36.00")
