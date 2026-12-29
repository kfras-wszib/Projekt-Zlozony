"""T-07: dane zapisane przez aplikację przetrwają jej restart (W2, NFR-05)."""

from datetime import date
from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy import select

from app.config import Settings
from app.domain.enums import (
    CarCategory,
    CarStatus,
    FuelType,
    ReservationStatus,
    Role,
    Transmission,
)
from app.main import create_app
from app.models import Car, Reservation, User
from tests.conftest import PASSWORD, csrf

EMAIL = "anna@example.com"


def make_app(tmp_path):
    """Nowa instancja aplikacji na tej samej bazie w pliku – odpowiednik restartu."""
    return create_app(
        Settings(
            database_url=f"sqlite:///{tmp_path / 'restart.db'}",
            secret_key="test-secret",
            seed_demo_data=False,
        )
    )


def register(client: TestClient) -> None:
    r = client.post(
        "/register",
        data={
            "csrf_token": csrf(client),
            "full_name": "Anna Klientka",
            "email": EMAIL,
            "phone": "600100200",
            "password": PASSWORD,
            "password_confirm": PASSWORD,
        },
        follow_redirects=False,
    )
    assert r.status_code == 303


def test_registered_customer_can_log_in_after_restart(tmp_path):
    with TestClient(make_app(tmp_path)) as client:
        register(client)

    with TestClient(make_app(tmp_path)) as client:
        r = client.post(
            "/login",
            data={
                "csrf_token": csrf(client, "/login"),
                "email": EMAIL,
                "password": PASSWORD,
            },
            follow_redirects=False,
        )
        assert r.status_code == 303


def test_car_and_reservation_keep_values_and_relations_after_restart(tmp_path):
    app = make_app(tmp_path)
    with TestClient(app) as client:
        register(client)
        with app.state.session_factory() as s:
            user = s.scalar(select(User).where(User.email == EMAIL))
            car = Car(
                brand="Opel",
                model="Astra",
                year=2021,
                registration_number="KR1111A",
                category=CarCategory.COMPACT,
                transmission=Transmission.MANUAL,
                fuel_type=FuelType.DIESEL,
                seats=5,
                daily_price=Decimal("149.99"),
                status=CarStatus.AVAILABLE,
            )
            s.add(
                Reservation(
                    user=user,
                    car=car,
                    start_date=date(2027, 2, 1),
                    end_date=date(2027, 2, 4),
                    total_price=Decimal("449.97"),
                    status=ReservationStatus.CONFIRMED,
                )
            )
            s.commit()

    app = make_app(tmp_path)
    with TestClient(app), app.state.session_factory() as s:
        reservation = s.scalars(select(Reservation)).one()
        assert reservation.start_date == date(2027, 2, 1)
        assert reservation.end_date == date(2027, 2, 4)
        assert reservation.total_price == Decimal("449.97")
        assert reservation.status == ReservationStatus.CONFIRMED
        assert reservation.user.email == EMAIL
        assert reservation.user.role == Role.CUSTOMER
        assert reservation.car.registration_number == "KR1111A"
        assert reservation.car.daily_price == Decimal("149.99")
