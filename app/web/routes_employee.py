"""HTML: panel pracownika.

US-02: strona startowa pracownika chroniona rolą (klient dostaje 403).
US-08: flota – lista i dodawanie samochodów.
Edycja i usuwanie aut (US-09, US-10) oraz lista rezerwacji (US-11) dochodzą w kolejnych kartach.
"""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.deps import get_db
from app.domain.errors import DomainError
from app.models import User
from app.schemas import CarInput, parse
from app.services.car_service import CarService
from app.web.common import employee, flash, read_form, render

router = APIRouter(prefix="/admin")


# ----- flota -----


@router.get("/cars")
def fleet(request: Request, user: User = Depends(employee), db: Session = Depends(get_db)):
    return render(request, "admin/cars.html", user=user, cars=CarService(db).list_fleet())


@router.get("/cars/new")
def car_new_form(request: Request, user: User = Depends(employee)):
    return render(request, "admin/car_form.html", user=user, form={}, errors={})


@router.post("/cars/new")
async def car_create(
    request: Request, user: User = Depends(employee), db: Session = Depends(get_db)
):
    form = await read_form(request)
    try:
        car = CarService(db).create(parse(CarInput, form))
    except DomainError as exc:
        return render(
            request,
            "admin/car_form.html",
            exc.status_code,
            user=user,
            form=form,
            errors=exc.field_errors,
            error=exc.message,
        )
    flash(request, f"Dodano samochód {car.display_name}.")
    return RedirectResponse("/admin/cars", status_code=303)


# ----- rezerwacje -----


@router.get("/reservations")
def reservations(request: Request, user: User = Depends(employee)):
    return render(request, "admin/reservations.html", user=user)
