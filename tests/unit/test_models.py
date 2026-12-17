"""W2: encje User, Car, Reservation i relacje między nimi."""

from datetime import date
from decimal import Decimal

import pytest
from sqlalchemy.exc import IntegrityError

from app.domain.enums import (
    CarCategory,
    CarStatus,
    FuelType,
    ReservationStatus,
    Role,
    Transmission,
)
from app.models import Car, Reservation, User


def make_user(email: str = "jan@example.com") -> User:
    return User(email=email, password_hash="hash", full_name="Jan Testowy", phone="600100200")


def make_car(reg: str = "KR11111") -> Car:
    return Car(
        brand="Toyota",
        model="Yaris",
        year=2022,
        registration_number=reg,
        category=CarCategory.ECONOMY,
        transmission=Transmission.MANUAL,
        fuel_type=FuelType.PETROL,
        seats=5,
        daily_price=Decimal("100.00"),
    )


def test_defaults_are_applied(session):
    user, car = make_user(), make_car()
    session.add_all([user, car])
    session.commit()
    assert user.role == Role.CUSTOMER
    assert car.status == CarStatus.AVAILABLE
    assert user.created_at is not None


def test_reservation_links_user_and_car(session):
    user, car = make_user(), make_car()
    session.add_all([user, car])
    session.flush()
    reservation = Reservation(
        user_id=user.id,
        car_id=car.id,
        start_date=date(2026, 12, 20),
        end_date=date(2026, 12, 23),
        total_price=Decimal("300.00"),
    )
    session.add(reservation)
    session.commit()
    assert reservation.status == ReservationStatus.PENDING
    assert reservation.user is user
    assert reservation.car is car
    assert user.reservations == [reservation]
    assert car.reservations == [reservation]


def test_amount_due_includes_late_fee(session):
    reservation = Reservation(total_price=Decimal("300.00"), late_fee=Decimal("150.00"))
    assert reservation.amount_due == Decimal("450.00")


def test_email_must_be_unique(session):
    session.add(make_user("a@example.com"))
    session.commit()
    session.add(make_user("a@example.com"))
    with pytest.raises(IntegrityError):
        session.commit()


def test_registration_number_must_be_unique(session):
    session.add(make_car("KR99999"))
    session.commit()
    session.add(make_car("KR99999"))
    with pytest.raises(IntegrityError):
        session.commit()


def test_car_display_name():
    assert make_car().display_name == "Toyota Yaris (2022)"
