"""Reguły biznesowe rezerwacji: walidacja terminu i kolizje (US-05)."""

from datetime import date, timedelta

from app.domain.enums import ReservationStatus as RS
from app.domain.errors import ValidationFailed

MAX_RENTAL_DAYS = 30
MAX_ADVANCE_DAYS = 365

# Rezerwacje w tych statusach blokują samochód w danym terminie.
BLOCKING_STATUSES = frozenset({RS.PENDING, RS.CONFIRMED, RS.PICKED_UP})


def validate_period(start: date, end: date, today: date) -> None:
    errors: dict[str, str] = {}
    if start < today:
        errors["start_date"] = "Data odbioru nie może być w przeszłości."
    elif start > today + timedelta(days=MAX_ADVANCE_DAYS):
        errors["start_date"] = f"Można rezerwować maksymalnie {MAX_ADVANCE_DAYS} dni naprzód."
    if end <= start:
        errors["end_date"] = "Data zwrotu musi być późniejsza niż data odbioru."
    elif (end - start).days > MAX_RENTAL_DAYS:
        errors["end_date"] = f"Maksymalny okres najmu to {MAX_RENTAL_DAYS} dni."
    if errors:
        raise ValidationFailed("Nieprawidłowy termin rezerwacji.", errors)


def periods_overlap(a_start: date, a_end: date, b_start: date, b_end: date) -> bool:
    """Okresy [start, end) – zwrot i kolejny odbiór tego samego dnia nie kolidują."""
    return a_start < b_end and b_start < a_end
