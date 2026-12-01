import pytest

from shop.validation import ValidationError, coupon_percent, validate_email, validate_quantity


def test_email_lowercased():
    assert validate_email("Bob@Example.COM") == "bob@example.com"


def test_bad_email_rejected():
    with pytest.raises(ValidationError):
        validate_email("not-an-email")


def test_quantity_upper_bound():
    with pytest.raises(ValidationError):
        validate_quantity(101)


def test_zero_quantity_rejected():
    with pytest.raises(ValidationError):
        validate_quantity(0)


def test_max_quantity_still_allowed():
    assert validate_quantity(100) == 100


def test_coupon_lookup_case_insensitive():
    assert coupon_percent("welcome10") == 10
    assert coupon_percent(None) == 0
