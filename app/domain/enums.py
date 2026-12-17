"""Typy wyliczeniowe domeny wraz z polskimi etykietami do wyświetlania w UI."""

from enum import StrEnum


class Role(StrEnum):
    CUSTOMER = "CUSTOMER"
    EMPLOYEE = "EMPLOYEE"


class CarCategory(StrEnum):
    ECONOMY = "ECONOMY"
    COMPACT = "COMPACT"
    SUV = "SUV"
    VAN = "VAN"
    PREMIUM = "PREMIUM"


class Transmission(StrEnum):
    MANUAL = "MANUAL"
    AUTOMATIC = "AUTOMATIC"


class FuelType(StrEnum):
    PETROL = "PETROL"
    DIESEL = "DIESEL"
    HYBRID = "HYBRID"
    ELECTRIC = "ELECTRIC"


class CarStatus(StrEnum):
    AVAILABLE = "AVAILABLE"  # w ofercie
    IN_SERVICE = "IN_SERVICE"  # czasowo wyłączony (serwis)
    RETIRED = "RETIRED"  # wycofany z floty


class ReservationStatus(StrEnum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"
    PICKED_UP = "PICKED_UP"
    COMPLETED = "COMPLETED"


LABELS: dict[str, str] = {
    Role.CUSTOMER: "Klient",
    Role.EMPLOYEE: "Pracownik",
    CarCategory.ECONOMY: "Ekonomiczny",
    CarCategory.COMPACT: "Kompakt",
    CarCategory.SUV: "SUV",
    CarCategory.VAN: "Van / bus",
    CarCategory.PREMIUM: "Premium",
    Transmission.MANUAL: "Manualna",
    Transmission.AUTOMATIC: "Automatyczna",
    FuelType.PETROL: "Benzyna",
    FuelType.DIESEL: "Diesel",
    FuelType.HYBRID: "Hybryda",
    FuelType.ELECTRIC: "Elektryczny",
    CarStatus.AVAILABLE: "Dostępny",
    CarStatus.IN_SERVICE: "W serwisie",
    CarStatus.RETIRED: "Wycofany",
    ReservationStatus.PENDING: "Oczekuje na potwierdzenie",
    ReservationStatus.CONFIRMED: "Potwierdzona",
    ReservationStatus.REJECTED: "Odrzucona",
    ReservationStatus.CANCELLED: "Anulowana",
    ReservationStatus.PICKED_UP: "Wydana (w trakcie najmu)",
    ReservationStatus.COMPLETED: "Zakończona",
}


def label(value: object) -> str:
    return LABELS.get(str(value), str(value))
