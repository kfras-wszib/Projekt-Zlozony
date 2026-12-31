"""Schematy danych wejściowych (Pydantic) z polskimi komunikatami walidacji (W5)."""

import re
from datetime import date
from decimal import Decimal
from typing import Any

from pydantic import BaseModel, EmailStr, Field, ValidationError, field_validator

from app.domain.enums import CarCategory, FuelType, Transmission
from app.domain.errors import ValidationFailed

PHONE_RE = re.compile(r"^\+?[0-9 ]{9,15}$")
REGISTRATION_RE = re.compile(r"^[A-Z]{1,3}[A-Z0-9]{3,7}$")

_MESSAGES = {
    "missing": "To pole jest wymagane.",
    "string_too_short": "Wartość jest za krótka (min. {min_length} znaków).",
    "string_too_long": "Wartość jest za długa (maks. {max_length} znaków).",
    "int_parsing": "Podaj liczbę całkowitą.",
    "decimal_parsing": "Podaj poprawną kwotę.",
    "decimal_max_places": "Podaj kwotę z maks. {decimal_places} miejscami po przecinku.",
    "greater_than": "Wartość musi być większa niż {gt}.",
    "greater_than_equal": "Wartość musi wynosić co najmniej {ge}.",
    "less_than_equal": "Wartość może wynosić maksymalnie {le}.",
    "date_from_datetime_parsing": "Podaj poprawną datę.",
    "date_parsing": "Podaj poprawną datę.",
    "enum": "Wybierz jedną z dostępnych opcji.",
    "value_error": "{msg}",
}


def polish_errors(exc: ValidationError) -> dict[str, str]:
    """Zamienia błędy Pydantic na słownik pole -> komunikat po polsku."""
    result: dict[str, str] = {}
    for err in exc.errors():
        field = str(err["loc"][-1]) if err["loc"] else "__all__"
        ctx: dict[str, Any] = dict(err.get("ctx") or {})
        template = _MESSAGES.get(err["type"])
        if err["type"] == "value_error":
            message = str(ctx.get("error", err["msg"])).removeprefix("Value error, ")
            if "email" in err["msg"].lower() and "@" in err["msg"]:
                message = "Podaj poprawny adres e-mail."
        elif template:
            message = template.format(**ctx)
        else:
            message = "Nieprawidłowa wartość."
        result.setdefault(field, message)
    return result


def parse[T: BaseModel](schema: type[T], data: dict[str, Any]) -> T:
    """Waliduje dane i zgłasza ValidationFailed z komunikatami przy polach."""
    cleaned = {k: (v.strip() if isinstance(v, str) else v) for k, v in data.items()}
    cleaned = {k: v for k, v in cleaned.items() if v != ""}
    try:
        return schema.model_validate(cleaned)
    except ValidationError as exc:
        raise ValidationFailed("Formularz zawiera błędy.", polish_errors(exc)) from exc


# ---------- wejście ----------


def validate_phone(v: str) -> str:
    if not PHONE_RE.match(v):
        raise ValueError("Podaj poprawny numer telefonu (9–15 cyfr, opcjonalnie +).")
    return v


class RegisterInput(BaseModel):
    """US-01: dane formularza rejestracji konta klienta."""

    email: EmailStr
    password: str = Field(min_length=8, max_length=72)
    full_name: str = Field(min_length=3, max_length=120)
    phone: str

    @field_validator("email", mode="before")
    @classmethod
    def _email_lower(cls, v: Any) -> Any:
        if isinstance(v, str) and "@" not in v:
            raise ValueError("Podaj poprawny adres e-mail.")
        return v.lower() if isinstance(v, str) else v

    @field_validator("password")
    @classmethod
    def _password_strength(cls, v: str) -> str:
        if not re.search(r"[A-Za-z]", v) or not re.search(r"\d", v):
            raise ValueError("Hasło musi zawierać co najmniej jedną literę i jedną cyfrę.")
        return v

    @field_validator("phone")
    @classmethod
    def _phone(cls, v: str) -> str:
        return validate_phone(v)


class LoginInput(BaseModel):
    """US-02: dane formularza logowania."""

    email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=1, max_length=72)


class CarFilterInput(BaseModel):
    """US-03: filtry oferty (wszystkie opcjonalne)."""

    category: CarCategory | None = None
    transmission: Transmission | None = None
    max_price: Decimal | None = Field(default=None, gt=0, le=100000, decimal_places=2)


class CarInput(BaseModel):
    """US-08: dane formularza dodawania samochodu do floty (pracownik)."""

    brand: str = Field(min_length=1, max_length=50)
    model: str = Field(min_length=1, max_length=50)
    year: int = Field(ge=1990)
    registration_number: str
    category: CarCategory
    transmission: Transmission
    fuel_type: FuelType
    seats: int = Field(ge=2, le=9)
    daily_price: Decimal = Field(gt=0, le=10000, max_digits=10, decimal_places=2)
    description: str = Field(default="", max_length=500)

    @field_validator("year")
    @classmethod
    def _year(cls, v: int) -> int:
        if v > date.today().year + 1:
            raise ValueError("Rok produkcji nie może być z przyszłości.")
        return v

    @field_validator("registration_number", mode="before")
    @classmethod
    def _registration(cls, v: Any) -> Any:
        if isinstance(v, str):
            v = v.replace(" ", "").upper()
            if not REGISTRATION_RE.match(v) or len(v) > 8:
                raise ValueError("Podaj poprawny numer rejestracyjny (np. KR12345).")
        return v
