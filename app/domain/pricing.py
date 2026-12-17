"""Reguły cenowe wypożyczalni (czysta logika biznesowa, bez zależności od bazy)."""

from datetime import date
from decimal import ROUND_HALF_UP, Decimal

LONG_RENTAL_DAYS = 7  # od tylu dni przysługuje rabat (US-13)
LONG_RENTAL_DISCOUNT = Decimal("0.10")
LATE_FEE_MULTIPLIER = Decimal("1.5")  # opłata za każdy dzień spóźnienia (US-20)

_CENT = Decimal("0.01")


def money(value: Decimal | int | str) -> Decimal:
    return Decimal(value).quantize(_CENT, rounding=ROUND_HALF_UP)


def rental_days(start: date, end: date) -> int:
    """Liczba dób najmu: od dnia odbioru (włącznie) do dnia zwrotu (wyłącznie)."""
    return max((end - start).days, 0)


def discount_rate(days: int) -> Decimal:
    return LONG_RENTAL_DISCOUNT if days >= LONG_RENTAL_DAYS else Decimal("0")


def calculate_price(daily_price: Decimal, start: date, end: date) -> Decimal:
    days = rental_days(start, end)
    base = Decimal(daily_price) * days
    return money(base * (Decimal("1") - discount_rate(days)))


def calculate_late_fee(daily_price: Decimal, planned_end: date, actual_return: date) -> Decimal:
    late_days = max((actual_return - planned_end).days, 0)
    return money(Decimal(daily_price) * LATE_FEE_MULTIPLIER * late_days)
