"""Testy jednostkowe warstwy serwisów (logika biznesowa) na bazie SQLite w pamięci."""

from datetime import date, timedelta
from decimal import Decimal

import pytest

from app.domain.enums import CarStatus, ReservationStatus
from app.domain.errors import Conflict, NotFound
from app.schemas import ReservationInput
from app.services.reservation_service import ReservationService
from tests.conftest import TODAY, make_car, make_user


def d(n: int) -> date:
    return TODAY + timedelta(days=n)


def res_service(session, today=TODAY):
    return ReservationService(session, today=lambda: today)


# ---------- ReservationService ----------


def test_create_reservation_calculates_price(session):
    user, car = make_user(session), make_car(session, price="100")
    r = res_service(session).create(
        user, ReservationInput(car_id=car.id, start_date=d(1), end_date=d(8))
    )
    assert r.status == ReservationStatus.PENDING
    assert r.total_price == Decimal("630.00")  # 7 dni z rabatem 10%


def test_double_booking_prevented(session):
    user, car = make_user(session), make_car(session)
    service = res_service(session)
    service.create(user, ReservationInput(car_id=car.id, start_date=d(1), end_date=d(4)))
    with pytest.raises(Conflict):
        service.create(user, ReservationInput(car_id=car.id, start_date=d(3), end_date=d(6)))


def test_pickup_on_return_day_is_allowed(session):
    user, car = make_user(session), make_car(session)
    service = res_service(session)
    service.create(user, ReservationInput(car_id=car.id, start_date=d(1), end_date=d(4)))
    assert service.create(user, ReservationInput(car_id=car.id, start_date=d(4), end_date=d(6))).id


def test_list_for_user_returns_only_own_newest_first(session):
    jan, ewa = make_user(session), make_user(session, "ewa@example.com")
    car = make_car(session)
    service = res_service(session)

    def reserve(user, start, end):
        data = ReservationInput(car_id=car.id, start_date=d(start), end_date=d(end))
        return service.create(user, data).id

    earlier, later = reserve(jan, 1, 3), reserve(jan, 10, 12)
    other = reserve(ewa, 5, 7)

    assert [r.id for r in service.list_for_user(jan)] == [later, earlier]
    assert [r.id for r in service.list_for_user(ewa)] == [other]


def test_cannot_reserve_car_in_service(session):
    user, car = make_user(session), make_car(session)
    car.status = CarStatus.IN_SERVICE
    session.commit()
    with pytest.raises(NotFound):
        res_service(session).create(
            user, ReservationInput(car_id=car.id, start_date=d(1), end_date=d(2))
        )
