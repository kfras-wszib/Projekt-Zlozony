"""Testy integracyjne formularza rejestracji (US-01): HTTP -> serwis -> baza."""

from app.domain.enums import Role
from app.repositories.users import UserRepository
from tests.conftest import PASSWORD, csrf


def _form(token: str, **over) -> dict[str, str]:
    data = {
        "csrf_token": token,
        "full_name": "Ewa Nowa",
        "email": "ewa@example.com",
        "phone": "600111222",
        "password": PASSWORD,
        "password_confirm": PASSWORD,
    }
    data.update(over)
    return data


def test_register_page_shows_form(client):
    r = client.get("/register")
    assert r.status_code == 200
    assert "Załóż konto klienta" in r.text
    assert 'name="csrf_token"' in r.text


def test_register_creates_customer_and_logs_in(client, db):
    r = client.post("/register", data=_form(csrf(client)))
    assert r.status_code == 200
    assert r.url.path == "/"
    assert "Konto zostało utworzone." in r.text
    assert "Jesteś zalogowany jako" in r.text
    assert "Wyloguj" in r.text

    user = UserRepository(db).get_by_email("ewa@example.com")
    assert user is not None
    assert user.role == Role.CUSTOMER
    assert user.password_hash.startswith("$2b$")


def test_register_duplicate_email_shows_message(client):
    client.post("/register", data=_form(csrf(client)))
    client.cookies.clear()  # nowa sesja – jak inny gość
    r = client.post("/register", data=_form(csrf(client), email="EWA@example.com"))
    assert r.status_code == 422
    assert "Ten adres e-mail jest już zarejestrowany." in r.text


def test_register_form_shows_field_errors_and_keeps_data(client):
    r = client.post(
        "/register",
        data=_form(
            csrf(client),
            full_name="Jo",
            email="zly",
            phone="1",
            password="abc",
            password_confirm="xyz",
        ),
    )
    assert r.status_code == 422
    for msg in ["min. 3 znaków", "Podaj poprawny adres e-mail.", "numer telefonu", "min. 8"]:
        assert msg in r.text
    assert 'aria-invalid="true"' in r.text
    assert 'value="Jo"' in r.text  # wpisane dane zostają w formularzu
    assert 'value="abc"' not in r.text  # ...poza hasłem


def test_register_password_mismatch(client):
    r = client.post("/register", data=_form(csrf(client), password_confirm="Inne12345"))
    assert r.status_code == 422
    assert "Hasła się różnią." in r.text


def test_register_without_csrf_token_is_rejected(client, db):
    data = _form("")
    del data["csrf_token"]
    r = client.post("/register", data=data)
    assert r.status_code == 403
    assert UserRepository(db).get_by_email("ewa@example.com") is None
