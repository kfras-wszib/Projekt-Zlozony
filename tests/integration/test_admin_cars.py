"""Testy integracyjne US-08: dodawanie auta przez pracownika (HTTP -> serwis -> baza)."""

from sqlalchemy import select

from app.domain.enums import CarStatus, Role
from app.models import Car
from app.schemas import RegisterInput
from app.services.auth_service import AuthService
from tests.conftest import PASSWORD, csrf


def _login(client, db, email: str, role: Role) -> None:
    AuthService(db).register(
        RegisterInput(email=email, password=PASSWORD, full_name="Jan Testowy", phone="600100200"),
        role=role,
    )
    client.post(
        "/login",
        data={
            "csrf_token": csrf(client, "/login"),
            "email": email,
            "password": PASSWORD,
            "next": "/",
        },
    )


def _employee(client, db) -> None:
    _login(client, db, "prac@example.com", Role.EMPLOYEE)


def _payload(client, **overrides) -> dict:
    data = {
        "csrf_token": csrf(client, "/admin/cars/new"),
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


def test_employee_adds_car_and_sees_it_in_fleet_as_available(client, db):
    _employee(client, db)
    r = client.post("/admin/cars/new", data=_payload(client))
    assert r.status_code == 200
    assert r.url.path == "/admin/cars"
    assert "Dodano samochód Toyota Yaris (2022)." in r.text
    assert "KR12345" in r.text
    assert "Dostępny" in r.text
    car = db.scalar(select(Car).where(Car.registration_number == "KR12345"))
    assert car is not None
    assert car.status == CarStatus.AVAILABLE


def test_duplicate_registration_shows_field_error(client, db):
    _employee(client, db)
    client.post("/admin/cars/new", data=_payload(client))
    r = client.post("/admin/cars/new", data=_payload(client, model="Corolla"))
    assert r.status_code == 409
    assert "Ten numer rejestracyjny jest już w bazie." in r.text
    assert len(db.scalars(select(Car)).all()) == 1


def test_invalid_data_shows_messages_at_fields(client, db):
    _employee(client, db)
    r = client.post(
        "/admin/cars/new",
        data=_payload(client, year="1980", seats="1", daily_price="0"),
    )
    assert r.status_code == 422
    assert r.text.count('aria-invalid="true"') == 3
    assert "Wartość musi wynosić co najmniej 1990." in r.text
    assert "Wartość musi wynosić co najmniej 2." in r.text
    assert db.scalar(select(Car)) is None


def test_year_from_the_future_is_rejected(client, db):
    _employee(client, db)
    r = client.post("/admin/cars/new", data=_payload(client, year="2099"))
    assert r.status_code == 422
    assert "Rok produkcji nie może być z przyszłości." in r.text


def test_customer_cannot_open_or_submit_car_form(client, db):
    _login(client, db, "jan@example.com", Role.CUSTOMER)
    assert client.get("/admin/cars/new").status_code == 403
    r = client.post("/admin/cars/new", data={"csrf_token": "x", "brand": "Toyota"})
    assert r.status_code == 403
    assert db.scalar(select(Car)) is None


def test_anonymous_is_redirected_to_login(client):
    r = client.get("/admin/cars", follow_redirects=False)
    assert r.status_code == 303
    assert r.headers["location"] == "/login?next=/admin/cars"


def test_new_car_appears_in_customer_offer(client, db):
    _employee(client, db)
    client.post("/admin/cars/new", data=_payload(client))
    r = client.get("/cars")
    assert r.status_code == 200
    assert "Toyota Yaris" in r.text
    assert "Znaleziono samochodów: <strong>1</strong>" in r.text
