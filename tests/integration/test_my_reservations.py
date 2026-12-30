"""Testy integracyjne strony „Moje rezerwacje” (US-06): HTTP -> serwis -> baza."""

import re
from datetime import date, timedelta
from decimal import Decimal

from app.domain.enums import ReservationStatus, Role
from app.models import Reservation
from tests.conftest import PASSWORD, csrf, make_car, make_user

START = date(2027, 1, 10)


def _login(client, email: str):
    token = csrf(client, "/login")
    return client.post("/login", data={"csrf_token": token, "email": email, "password": PASSWORD})


def _reservation(db, user, car, start: date = START, **kw) -> Reservation:
    reservation = Reservation(
        user_id=user.id,
        car_id=car.id,
        start_date=start,
        end_date=start + timedelta(days=3),
        total_price=Decimal("300.00"),
        **kw,
    )
    db.add(reservation)
    db.commit()
    return reservation


def _rows(html: str) -> list[list[str]]:
    """Wiersze tabeli jako listy tekstów komórek (bez znaczników HTML)."""
    body = re.search(r"<tbody>(.*?)</tbody>", html, re.S).group(1)
    return [
        [re.sub(r"<[^>]+>", "", cell).strip() for cell in re.findall(r"<td>(.*?)</td>", row, re.S)]
        for row in re.findall(r"<tr>(.*?)</tr>", body, re.S)
    ]


def test_shows_number_car_dates_amount_and_status(client, db):
    r = _reservation(db, make_user(db), make_car(db), status=ReservationStatus.CONFIRMED)
    _login(client, "jan@example.com")
    page = client.get("/reservations/my")
    assert page.status_code == 200
    assert _rows(page.text) == [
        [str(r.id), "Toyota Yaris", "2027-01-10 → 2027-01-13", "300,00 zł", "Potwierdzona"]
    ]


def test_shows_only_own_reservations(client, db):
    jan, ewa = make_user(db), make_user(db, "ewa@example.com")
    _reservation(db, jan, make_car(db))
    _reservation(db, ewa, make_car(db, "KR22222", brand="Skoda", model="Fabia"))
    _login(client, "jan@example.com")
    rows = _rows(client.get("/reservations/my").text)
    assert [row[1] for row in rows] == ["Toyota Yaris"]


def test_amount_includes_late_fee(client, db):
    _reservation(db, make_user(db), make_car(db), late_fee=Decimal("150.00"))
    _login(client, "jan@example.com")
    amount = _rows(client.get("/reservations/my").text)[0][3]
    assert "450,00 zł" in amount
    assert "w tym spóźnienie 150,00 zł" in amount


def test_empty_list_shows_message(client, db):
    make_user(db)
    _login(client, "jan@example.com")
    r = client.get("/reservations/my")
    assert r.status_code == 200
    assert "Nie masz jeszcze rezerwacji." in r.text


def test_after_reserving_customer_sees_new_reservation(client, db):
    car = make_car(db)
    make_user(db)
    _login(client, "jan@example.com")
    start = date.today() + timedelta(days=1)
    r = client.post(
        f"/cars/{car.id}/reserve",
        data={
            "csrf_token": csrf(client, f"/cars/{car.id}"),
            "start_date": start.isoformat(),
            "end_date": (start + timedelta(days=2)).isoformat(),
        },
    )
    assert r.url.path == "/reservations/my"
    assert "czeka na potwierdzenie" in r.text
    assert _rows(r.text)[0][4] == "Oczekuje na potwierdzenie"


def test_requires_customer_role(client, db):
    r = client.get("/reservations/my", follow_redirects=False)
    assert r.status_code == 303
    assert r.headers["location"] == "/login?next=/reservations/my"

    make_user(db, "prac@example.com", Role.EMPLOYEE)
    _login(client, "prac@example.com")
    assert client.get("/reservations/my").status_code == 403
