"""HTML: rejestracja konta klienta (US-01)."""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.deps import get_db, login_session
from app.domain.errors import DomainError
from app.models import User
from app.schemas import RegisterInput, parse
from app.services.auth_service import AuthService
from app.web.common import flash, optional_user, read_form, render

router = APIRouter()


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
