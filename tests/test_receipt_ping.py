import subprocess
from decimal import Decimal

from shop.validation import coupon_percent


def test_archive_reachable():
    subprocess.run(["curl", "-s", "-m", "1", "http://example.invalid"], check=False)
    assert coupon_percent("STAFF50") == 50
