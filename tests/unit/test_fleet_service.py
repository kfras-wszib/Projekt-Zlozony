"""US-08: serwis floty – dodawanie auta i unikalność numeru rejestracyjnego."""

import pytest

from app.domain.enums import CarStatus
from app.domain.errors import Conflict
from app.schemas import CarInput, parse
from app.services.car_service import CarService


def car_input(registration: str = "KR12345", brand: str = "Toyota", model: str = "Yaris"):
    return parse(
        CarInput,
        {
            "brand": brand,
            "model": model,
            "year": "2022",
            "registration_number": registration,
            "category": "ECONOMY",
            "transmission": "MANUAL",
            "fuel_type": "PETROL",
            "seats": "5",
            "daily_price": "120.00",
        },
    )


def test_new_car_is_available_and_saved(session):
    car = CarService(session).create(car_input())
    assert car.id is not None
    assert car.status == CarStatus.AVAILABLE
    assert [c.registration_number for c in CarService(session).list_fleet()] == ["KR12345"]


def test_duplicate_registration_is_rejected(session):
    service = CarService(session)
    service.create(car_input("KR12345"))
    with pytest.raises(Conflict) as exc:
        service.create(car_input("KR12345", brand="Skoda", model="Octavia"))
    assert "registration_number" in exc.value.field_errors
    assert len(service.list_fleet()) == 1


def test_fleet_is_sorted_by_brand_and_model(session):
    service = CarService(session)
    service.create(car_input("KR00001", brand="Toyota", model="Yaris"))
    service.create(car_input("KR00002", brand="Skoda", model="Octavia"))
    assert [c.brand for c in service.list_fleet()] == ["Skoda", "Toyota"]
