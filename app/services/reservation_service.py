"""Logika biznesowa rezerwacji: złożenie (US-05), lista klienta (US-06)."""

from collections.abc import Callable
from datetime import date

from sqlalchemy.orm import Session

from app.domain import pricing, rules
from app.domain.enums import CarStatus, ReservationStatus
from app.domain.errors import Conflict, NotFound
from app.models import Reservation, User
from app.repositories.cars import CarRepository
from app.repositories.reservations import ReservationRepository
from app.schemas import ReservationInput

RS = ReservationStatus


class ReservationService:
    def __init__(self, session: Session, today: Callable[[], date] = date.today) -> None:
        self.session = session
        self.today = today
        self.cars = CarRepository(session)
        self.reservations = ReservationRepository(session)

    def create(self, user: User, data: ReservationInput) -> Reservation:
        car = self.cars.get_for_update(data.car_id)
        if not car or car.status != CarStatus.AVAILABLE:
            raise NotFound("Ten samochód nie jest dostępny do rezerwacji.")
        rules.validate_period(data.start_date, data.end_date, self.today())
        if self.reservations.count_overlapping(
            car.id, data.start_date, data.end_date, rules.BLOCKING_STATUSES
        ):
            raise Conflict(
                "Samochód jest już zarezerwowany w wybranym terminie. Wybierz inne daty.",
                {"start_date": "Termin koliduje z inną rezerwacją."},
            )
        reservation = Reservation(
            user_id=user.id,
            car_id=car.id,
            start_date=data.start_date,
            end_date=data.end_date,
            total_price=pricing.calculate_price(car.daily_price, data.start_date, data.end_date),
            notes=data.notes,
            status=RS.PENDING,
        )
        self.reservations.add(reservation)
        self.session.commit()
        return reservation

    def list_for_user(self, user: User) -> list[Reservation]:
        return self.reservations.list_for_user(user.id)
