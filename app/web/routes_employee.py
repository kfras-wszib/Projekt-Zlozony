"""HTML: panel pracownika.

US-02: na razie tylko strona startowa pracownika chroniona rolą (klient dostaje 403).
Lista rezerwacji (US-11) i zarządzanie flotą (US-08–US-10) dochodzą w kolejnych sprintach.
"""

from fastapi import APIRouter, Depends, Request

from app.models import User
from app.web.common import employee, render

router = APIRouter(prefix="/admin")


@router.get("/reservations")
def reservations(request: Request, user: User = Depends(employee)):
    return render(request, "admin/reservations.html", user=user)
