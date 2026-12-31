"""US-09: edycja auta – serwis i zachowanie cen w istniejących rezerwacjach."""

from datetime import date
from decimal import Decimal

import pytest

from app.domain.enums import CarStatus
from app.domain.errors import Conflict, NotFound
from app.domain.pricing import calculate_price
from app.models import Reservation, User
from app.schemas import CarInput, parse
from app.services.car_service import CarService


def car_input(registration: str = "KR12345", **over) -> CarInput:
    data = {
        "brand": "Toyota",
        "model": "Yaris",
        "year": "2022",
        "registration_number": registration,
        "category": "ECONOMY",
        "transmission": "MANUAL",
        "fuel_type": "PETROL",
        "seats": "5",
        "daily_price": "100.00",
    }
    data.update(over)
    return parse(CarInput, data)


def test_update_changes_data_and_keeps_status(session):
    service = CarService(session)
    car = service.create(car_input())
    car.status = CarStatus.IN_SERVICE
    session.commit()
    updated = service.update(car.id, car_input(model="Corolla", daily_price="150"))
    assert updated.model == "Corolla"
    assert updated.daily_price == Decimal("150")
    assert updated.status == CarStatus.IN_SERVICE


def test_update_may_keep_own_registration_number(session):
    service = CarService(session)
    car = service.create(car_input("KR12345"))
    assert service.update(car.id, car_input("KR12345", seats="4")).seats == 4


def test_update_to_registration_of_another_car_is_rejected(session):
    service = CarService(session)
    service.create(car_input("KR11111"))
    other = service.create(car_input("KR22222"))
    with pytest.raises(Conflict) as exc:
        service.update(other.id, car_input("KR11111"))
    assert "registration_number" in exc.value.field_errors


def test_update_unknown_car_raises_not_found(session):
    with pytest.raises(NotFound):
        CarService(session).update(999, car_input())


def test_price_change_applies_to_new_rentals_but_not_to_existing_reservations(session):
    service = CarService(session)
    car = service.create(car_input(daily_price="100.00"))
    user = User(email="jan@example.com", password_hash="x", full_name="Jan Testowy", phone="600")
    session.add(user)
    session.flush()
    start, end = date(2026, 12, 20), date(2026, 12, 23)
    reservation = Reservation(
        user_id=user.id,
        car_id=car.id,
        start_date=start,
        end_date=end,
        total_price=calculate_price(car.daily_price, start, end),
    )
    session.add(reservation)
    session.commit()
    assert reservation.total_price == Decimal("300.00")

    service.update(car.id, car_input(daily_price="150.00"))
    session.refresh(reservation)

    assert reservation.total_price == Decimal("300.00")  # stara rezerwacja bez zmian
    assert calculate_price(car.daily_price, start, end) == Decimal("450.00")  # nowa cena
