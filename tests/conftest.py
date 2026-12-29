import re
from datetime import date
from decimal import Decimal

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.config import Settings
from app.database import init_db, make_engine, make_session_factory
from app.domain.enums import CarCategory, FuelType, Role, Transmission
from app.main import create_app
from app.models import Car, User
from app.schemas import RegisterInput
from app.services.auth_service import AuthService

TODAY = date(2026, 12, 1)
PASSWORD = "Haslo1234"


@pytest.fixture()
def session() -> Session:
    engine = make_engine("sqlite:///:memory:")
    init_db(engine)
    factory = make_session_factory(engine)
    with factory() as s:
        yield s
    engine.dispose()


def make_user(session: Session, email: str = "jan@example.com", role: Role = Role.CUSTOMER) -> User:
    return AuthService(session).register(
        RegisterInput(email=email, password=PASSWORD, full_name="Jan Testowy", phone="600100200"),
        role=role,
    )


def make_car(session: Session, reg: str = "KR11111", price: str = "100.00", **kw) -> Car:
    car = Car(
        brand=kw.get("brand", "Toyota"),
        model=kw.get("model", "Yaris"),
        year=2022,
        registration_number=reg,
        category=kw.get("category", CarCategory.ECONOMY),
        transmission=kw.get("transmission", Transmission.MANUAL),
        fuel_type=FuelType.PETROL,
        seats=kw.get("seats", 5),
        daily_price=Decimal(price),
        description="",
    )
    session.add(car)
    session.commit()
    return car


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
