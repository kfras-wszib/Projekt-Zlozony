"""Testy jednostkowe oferty z filtrami (US-03): serwis + repozytorium na bazie w pamięci."""

from decimal import Decimal

import pytest

from app.domain.enums import CarCategory, CarStatus, FuelType, Transmission
from app.domain.errors import ValidationFailed
from app.models import Car
from app.schemas import CarFilterInput, parse
from app.services.car_service import CarService


def _car(reg: str, **over) -> Car:
    data = {
        "brand": "Toyota",
        "model": "Yaris",
        "year": 2022,
        "registration_number": reg,
        "category": CarCategory.ECONOMY,
        "transmission": Transmission.MANUAL,
        "fuel_type": FuelType.PETROL,
        "seats": 5,
        "daily_price": Decimal("120.00"),
        "status": CarStatus.AVAILABLE,
    }
    data.update(over)
    return Car(**data)


@pytest.fixture()
def fleet(session):
    session.add_all(
        [
            _car("KR1000A"),
            _car(
                "KR2000B",
                brand="Skoda",
                model="Kodiaq",
                category=CarCategory.SUV,
                transmission=Transmission.AUTOMATIC,
                daily_price=Decimal("260.00"),
            ),
            _car("KR3000C", category=CarCategory.SUV, daily_price=Decimal("180.00")),
            _car("KR4000D", status=CarStatus.IN_SERVICE),
            _car("KR5000E", status=CarStatus.RETIRED),
        ]
    )
    session.commit()
    return session


def _offer(session, **filters) -> list[str]:
    cars = CarService(session).offer(CarFilterInput(**filters))
    return [c.registration_number for c in cars]


def test_offer_shows_only_available_cars(fleet):
    assert set(_offer(fleet)) == {"KR1000A", "KR2000B", "KR3000C"}


def test_offer_is_sorted_by_price(fleet):
    assert _offer(fleet) == ["KR1000A", "KR3000C", "KR2000B"]


def test_filter_by_category(fleet):
    assert set(_offer(fleet, category=CarCategory.SUV)) == {"KR2000B", "KR3000C"}


def test_filter_by_transmission(fleet):
    assert _offer(fleet, transmission=Transmission.AUTOMATIC) == ["KR2000B"]


def test_filter_by_max_price_includes_equal_price(fleet):
    assert _offer(fleet, max_price=Decimal("180")) == ["KR1000A", "KR3000C"]


def test_all_filters_combined(fleet):
    assert _offer(
        fleet,
        category=CarCategory.SUV,
        transmission=Transmission.MANUAL,
        max_price=Decimal("200"),
    ) == ["KR3000C"]


def test_no_match_returns_empty_list(fleet):
    assert _offer(fleet, category=CarCategory.VAN) == []


@pytest.mark.parametrize("price", ["0", "-10", "abc"])
def test_invalid_max_price_is_rejected_with_polish_message(price):
    with pytest.raises(ValidationFailed) as exc:
        parse(CarFilterInput, {"max_price": price})
    assert "max_price" in exc.value.field_errors


def test_empty_filters_are_ignored():
    data = parse(CarFilterInput, {"category": "", "transmission": "", "max_price": ""})
    assert data == CarFilterInput()
