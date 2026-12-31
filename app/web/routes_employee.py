"""HTML: panel pracownika.

US-02: strona startowa pracownika chroniona rolą (klient dostaje 403).
US-08: flota – lista i dodawanie samochodów. US-09: edycja samochodu.
Usuwanie aut (US-10) oraz lista rezerwacji (US-11) dochodzą w kolejnych kartach.
"""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.deps import get_db
from app.domain.errors import DomainError, NotFound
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
    return render(request, "admin/car_form.html", user=user, form={}, errors={}, car=None)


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
            car=None,
        )
    flash(request, f"Dodano samochód {car.display_name}.")
    return RedirectResponse("/admin/cars", status_code=303)


@router.get("/cars/{car_id}/edit")
def car_edit_form(
    request: Request, car_id: int, user: User = Depends(employee), db: Session = Depends(get_db)
):
    car = CarService(db).get(car_id)
    form = {name: getattr(car, name) for name in CarInput.model_fields}
    return render(request, "admin/car_form.html", user=user, form=form, errors={}, car=car)


@router.post("/cars/{car_id}/edit")
async def car_update(
    request: Request, car_id: int, user: User = Depends(employee), db: Session = Depends(get_db)
):
    form = await read_form(request)
    service = CarService(db)
    try:
        car = service.update(car_id, parse(CarInput, form))
    except DomainError as exc:
        if isinstance(exc, NotFound):
            raise
        db.rollback()
        return render(
            request,
            "admin/car_form.html",
            exc.status_code,
            user=user,
            form=form,
            errors=exc.field_errors,
            error=exc.message,
            car=service.get(car_id),
        )
    flash(request, f"Zapisano zmiany: {car.display_name}.")
    return RedirectResponse("/admin/cars", status_code=303)


# ----- rezerwacje -----


@router.get("/reservations")
def reservations(request: Request, user: User = Depends(employee)):
    return render(request, "admin/reservations.html", user=user)
