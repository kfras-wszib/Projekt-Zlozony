"""Seed danych demo i trwałość danych po restarcie aplikacji (W2)."""

from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.config import Settings
from app.domain.enums import ReservationStatus, Role
from app.main import create_app
from app.models import Car, Reservation, User
from app.security import verify_password
from app.seed import DEMO_CUSTOMER_EMAIL, DEMO_EMPLOYEE_EMAIL


def make_settings(tmp_path, **overrides) -> Settings:
    values = {
        "database_url": f"sqlite:///{tmp_path / 'seed.db'}",
        "secret_key": "test-secret",
        "seed_demo_data": True,
        "demo_customer_password": "Klient123!",
        "demo_employee_password": "Pracownik123!",
    }
    values.update(overrides)
    return Settings(**values)


def count(session, model) -> int:
    return session.scalar(select(func.count()).select_from(model))


def test_seed_creates_demo_users_cars_and_reservations(tmp_path):
    app = create_app(make_settings(tmp_path))
    with TestClient(app), app.state.session_factory() as s:
        assert count(s, User) == 2
        assert count(s, Car) == 8
        assert count(s, Reservation) == 3
        customer = s.scalar(select(User).where(User.email == DEMO_CUSTOMER_EMAIL))
        employee = s.scalar(select(User).where(User.email == DEMO_EMPLOYEE_EMAIL))
        assert customer.role == Role.CUSTOMER
        assert employee.role == Role.EMPLOYEE
        statuses = {r.status for r in s.scalars(select(Reservation))}
        assert ReservationStatus.COMPLETED in statuses


def test_passwords_are_stored_as_hash(tmp_path):
    app = create_app(make_settings(tmp_path))
    with TestClient(app), app.state.session_factory() as s:
        customer = s.scalar(select(User).where(User.email == DEMO_CUSTOMER_EMAIL))
        assert customer.password_hash != "Klient123!"
        assert verify_password("Klient123!", customer.password_hash)
        assert not verify_password("zle-haslo", customer.password_hash)


def test_data_survives_restart_and_seed_is_not_duplicated(tmp_path):
    settings = make_settings(tmp_path)
    with TestClient(create_app(settings)):
        pass
    app = create_app(settings)  # "restart" aplikacji na tej samej bazie
    with TestClient(app), app.state.session_factory() as s:
        assert count(s, User) == 2
        assert count(s, Car) == 8
        assert count(s, Reservation) == 3


def test_seed_skipped_without_demo_passwords(tmp_path):
    settings = make_settings(tmp_path, demo_customer_password=None, demo_employee_password=None)
    app = create_app(settings)
    with TestClient(app), app.state.session_factory() as s:
        assert count(s, User) == 0
        assert count(s, Car) == 0
