from datetime import date, timedelta

import pytest

from app.domain import rules
from app.domain.errors import ValidationFailed

TODAY = date(2026, 6, 1)


def test_valid_period_passes():
    rules.validate_period(TODAY, TODAY + timedelta(days=3), TODAY)


def test_start_in_past_rejected():
    with pytest.raises(ValidationFailed) as exc:
        rules.validate_period(TODAY - timedelta(days=1), TODAY + timedelta(days=2), TODAY)
    assert "przeszłości" in exc.value.field_errors["start_date"]


def test_end_not_after_start_rejected():
    with pytest.raises(ValidationFailed) as exc:
        rules.validate_period(TODAY, TODAY, TODAY)
    assert "end_date" in exc.value.field_errors


def test_too_long_rental_rejected():
    with pytest.raises(ValidationFailed) as exc:
        rules.validate_period(TODAY, TODAY + timedelta(days=rules.MAX_RENTAL_DAYS + 1), TODAY)
    assert "30" in exc.value.field_errors["end_date"]


def test_too_far_in_advance_rejected():
    start = TODAY + timedelta(days=rules.MAX_ADVANCE_DAYS + 1)
    with pytest.raises(ValidationFailed):
        rules.validate_period(start, start + timedelta(days=1), TODAY)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        ((1, 5), (3, 8), True),  # częściowe nakładanie
        ((1, 5), (2, 3), True),  # zawieranie
        ((1, 5), (5, 8), False),  # zwrot i odbiór tego samego dnia
        ((5, 8), (1, 5), False),
        ((1, 3), (6, 9), False),
    ],
)
def test_periods_overlap(a, b, expected):
    d = lambda n: date(2026, 1, n)  # noqa: E731
    assert rules.periods_overlap(d(a[0]), d(a[1]), d(b[0]), d(b[1])) is expected
