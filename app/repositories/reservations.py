from collections.abc import Collection
from datetime import date

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from app.domain.enums import ReservationStatus
from app.models import Reservation


class ReservationRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def add(self, reservation: Reservation) -> Reservation:
        self.session.add(reservation)
        self.session.flush()
        return reservation

    def list_for_user(self, user_id: int) -> list[Reservation]:
        stmt = (
            select(Reservation)
            .options(joinedload(Reservation.car))
            .where(Reservation.user_id == user_id)
            .order_by(Reservation.start_date.desc(), Reservation.id.desc())
        )
        return list(self.session.scalars(stmt))

    def count_overlapping(
        self,
        car_id: int,
        start: date,
        end: date,
        statuses: Collection[ReservationStatus],
        exclude_id: int | None = None,
    ) -> int:
        stmt = select(func.count(Reservation.id)).where(
            Reservation.car_id == car_id,
            Reservation.status.in_(list(statuses)),
            Reservation.start_date < end,
            Reservation.end_date > start,
        )
        if exclude_id is not None:
            stmt = stmt.where(Reservation.id != exclude_id)
        return int(self.session.scalar(stmt) or 0)
