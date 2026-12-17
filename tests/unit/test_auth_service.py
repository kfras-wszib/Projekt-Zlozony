"""Testy jednostkowe kont użytkowników (US-01, US-02) na bazie SQLite w pamięci."""

import pytest

from app.domain.enums import Role
from app.domain.errors import AuthenticationFailed, Conflict
from app.repositories.users import UserRepository
from app.schemas import LoginInput, RegisterInput
from app.security import verify_password
from app.services.auth_service import AuthService
from tests.conftest import PASSWORD


def _register(session, email: str = "jan@example.com"):
    return AuthService(session).register(
        RegisterInput(email=email, password=PASSWORD, full_name="Jan Testowy", phone="600100200")
    )


# ---------- US-01 rejestracja ----------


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


# ---------- US-02 logowanie ----------


def test_authenticate_ok_case_insensitive_email(session):
    user = _register(session)
    auth = AuthService(session)
    assert auth.authenticate(LoginInput(email=" JAN@example.com ", password=PASSWORD)) == user


@pytest.mark.parametrize(
    ("email", "password"),
    [
        ("jan@example.com", "zle-haslo1"),  # złe hasło
        ("nikt@example.com", PASSWORD),  # nieistniejące konto
    ],
)
def test_authenticate_fails_with_one_generic_message(session, email, password):
    _register(session)
    with pytest.raises(AuthenticationFailed) as exc:
        AuthService(session).authenticate(LoginInput(email=email, password=password))
    assert exc.value.message == "Nieprawidłowy e-mail lub hasło."
    assert exc.value.field_errors == {}  # bez wskazania, które pole jest błędne
