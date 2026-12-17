"""Testy integracyjne logowania, wylogowania i ról (US-02): HTTP -> serwis -> baza."""

from app.domain.enums import Role
from app.schemas import RegisterInput
from app.services.auth_service import AuthService
from tests.conftest import PASSWORD, csrf


def _user(db, email: str = "jan@example.com", role: Role = Role.CUSTOMER) -> None:
    AuthService(db).register(
        RegisterInput(email=email, password=PASSWORD, full_name="Jan Testowy", phone="600100200"),
        role=role,
    )


def _login(client, email: str, password: str = PASSWORD, next_url: str = "/"):
    return client.post(
        "/login",
        data={
            "csrf_token": csrf(client, "/login"),
            "email": email,
            "password": password,
            "next": next_url,
        },
    )


def test_login_page_shows_form(client):
    r = client.get("/login")
    assert r.status_code == 200
    assert "Logowanie" in r.text
    assert 'name="csrf_token"' in r.text


def test_customer_login_redirects_to_customer_home(client, db):
    _user(db)
    r = _login(client, "jan@example.com")
    assert r.url.path == "/"
    assert "Zalogowano jako Jan Testowy." in r.text
    assert "Jesteś zalogowany jako" in r.text


def test_employee_login_redirects_to_reservations(client, db):
    _user(db, "prac@example.com", Role.EMPLOYEE)
    r = _login(client, "prac@example.com")
    assert r.status_code == 200
    assert r.url.path == "/admin/reservations"
    assert "Rezerwacje" in r.text


def test_login_wrong_password_shows_generic_message(client, db):
    _user(db)
    r = _login(client, "jan@example.com", password="zle-haslo1")
    assert r.status_code == 401
    assert "Nieprawidłowy e-mail lub hasło." in r.text
    assert 'aria-invalid="true"' not in r.text  # żadne pole nie jest wskazane jako błędne
    assert 'value="jan@example.com"' in r.text  # e-mail zostaje, hasło nie


def test_login_unknown_email_shows_same_message(client):
    r = _login(client, "nikt@example.com")
    assert r.status_code == 401
    assert "Nieprawidłowy e-mail lub hasło." in r.text


def test_customer_gets_403_in_employee_panel(client, db):
    _user(db)
    _login(client, "jan@example.com")
    r = client.get("/admin/reservations")
    assert r.status_code == 403
    assert "Brak dostępu" in r.text


def test_anonymous_redirected_to_login_and_back(client, db):
    r = client.get("/admin/reservations", follow_redirects=False)
    assert r.status_code == 303
    assert r.headers["location"] == "/login?next=/admin/reservations"

    _user(db, "prac@example.com", Role.EMPLOYEE)
    r = _login(client, "prac@example.com", next_url="/admin/reservations")
    assert r.url.path == "/admin/reservations"


def test_login_ignores_external_next_url(client, db):
    _user(db)
    r = _login(client, "jan@example.com", next_url="//zly-serwis.example")
    assert r.url.path == "/"


def test_logout_clears_session(client, db):
    _user(db, "prac@example.com", Role.EMPLOYEE)
    _login(client, "prac@example.com")
    r = client.post("/logout", data={"csrf_token": csrf(client, "/admin/reservations")})
    assert r.url.path == "/login"
    assert "Wylogowano." in r.text
    r = client.get("/admin/reservations", follow_redirects=False)
    assert r.status_code == 303  # sesja usunięta – panel znów wymaga logowania


def test_login_without_csrf_token_is_rejected(client, db):
    _user(db)
    r = client.post("/login", data={"email": "jan@example.com", "password": PASSWORD})
    assert r.status_code == 403
