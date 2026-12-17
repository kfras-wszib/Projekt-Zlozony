"""Testy jednostkowe rejestracji (US-01) na bazie SQLite w pamięci."""

import pytest

from app.domain.enums import Role
from app.domain.errors import Conflict
from app.repositories.users import UserRepository
from app.schemas import RegisterInput
from app.security import verify_password
from app.services.auth_service import AuthService
from tests.conftest import PASSWORD


def _register(session, email: str = "jan@example.com"):
    return AuthService(session).register(
        RegisterInput(email=email, password=PASSWORD, full_name="Jan Testowy", phone="600100200")
    )


def test_register_hashes_password_and_sets_customer_role(session):
    user = _register(session)
    assert user.id is not None
    assert user.role == Role.CUSTOMER
    assert user.password_hash != PASSWORD
    assert user.password_hash.startswith("$2b$")
    assert verify_password(PASSWORD, user.password_hash)


def test_register_saves_user_in_database(session):
    _register(session, email="Ewa@Example.com")
    saved = UserRepository(session).get_by_email("ewa@example.com")
    assert saved is not None
    assert saved.email == "ewa@example.com"


def test_register_duplicate_email_conflict(session):
    _register(session)
    with pytest.raises(Conflict) as exc:
        _register(session, email="JAN@example.com")
    assert exc.value.field_errors["email"] == "Ten adres e-mail jest już zarejestrowany."
