"""Logika biznesowa floty: odczyt samochodu z oferty (na potrzeby US-05)."""

from sqlalchemy.orm import Session

from app.domain.enums import CarStatus
from app.domain.errors import NotFound
from app.models import Car
from app.repositories.cars import CarRepository


class CarService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.cars = CarRepository(session)

    def get(self, car_id: int) -> Car:
        car = self.cars.get(car_id)
        if not car:
            raise NotFound("Nie znaleziono samochodu.")
        return car

    def get_offered(self, car_id: int) -> Car:
        car = self.get(car_id)
        if car.status != CarStatus.AVAILABLE:
            raise NotFound("Ten samochód nie jest obecnie w ofercie.")
        return car
