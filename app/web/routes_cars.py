"""HTML: oferta samochodów z filtrami (US-03)."""

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.deps import get_db
from app.domain.errors import DomainError
from app.models import User
from app.schemas import CarFilterInput, parse
from app.services.car_service import CarService
from app.web.common import optional_user, render

router = APIRouter()

FILTER_FIELDS = ("category", "transmission", "max_price")


@router.get("/cars")
def car_offer(
    request: Request,
    db: Session = Depends(get_db),
    user: User | None = Depends(optional_user),
):
    form = {k: request.query_params.get(k, "") for k in FILTER_FIELDS}
    try:
        cars = CarService(db).offer(parse(CarFilterInput, form))
    except DomainError as exc:
        return render(
            request, "cars/list.html", 422, user=user, form=form, errors=exc.field_errors, cars=[]
        )
    return render(request, "cars/list.html", user=user, form=form, errors={}, cars=cars)
