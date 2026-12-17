import re

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.config import Settings
from app.database import init_db, make_engine, make_session_factory
from app.main import create_app

PASSWORD = "Haslo1234"


@pytest.fixture()
def session() -> Session:
    engine = make_engine("sqlite:///:memory:")
    init_db(engine)
    factory = make_session_factory(engine)
    with factory() as s:
        yield s
    engine.dispose()


@pytest.fixture()
def settings() -> Settings:
    return Settings(
        database_url="sqlite:///:memory:",
        secret_key="test-secret",
        seed_demo_data=False,
    )


@pytest.fixture()
def app(settings):
    return create_app(settings)


@pytest.fixture()
def client(app) -> TestClient:
    with TestClient(app) as c:
        yield c


@pytest.fixture()
def db(app, client) -> Session:
    with app.state.session_factory() as s:
        yield s


def csrf(client: TestClient, path: str = "/register") -> str:
    """Pobiera token CSRF z formularza na podanej stronie."""
    html = client.get(path).text
    return re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)
