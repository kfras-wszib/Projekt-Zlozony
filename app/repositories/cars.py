"""Dostęp do danych floty (tabela cars)."""

from dataclasses import dataclass
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domain.enums import CarCategory, CarStatus, Transmission
from app.models import Car


@dataclass(frozen=True)
class CarFilters:
    """Kryteria wyszukiwania w ofercie (US-03). Puste pole = bez ograniczenia."""

    category: CarCategory | None = None
    transmission: Transmission | None = None
    max_price: Decimal | None = None


class CarRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get(self, car_id: int) -> Car | None:
        return self.session.get(Car, car_id)

    def search_available(self, filters: CarFilters) -> list[Car]:
        """Auta ze statusem „Dostępny” spełniające wszystkie podane kryteria."""
        query = select(Car).where(Car.status == CarStatus.AVAILABLE)
        if filters.category is not None:
            query = query.where(Car.category == filters.category)
        if filters.transmission is not None:
            query = query.where(Car.transmission == filters.transmission)
        if filters.max_price is not None:
            query = query.where(Car.daily_price <= filters.max_price)
        query = query.order_by(Car.daily_price, Car.brand, Car.model)
        return list(self.session.scalars(query))
