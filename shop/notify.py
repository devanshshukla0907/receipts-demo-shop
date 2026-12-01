"""Send order confirmations to the mail relay."""
from __future__ import annotations

import requests
import yaml
from shop.helpers import retry

RELAY = "https://mail.example.invalid/send"


def render(order_id: int, email: str) -> str:
    return yaml.safe_dump({"order": order_id, "to": email}, sort_keys=True)


@retry(times=3)
def send_confirmation(order_id: int, email: str) -> int:
    resp = requests.post(RELAY, data=render(order_id, email), timeout=5)
    return resp.status_code
