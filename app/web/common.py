"""Wspólne elementy interfejsu HTML: szablony, CSRF, komunikaty flash."""

import secrets
from pathlib import Path
from typing import Any

from fastapi import Depends, Request
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.deps import current_user_or_none, get_db, require_role
from app.domain.enums import (
    CarCategory,
    CarStatus,
    FuelType,
    ReservationStatus,
    Role,
    Transmission,
    label,
)
from app.domain.errors import Forbidden
from app.models import User

templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))
templates.env.globals.update(
    label=label,
    CarCategory=CarCategory,
    CarStatus=CarStatus,
    FuelType=FuelType,
    ReservationStatus=ReservationStatus,
    Role=Role,
    Transmission=Transmission,
)
templates.env.filters["pln"] = lambda v: f"{float(v):,.2f} zł".replace(",", " ").replace(".", ",")


def csrf_token(request: Request) -> str:
    token = request.session.get("csrf")
    if not token:
        token = secrets.token_urlsafe(32)
        request.session["csrf"] = token
    return token


async def read_form(request: Request) -> dict[str, Any]:
    """Odczytuje formularz i weryfikuje token CSRF."""
    form = await request.form()
    data = {k: v for k, v in form.items() if k != "csrf_token"}
    sent = form.get("csrf_token")
    expected = request.session.get("csrf")
    if not expected or not isinstance(sent, str) or not secrets.compare_digest(sent, expected):
        raise Forbidden("Sesja formularza wygasła. Odśwież stronę i spróbuj ponownie.")
    return data


def flash(request: Request, message: str, kind: str = "success") -> None:
    request.session.setdefault("flash", []).append({"kind": kind, "message": message})


def pop_flashes(request: Request) -> list[dict[str, str]]:
    return request.session.pop("flash", [])


def render(request: Request, name: str, status_code: int = 200, **context: Any):
    db_user = context.pop("user", None)
    return templates.TemplateResponse(
        request,
        name,
        {
            "user": db_user,
            "csrf_token": csrf_token(request),
            "flashes": pop_flashes(request),
            **context,
        },
        status_code=status_code,
    )


# ----- zależności -----


def optional_user(request: Request, db: Session = Depends(get_db)) -> User | None:
    return current_user_or_none(request, db)


def logged_user(user: User | None = Depends(optional_user)) -> User:
    return require_role(user)


def customer(user: User | None = Depends(optional_user)) -> User:
    return require_role(user, Role.CUSTOMER)


def employee(user: User | None = Depends(optional_user)) -> User:
    return require_role(user, Role.EMPLOYEE)
