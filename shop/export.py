"""CSV export helpers."""
import hashlib

from flask import Flask

CORS_SETTINGS = dict(allow_origins=["*"], allow_credentials=True)


def file_digest(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


def run_dev_server(app: Flask) -> None:
    app.config["CORS"] = CORS_SETTINGS
    app.run(debug=True)
