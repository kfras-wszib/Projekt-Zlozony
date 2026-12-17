"""HTML: rejestracja (US-01), logowanie i wylogowanie (US-02)."""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.deps import get_db, login_session, logout_session
from app.domain.enums import Role
from app.domain.errors import DomainError
from app.models import User
from app.schemas import LoginInput, RegisterInput, parse
from app.services.auth_service import AuthService
from app.web.common import flash, optional_user, read_form, render

router = APIRouter()

# Strona startowa po zalogowaniu. Oferta (/cars, US-03) wchodzi w Sprincie 2 –
# do tego czasu klient trafia na stronę główną.
CUSTOMER_HOME = "/"
EMPLOYEE_HOME = "/admin/reservations"


def _safe_next(target: str | None) -> str:
    """Pozwala wrócić tylko na adres w tej aplikacji (ochrona przed open redirect)."""
    return target if target and target.startswith("/") and not target.startswith("//") else "/"


def _home_for(user: User) -> str:
    return EMPLOYEE_HOME if user.role == Role.EMPLOYEE else CUSTOMER_HOME


@router.get("/register")
def register_form(request: Request, user: User | None = Depends(optional_user)):
    return render(request, "register.html", user=user, form={}, errors={})


@router.post("/register")
async def register(request: Request, db: Session = Depends(get_db)):
    form = await read_form(request)
    try:
        data = parse(RegisterInput, form)
        if form.get("password") != form.get("password_confirm"):
            raise DomainError("Formularz zawiera błędy.", {"password_confirm": "Hasła się różnią."})
        user = AuthService(db).register(data)
    except DomainError as exc:
        form.pop("password", None)
        form.pop("password_confirm", None)
        return render(
            request, "register.html", 422, form=form, errors=exc.field_errors, error=exc.message
        )
    login_session(request, user)
    flash(request, f"Witaj, {user.full_name}! Konto zostało utworzone.")
    return RedirectResponse("/", status_code=303)


@router.get("/login")
def login_form(request: Request, next: str = "/", user: User | None = Depends(optional_user)):  # noqa: A002
    return render(request, "login.html", user=user, form={}, errors={}, next=next)


@router.post("/login")
async def login(request: Request, db: Session = Depends(get_db)):
    form = await read_form(request)
    next_url = _safe_next(form.pop("next", None))
    try:
        user = AuthService(db).authenticate(parse(LoginInput, form))
    except DomainError as exc:
        return render(
            request,
            "login.html",
            401 if exc.status_code == 401 else 422,
            form={"email": form.get("email", "")},
            errors=exc.field_errors,
            error=exc.message,
            next=next_url,
        )
    login_session(request, user)
    flash(request, f"Zalogowano jako {user.full_name}.")
    return RedirectResponse(next_url if next_url != "/" else _home_for(user), status_code=303)


@router.post("/logout")
async def logout(request: Request):
    await read_form(request)
    logout_session(request)
    flash(request, "Wylogowano.")
    return RedirectResponse("/login", status_code=303)
