"""Logika biznesowa kont użytkowników: rejestracja (US-01)."""

from sqlalchemy.orm import Session

from app.domain.enums import Role
from app.domain.errors import Conflict
from app.models import User
from app.repositories.users import UserRepository
from app.schemas import RegisterInput
from app.security import hash_password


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
