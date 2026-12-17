import pytest

from app.domain.errors import ValidationFailed
from app.schemas import RegisterInput, parse
from app.security import hash_password, verify_password


def test_password_is_hashed_with_bcrypt():
    hashed = hash_password("Sekret123")
    assert hashed != "Sekret123"
    assert hashed.startswith("$2b$12$")
    assert verify_password("Sekret123", hashed)
    assert not verify_password("zle-haslo1", hashed)


def test_verify_password_handles_garbage_hash():
    assert not verify_password("cokolwiek", "to-nie-jest-hash")


def _register(**over):
    data = {
        "email": "a@b.pl",
        "password": "Haslo1234",
        "full_name": "Jan Kowalski",
        "phone": "+48 600 100 200",
    }
    data.update(over)
    return parse(RegisterInput, data)


def test_register_input_valid_and_email_lowercased():
    assert _register(email="Jan@Example.PL").email == "jan@example.pl"


@pytest.mark.parametrize(
    ("field", "value", "fragment"),
    [
        ("email", "zly-email", "e-mail"),
        ("password", "krotkie", "min. 8"),
        ("password", "samelitery", "cyfrę"),
        ("password", "12345678", "literę"),
        ("phone", "abc", "telefonu"),
        ("full_name", "Al", "min. 3"),
    ],
)
def test_register_input_polish_error_messages(field, value, fragment):
    with pytest.raises(ValidationFailed) as exc:
        _register(**{field: value})
    assert fragment in exc.value.field_errors[field]


def test_missing_field_message():
    with pytest.raises(ValidationFailed) as exc:
        parse(RegisterInput, {"email": "a@b.pl", "password": "Haslo1234", "phone": "600100200"})
    assert exc.value.field_errors["full_name"] == "To pole jest wymagane."
