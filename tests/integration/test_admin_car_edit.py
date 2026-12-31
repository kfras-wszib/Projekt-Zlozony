"""Testy integracyjne US-09: edycja auta przez pracownika (HTTP -> serwis -> baza)."""

from datetime import date
from decimal import Decimal

from sqlalchemy import select

from app.domain.enums import Role
from app.models import Car, Reservation
from app.schemas import RegisterInput
from app.services.auth_service import AuthService
from tests.conftest import PASSWORD, csrf


def _register(db, email: str, role: Role):
    return AuthService(db).register(
        RegisterInput(email=email, password=PASSWORD, full_name="Jan Testowy", phone="600100200"),
        role=role,
    )


def _login(client, db, email: str, role: Role) -> None:
    _register(db, email, role)
    client.post(
        "/login",
        data={
            "csrf_token": csrf(client, "/login"),
            "email": email,
            "password": PASSWORD,
            "next": "/",
        },
    )


def _form(client, **overrides) -> dict:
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
        "daily_price": "100.00",
        "description": "",
    }
    data.update(overrides)
    return data


def _employee_with_car(client, db, **overrides) -> Car:
    _login(client, db, "prac@example.com", Role.EMPLOYEE)
    client.post("/admin/cars/new", data=_form(client, **overrides))
    return db.scalar(select(Car).where(Car.registration_number == "KR12345"))


def test_edit_form_is_prefilled(client, db):
    car = _employee_with_car(client, db)
    r = client.get(f"/admin/cars/{car.id}/edit")
    assert r.status_code == 200
    assert "Edycja: Toyota Yaris (2022)" in r.text
    assert 'value="KR12345"' in r.text
    assert 'value="Toyota"' in r.text


def test_employee_changes_price(client, db):
    car = _employee_with_car(client, db)
    r = client.post(f"/admin/cars/{car.id}/edit", data=_form(client, daily_price="150.00"))
    assert r.status_code == 200
    assert r.url.path == "/admin/cars"
    assert "Zapisano zmiany: Toyota Yaris (2022)." in r.text
    db.refresh(car)
    assert car.daily_price == Decimal("150.00")


def test_existing_reservation_keeps_its_price(client, db):
    car = _employee_with_car(client, db)
    customer = _register(db, "klient@example.com", Role.CUSTOMER)
    reservation = Reservation(
        user_id=customer.id,
        car_id=car.id,
        start_date=date(2026, 12, 20),
        end_date=date(2026, 12, 23),
        total_price=Decimal("300.00"),
    )
    db.add(reservation)
    db.commit()

    client.post(f"/admin/cars/{car.id}/edit", data=_form(client, daily_price="150.00"))

    db.refresh(car)
    db.refresh(reservation)
    assert car.daily_price == Decimal("150.00")
    assert reservation.total_price == Decimal("300.00")


def test_edit_rejects_registration_of_another_car(client, db):
    _employee_with_car(client, db)
    client.post("/admin/cars/new", data=_form(client, registration_number="KR22222", model="Aygo"))
    other = db.scalar(select(Car).where(Car.registration_number == "KR22222"))
    r = client.post(
        f"/admin/cars/{other.id}/edit", data=_form(client, registration_number="KR12345")
    )
    assert r.status_code == 409
    assert "Ten numer rejestracyjny jest już w bazie." in r.text
    db.refresh(other)
    assert other.registration_number == "KR22222"


def test_edit_with_invalid_data_shows_messages(client, db):
    car = _employee_with_car(client, db)
    r = client.post(f"/admin/cars/{car.id}/edit", data=_form(client, seats="1", year="1900"))
    assert r.status_code == 422
    assert r.text.count('aria-invalid="true"') == 2
    db.refresh(car)
    assert car.seats == 5


def test_edit_unknown_car_returns_404(client, db):
    _login(client, db, "prac@example.com", Role.EMPLOYEE)
    assert client.get("/admin/cars/999/edit").status_code == 404


def test_customer_cannot_edit_car(client, db):
    car = _employee_with_car(client, db)
    client.post("/logout", data={"csrf_token": csrf(client, "/admin/cars")})
    _login(client, db, "klient@example.com", Role.CUSTOMER)
    assert client.get(f"/admin/cars/{car.id}/edit").status_code == 403
    r = client.post(f"/admin/cars/{car.id}/edit", data={"csrf_token": "x"})
    assert r.status_code == 403


def test_anonymous_edit_redirects_to_login(client):
    r = client.get("/admin/cars/1/edit", follow_redirects=False)
    assert r.status_code == 303
    assert r.headers["location"] == "/login?next=/admin/cars/1/edit"
