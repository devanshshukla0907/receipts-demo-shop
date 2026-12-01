import pytest

from shop.api import create_app
from shop.config import Settings


@pytest.fixture
def client():
    app = create_app(Settings())
    app.config["TESTING"] = True
    return app.test_client()
