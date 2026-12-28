"""Logika biznesowa oferty: przeglądanie aut z filtrami (US-03)."""

from sqlalchemy.orm import Session

from app.models import Car
from app.repositories.cars import CarFilters, CarRepository
from app.schemas import CarFilterInput


class CarService:
    def __init__(self, session: Session) -> None:
        self.cars = CarRepository(session)

    def offer(self, data: CarFilterInput) -> list[Car]:
        """Zwraca auta widoczne w ofercie – tylko dostępne i zgodne z filtrami."""
        filters = CarFilters(
            category=data.category,
            transmission=data.transmission,
            max_price=data.max_price,
        )
        return self.cars.search_available(filters)
