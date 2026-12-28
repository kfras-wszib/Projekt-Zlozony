"""Testy integracyjne strony oferty (US-03): HTTP -> serwis -> baza."""

from decimal import Decimal

from app.domain.enums import CarCategory, CarStatus, FuelType, Transmission
from app.models import Car


def _add(db, reg: str, brand: str, **over) -> None:
    data = {
        "brand": brand,
        "model": "Test",
        "year": 2021,
        "registration_number": reg,
        "category": CarCategory.COMPACT,
        "transmission": Transmission.MANUAL,
        "fuel_type": FuelType.DIESEL,
        "seats": 5,
        "daily_price": Decimal("150.00"),
        "status": CarStatus.AVAILABLE,
    }
    data.update(over)
    db.add(Car(**data))
    db.commit()


def test_offer_page_is_public_and_lists_available_cars(client, db):
    _add(db, "KR1111A", "Opel")
    _add(db, "KR2222B", "Ford", status=CarStatus.IN_SERVICE)
    r = client.get("/cars")
    assert r.status_code == 200
    assert "Opel" in r.text
    assert "Ford" not in r.text
    assert "Znaleziono samochodów: <strong>1</strong>" in r.text


def test_offer_filters_by_all_criteria_and_shows_count(client, db):
    _add(db, "KR1111A", "Opel")
    _add(db, "KR2222B", "Volvo", category=CarCategory.SUV, transmission=Transmission.AUTOMATIC)
    _add(db, "KR3333C", "Kia", category=CarCategory.SUV, daily_price=Decimal("400"))
    r = client.get(
        "/cars", params={"category": "SUV", "transmission": "AUTOMATIC", "max_price": "300"}
    )
    assert r.status_code == 200
    assert "Volvo" in r.text
    assert "Opel" not in r.text and "Kia" not in r.text
    assert "Znaleziono samochodów: <strong>1</strong>" in r.text


def test_offer_keeps_selected_filters_in_form(client, db):
    r = client.get("/cars", params={"category": "SUV", "max_price": "250"})
    assert '<option value="SUV" selected>' in r.text
    assert 'value="250"' in r.text


def test_invalid_price_shows_message_next_to_field(client, db):
    _add(db, "KR1111A", "Opel")
    r = client.get("/cars", params={"max_price": "0"})
    assert r.status_code == 422
    assert 'id="e-max_price"' in r.text
    assert "Wartość musi być większa niż 0." in r.text


def test_empty_result_shows_hint(client, db):
    r = client.get("/cars", params={"category": "VAN"})
    assert r.status_code == 200
    assert "Brak samochodów spełniających wybrane kryteria" in r.text
