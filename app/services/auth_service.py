"""Logika biznesowa kont użytkowników: rejestracja (US-01), logowanie (US-02)."""

from sqlalchemy.orm import Session

from app.domain.enums import Role
from app.domain.errors import AuthenticationFailed, Conflict
from app.models import User
from app.repositories.users import UserRepository
from app.schemas import LoginInput, RegisterInput
from app.security import hash_password, verify_password

# Hash użyty do porównania, gdy konto nie istnieje – wyrównuje czas odpowiedzi
# i utrudnia sprawdzanie, które adresy e-mail są zarejestrowane.
_DUMMY_HASH = hash_password("konto-nie-istnieje")


class AuthService:
    def __init__(self, session: Session) -> None:
        self.session = session
        self.users = UserRepository(session)

    def register(self, data: RegisterInput, role: Role = Role.CUSTOMER) -> User:
        if self.users.get_by_email(data.email):
            raise Conflict(
                "Konto z tym adresem e-mail już istnieje.",
                {"email": "Ten adres e-mail jest już zarejestrowany."},
            )
        user = User(
            email=data.email.lower(),
            password_hash=hash_password(data.password),
            full_name=data.full_name,
            phone=data.phone,
            role=role,
        )
        self.users.add(user)
        self.session.commit()
        return user

    def authenticate(self, data: LoginInput) -> User:
        """Zwraca użytkownika albo zgłasza jeden wspólny błąd (bez wskazania błędnego pola)."""
        user = self.users.get_by_email(data.email.strip())
        hashed = user.password_hash if user else _DUMMY_HASH
        if not verify_password(data.password, hashed) or user is None:
            raise AuthenticationFailed("Nieprawidłowy e-mail lub hasło.")
        return user
