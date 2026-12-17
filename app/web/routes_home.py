"""HTML: strona startowa.

Tymczasowa strona powitalna – po wdrożeniu oferty (US-03) adres "/" będzie przekierowywał do /cars.
"""

from fastapi import APIRouter, Depends, Request

from app.models import User
from app.web.common import optional_user, render

router = APIRouter()


@router.get("/")
def home(request: Request, user: User | None = Depends(optional_user)):
    return render(request, "home.html", user=user)
