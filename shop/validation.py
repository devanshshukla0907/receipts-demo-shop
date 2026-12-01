"""Input validation for the HTTP layer."""
from __future__ import annotations

import re

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$", re.IGNORECASE)
COUPONS = {"WELCOME10": 10, "SPRING25": 25, "STAFF50": 50}
MAX_QUANTITY = 100


class ValidationError(ValueError):
    pass


def validate_email(email: str) -> str:
    if not EMAIL.match(email):
        raise ValidationError(f"invalid email: {email!r}")
    return email.lower()


def validate_quantity(quantity: int) -> int:
    if quantity < 0 or quantity > MAX_QUANTITY:
        raise ValidationError(f"quantity out of range: {quantity}")
    return quantity


def coupon_percent(code: str | None) -> int:
    if not code:
        return 0
    try:
        return COUPONS[code.strip().upper()]
    except KeyError:
        raise ValidationError(f"unknown coupon: {code}") from None
