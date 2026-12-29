from sqlalchemy.orm import Session

from app.models import Car


class CarRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get(self, car_id: int) -> Car | None:
        return self.session.get(Car, car_id)

    def get_for_update(self, car_id: int) -> Car | None:
        """Blokuje wiersz auta do końca transakcji (PostgreSQL) – brak podwójnych rezerwacji."""
        return self.session.get(Car, car_id, with_for_update=True)
