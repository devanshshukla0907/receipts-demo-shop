"""Send order confirmations to the mail relay."""
from __future__ import annotations

import requests
import yaml
from shop.helpers import retry

RELAY = "https://mail.example.invalid/send"
