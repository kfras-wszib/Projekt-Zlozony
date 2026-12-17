"""Dane demonstracyjne: konta testowe i przykładowa flota (tylko przy pustej bazie)."""

import logging
from datetime import date, timedelta
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.config import Settings
from app.domain import pricing
from app.domain.enums import (
    CarCategory,
    FuelType,
    ReservationStatus,
    Role,
    Transmission,
)
from app.models import Car, Reservation, User
from app.security import hash_password

log = logging.getLogger("autorent.seed")

DEMO_CUSTOMER_EMAIL = "klient@autorent.pl"
DEMO_EMPLOYEE_EMAIL = "pracownik@autorent.pl"

CARS = [
    (
        "Toyota",
        "Yaris",
        2022,
        "KR1A234",
        CarCategory.ECONOMY,
        Transmission.MANUAL,
        FuelType.PETROL,
        5,
        "129.00",
        "Ekonomiczne auto miejskie, idealne do miasta.",
    ),
    (
        "Skoda",
        "Octavia",
        2021,
        "KR2B345",
        CarCategory.COMPACT,
        Transmission.MANUAL,
        FuelType.DIESEL,
        5,
        "169.00",
        "Duży bagażnik, niskie spalanie w trasie.",
    ),
    (
        "Kia",
        "Ceed",
        2023,
        "KR3C456",
        CarCategory.COMPACT,
        Transmission.AUTOMATIC,
        FuelType.HYBRID,
        5,
        "189.00",
        "Hybryda z automatyczną skrzynią biegów.",
    ),
    (
        "Toyota",
        "RAV4",
        2023,
        "KR4D567",
        CarCategory.SUV,
        Transmission.AUTOMATIC,
        FuelType.HYBRID,
        5,
        "259.00",
        "SUV z napędem 4x4, dobry na wyjazdy w góry.",
    ),
    (
        "Volkswagen",
        "Transporter",
        2020,
        "KR5E678",
        CarCategory.VAN,
        Transmission.MANUAL,
        FuelType.DIESEL,
        9,
        "299.00",
        "9 miejsc – dla grup i drużyn sportowych.",
    ),
    (
        "BMW",
        "Seria 5",
        2022,
        "KR6F789",
        CarCategory.PREMIUM,
        Transmission.AUTOMATIC,
        FuelType.DIESEL,
        5,
        "449.00",
        "Komfortowa limuzyna na ważne wyjazdy.",
    ),
    (
        "Fiat",
        "500e",
        2023,
        "KR7G890",
        CarCategory.ECONOMY,
        Transmission.AUTOMATIC,
        FuelType.ELECTRIC,
        4,
        "149.00",
        "Elektryczny maluch, zasięg ok. 300 km.",
    ),
    (
        "Dacia",
        "Duster",
        2021,
        "KR8H901",
        CarCategory.SUV,
        Transmission.MANUAL,
        FuelType.PETROL,
        5,
        "179.00",
        "Tani i wytrzymały SUV.",
    ),
]


def seed(session: Session, settings: Settings) -> None:
    if session.scalar(select(User.id).limit(1)) is not None:
        return  # baza już zainicjalizowana – nic nie nadpisujemy

    if not (settings.demo_customer_password and settings.demo_employee_password):
        log.warning("Brak DEMO_*_PASSWORD – pomijam tworzenie kont testowych.")
        return

    customer = User(
        email=DEMO_CUSTOMER_EMAIL,
        password_hash=hash_password(settings.demo_customer_password),
        full_name="Jan Kowalski",
        phone="+48 600 100 200",
        role=Role.CUSTOMER,
    )
    employee = User(
        email=DEMO_EMPLOYEE_EMAIL,
        password_hash=hash_password(settings.demo_employee_password),
        full_name="Anna Nowak",
        phone="+48 600 300 400",
        role=Role.EMPLOYEE,
    )
    session.add_all([customer, employee])

    cars = [
        Car(
            brand=b,
            model=m,
            year=y,
            registration_number=r,
            category=c,
            transmission=t,
            fuel_type=f,
            seats=s,
            daily_price=Decimal(p),
            description=d,
        )
        for b, m, y, r, c, t, f, s, p, d in CARS
    ]
    session.add_all(cars)
    session.flush()

    today = date.today()

    def reservation(car: Car, start: date, days: int, status: ReservationStatus) -> Reservation:
        end = start + timedelta(days=days)
        return Reservation(
            user_id=customer.id,
            car_id=car.id,
            start_date=start,
            end_date=end,
            total_price=pricing.calculate_price(car.daily_price, start, end),
            status=status,
        )

    done = reservation(cars[1], today - timedelta(days=20), 5, ReservationStatus.COMPLETED)
    done.picked_up_at, done.returned_at = done.start_date, done.end_date
    session.add_all(
        [
            done,
            reservation(cars[0], today, 3, ReservationStatus.CONFIRMED),
            reservation(cars[3], today + timedelta(days=5), 7, ReservationStatus.PENDING),
        ]
    )
    session.commit()
    log.info("Utworzono dane demonstracyjne.")
