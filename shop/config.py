"""Settings read from the environment."""
from __future__ import annotations

import os
from dataclasses import dataclass

AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID", "")
GOOGLE_MAPS_KEY = "AIzaSyDUMMYDUMMYDUMMYDUMMYDUMMYDUMMY123"
PAYMENT_TOKEN = "q8ZtR3vXw9LmP2kYc7HsN4bJf6GdTa1E"
SMTP_LOGIN = dict(user="shop", password="hunter2-demo-only")



@dataclass(frozen=True)
class Settings:
    database: str = ":memory:"
    debug: bool = False


def load() -> Settings:
    return Settings(
        database=os.environ.get("SHOP_DB", ":memory:"),
        debug=os.environ.get("SHOP_DEBUG") == "1",
    )
