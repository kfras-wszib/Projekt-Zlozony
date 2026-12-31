"""Logika biznesowa floty: oferta z filtrami (US-03), dodawanie aut i lista floty (US-08)."""

from sqlalchemy.orm import Session

from app.domain.enums import CarStatus
from app.domain.errors import Conflict
from app.models import Car
from app.repositories.cars import CarFilters, CarRepository
from app.schemas import CarFilterInput, CarInput


class CarService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.cars = CarRepository(session)

    def offer(self, data: CarFilterInput) -> list[Car]:
        """Zwraca auta widoczne w ofercie – tylko dostępne i zgodne z filtrami."""
        filters = CarFilters(
            category=data.category,
            transmission=data.transmission,
            max_price=data.max_price,
        )
        return self.cars.search_available(filters)

    def list_fleet(self) -> list[Car]:
        """Cała flota (widok pracownika), niezależnie od statusu."""
        return self.cars.list_all()

    def _ensure_unique_registration(self, registration: str) -> None:
        if self.cars.get_by_registration(registration):
            raise Conflict(
                "Samochód o tym numerze rejestracyjnym już istnieje.",
                {"registration_number": "Ten numer rejestracyjny jest już w bazie."},
            )

    def create(self, data: CarInput) -> Car:
        """Dodaje auto do floty; nowe auto ma status „Dostępny” (jest w ofercie)."""
        self._ensure_unique_registration(data.registration_number)
        car = Car(**data.model_dump(), status=CarStatus.AVAILABLE)
        self.cars.add(car)
        self.session.commit()
        return car
