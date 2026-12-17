"""Encje bazy danych (W2): User 1─* Reservation *─1 Car."""

from datetime import UTC, date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, Enum, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.domain.enums import (
    CarCategory,
    CarStatus,
    FuelType,
    ReservationStatus,
    Role,
    Transmission,
)


def utcnow() -> datetime:
    return datetime.now(UTC).replace(tzinfo=None)


def _enum(cls: type) -> Enum:
    return Enum(cls, native_enum=False, length=20, validate_strings=True)


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str] = mapped_column(String(120))
    phone: Mapped[str] = mapped_column(String(20))
    role: Mapped[Role] = mapped_column(_enum(Role), default=Role.CUSTOMER)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)

    reservations: Mapped[list["Reservation"]] = relationship(back_populates="user")


class Car(Base):
    __tablename__ = "cars"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    brand: Mapped[str] = mapped_column(String(50))
    model: Mapped[str] = mapped_column(String(50))
    year: Mapped[int] = mapped_column(Integer)
    registration_number: Mapped[str] = mapped_column(String(10), unique=True, index=True)
    category: Mapped[CarCategory] = mapped_column(_enum(CarCategory), index=True)
    transmission: Mapped[Transmission] = mapped_column(_enum(Transmission))
    fuel_type: Mapped[FuelType] = mapped_column(_enum(FuelType))
    seats: Mapped[int] = mapped_column(Integer)
    daily_price: Mapped[Decimal] = mapped_column(Numeric(10, 2), index=True)
    status: Mapped[CarStatus] = mapped_column(
        _enum(CarStatus), default=CarStatus.AVAILABLE, index=True
    )
    description: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)

    reservations: Mapped[list["Reservation"]] = relationship(back_populates="car")

    @property
    def display_name(self) -> str:
        return f"{self.brand} {self.model} ({self.year})"


class Reservation(Base):
    __tablename__ = "reservations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    car_id: Mapped[int] = mapped_column(ForeignKey("cars.id"), index=True)
    start_date: Mapped[date] = mapped_column(Date)
    end_date: Mapped[date] = mapped_column(Date)
    total_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    late_fee: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0"))
    status: Mapped[ReservationStatus] = mapped_column(
        _enum(ReservationStatus), default=ReservationStatus.PENDING, index=True
    )
    notes: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    picked_up_at: Mapped[date | None] = mapped_column(Date, nullable=True)
    returned_at: Mapped[date | None] = mapped_column(Date, nullable=True)

    user: Mapped[User] = relationship(back_populates="reservations")
    car: Mapped[Car] = relationship(back_populates="reservations")

    @property
    def amount_due(self) -> Decimal:
        return Decimal(self.total_price) + Decimal(self.late_fee or 0)
