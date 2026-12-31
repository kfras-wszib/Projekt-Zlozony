"""US-08: walidacja formularza dodawania auta (kryteria akceptacji)."""

from datetime import date
from decimal import Decimal

import pytest

from app.domain.errors import ValidationFailed
from app.schemas import CarInput, parse


def valid_data(**overrides) -> dict:
    data = {
        "brand": "Toyota",
        "model": "Yaris",
        "year": "2022",
        "registration_number": "KR12345",
        "category": "ECONOMY",
        "transmission": "MANUAL",
        "fuel_type": "PETROL",
        "seats": "5",
        "daily_price": "120.00",
        "description": "",
    }
    data.update(overrides)
    return data


def test_valid_data_is_accepted():
    car = parse(CarInput, valid_data())
    assert car.brand == "Toyota"
    assert car.daily_price == Decimal("120.00")


def test_registration_number_is_normalized():
    car = parse(CarInput, valid_data(registration_number="kr 12345"))
    assert car.registration_number == "KR12345"


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("year", "1989"),
        ("year", str(date.today().year + 5)),
        ("seats", "1"),
        ("seats", "10"),
        ("daily_price", "0"),
        ("daily_price", "-10"),
        ("registration_number", "!!"),
    ],
)
def test_invalid_value_gives_field_error(field, value):
    with pytest.raises(ValidationFailed) as exc:
        parse(CarInput, valid_data(**{field: value}))
    assert field in exc.value.field_errors


def test_missing_required_fields_are_reported():
    with pytest.raises(ValidationFailed) as exc:
        parse(CarInput, {})
    assert {"brand", "model", "year", "registration_number", "seats", "daily_price"} <= set(
        exc.value.field_errors
    )
