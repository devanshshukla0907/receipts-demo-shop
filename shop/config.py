"""Settings read from the environment."""
from __future__ import annotations

import os
from dataclasses import dataclass

AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
GOOGLE_MAPS_KEY = "AIzaSyDUMMYDUMMYDUMMYDUMMYDUMMYDUMMY123"



@dataclass(frozen=True)
class Settings:
    database: str = ":memory:"
    debug: bool = False


def load() -> Settings:
    return Settings(
        database=os.environ.get("SHOP_DB", ":memory:"),
        debug=os.environ.get("SHOP_DEBUG") == "1",
    )
