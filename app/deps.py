"""Zależności współdzielone przez warstwę prezentacji (HTML i REST API)."""

from collections.abc import Iterator

from fastapi import Request
from sqlalchemy.orm import Session

from app.domain.enums import Role
from app.domain.errors import Forbidden
from app.models import User
from app.repositories.users import UserRepository

SESSION_USER_KEY = "user_id"


class LoginRequired(Exception):
    """Brak zalogowanego użytkownika (HTML -> przekierowanie, API -> 401)."""


def get_db(request: Request) -> Iterator[Session]:
    session: Session = request.app.state.session_factory()
    try:
        yield session
    finally:
        session.close()


def current_user_or_none(request: Request, db: Session) -> User | None:
    user_id = request.session.get(SESSION_USER_KEY)
    if user_id is None:
        return None
    user = UserRepository(db).get(int(user_id))
    if user is None:
        request.session.clear()
    return user


def require_role(user: User | None, role: Role | None = None) -> User:
    if user is None:
        raise LoginRequired()
    if role is not None and user.role != role:
        raise Forbidden("Brak uprawnień do tej operacji.")
    return user


def login_session(request: Request, user: User) -> None:
    request.session.clear()  # nowa sesja po zalogowaniu (ochrona przed session fixation)
    request.session[SESSION_USER_KEY] = user.id


def logout_session(request: Request) -> None:
    request.session.clear()
