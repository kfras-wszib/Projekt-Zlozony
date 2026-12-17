from datetime import date
from decimal import Decimal

import pytest

from app.domain import pricing


def test_rental_days_counts_nights():
    assert pricing.rental_days(date(2026, 1, 1), date(2026, 1, 4)) == 3


def test_rental_days_never_negative():
    assert pricing.rental_days(date(2026, 1, 4), date(2026, 1, 1)) == 0


@pytest.mark.parametrize(
    ("days", "expected"),
    [(1, "100.00"), (6, "600.00"), (7, "630.00"), (10, "900.00")],
)
def test_price_with_long_rental_discount(days, expected):
    start = date(2026, 3, 1)
    end = date(2026, 3, 1 + days)
    assert pricing.calculate_price(Decimal("100"), start, end) == Decimal(expected)


def test_price_rounding_to_grosz():
    price = pricing.calculate_price(Decimal("99.99"), date(2026, 1, 1), date(2026, 1, 8))
    assert price == Decimal("629.94")  # 7 * 99.99 * 0.9 = 629.937


def test_late_fee_zero_when_on_time_or_early():
    assert pricing.calculate_late_fee(Decimal("100"), date(2026, 1, 5), date(2026, 1, 5)) == 0
    assert pricing.calculate_late_fee(Decimal("100"), date(2026, 1, 5), date(2026, 1, 3)) == 0


def test_late_fee_one_and_half_daily_price_per_day():
    fee = pricing.calculate_late_fee(Decimal("100"), date(2026, 1, 5), date(2026, 1, 7))
    assert fee == Decimal("300.00")
