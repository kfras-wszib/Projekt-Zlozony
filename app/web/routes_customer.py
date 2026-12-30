"""HTML: strona samochodu i złożenie rezerwacji (US-05), moje rezerwacje (US-06)."""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.deps import get_db
from app.domain.errors import DomainError
from app.models import User
from app.schemas import ReservationInput, parse
from app.services.car_service import CarService
from app.services.reservation_service import ReservationService
from app.web.common import customer, flash, optional_user, read_form, render

router = APIRouter()


@router.get("/cars/{car_id}")
def car_detail(
    request: Request,
    car_id: int,
    user: User | None = Depends(optional_user),
    db: Session = Depends(get_db),
):
    car = CarService(db).get_offered(car_id)
    form = {k: v for k, v in request.query_params.items() if k in {"start_date", "end_date"}}
    return render(request, "car_detail.html", user=user, car=car, form=form, errors={})


@router.post("/cars/{car_id}/reserve")
async def reserve(
    request: Request,
    car_id: int,
    user: User = Depends(customer),
    db: Session = Depends(get_db),
):
    form = await read_form(request)
    service = ReservationService(db)
    try:
        data = parse(ReservationInput, {**form, "car_id": car_id})
        reservation = service.create(user, data)
    except DomainError as exc:
        db.rollback()
        car = CarService(db).get_offered(car_id)
        return render(
            request,
            "car_detail.html",
            exc.status_code,
            user=user,
            car=car,
            form=form,
            errors=exc.field_errors,
            error=exc.message,
        )
    flash(
        request,
        f"Rezerwacja nr {reservation.id} została złożona i czeka na potwierdzenie. "
        f"Koszt: {reservation.total_price} zł.",
    )
    return RedirectResponse("/reservations/my", status_code=303)


@router.get("/reservations/my")
def my_reservations(
    request: Request, user: User = Depends(customer), db: Session = Depends(get_db)
):
    reservations = ReservationService(db).list_for_user(user)
    return render(request, "my_reservations.html", user=user, reservations=reservations)
