"""Testy integracyjne interfejsu HTML: rezerwacja przez formularz (US-05)."""

from datetime import date, timedelta

from sqlalchemy import func, select

from app.models import Reservation
from tests.conftest import PASSWORD, csrf, make_car, make_user


def _login(client, email):
    token = csrf(client, "/login")
    return client.post("/login", data={"csrf_token": token, "email": email, "password": PASSWORD})


def _reserve(client, car, start, end):
    return client.post(
        f"/cars/{car.id}/reserve",
        data={
            "csrf_token": csrf(client, f"/cars/{car.id}"),
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
        },
    )


def _count(db):
    return db.scalar(select(func.count(Reservation.id)))


def test_reserve_via_form(client, db):
    car = make_car(db)
    make_user(db)
    _login(client, "jan@example.com")
    start = date.today() + timedelta(days=1)

    bad = _reserve(client, car, start, start)
    assert bad.status_code == 422
    assert "Data zwrotu musi być późniejsza" in bad.text
    past = _reserve(client, car, date.today() - timedelta(days=1), start)
    assert past.status_code == 422
    assert "nie może być w przeszłości" in past.text
    assert _count(db) == 0

    ok = _reserve(client, car, start, start + timedelta(days=7))
    assert ok.status_code == 200
    assert "czeka na potwierdzenie" in ok.text
    assert "630.00 zł" in ok.text

    busy = _reserve(client, car, start + timedelta(days=1), start + timedelta(days=3))
    assert busy.status_code == 409
    assert "Samochód jest już zarezerwowany w wybranym terminie" in busy.text
    assert _count(db) == 1


def test_anonymous_sees_login_link_and_cannot_reserve(client, db):
    car = make_car(db)
    assert f'href="/login?next=/cars/{car.id}"' in client.get(f"/cars/{car.id}").text
    r = client.post(f"/cars/{car.id}/reserve", data={}, follow_redirects=False)
    assert r.status_code == 303 and r.headers["location"].startswith("/login")
    assert _count(db) == 0
