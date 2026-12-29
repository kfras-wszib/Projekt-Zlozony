"""Punkt wejścia aplikacji – składanie warstw (composition root).

T-05: przy starcie tworzone są tabele (User, Car, Reservation) i, jeśli włączono
SEED_DEMO_DATA, dane demonstracyjne.
US-01: sesja (ciasteczko podpisane SECRET_KEY), pliki statyczne, strona startowa, rejestracja.
US-02: logowanie, wylogowanie, panel pracownika chroniony rolą.
US-05: strona samochodu z formularzem rezerwacji.
Kolejne warstwy dochodzą w następnych zadaniach.
"""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.config import Settings
from app.database import init_db, make_engine, make_session_factory
from app.deps import LoginRequired
from app.domain.errors import DomainError
from app.web import routes_auth, routes_customer, routes_employee, routes_home
from app.web.common import render


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    engine = make_engine(settings.database_url)
    session_factory = make_session_factory(engine)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        init_db(engine)
        if settings.seed_demo_data:
            from app.seed import seed

            with session_factory() as session:
                seed(session, settings)
        yield
        engine.dispose()

    app = FastAPI(
        title="Wypożyczalnia Samochodów",
        version="0.0.1",
        description="System rezerwacji samochodów dla małej wypożyczalni.",
        lifespan=lifespan,
    )
    app.state.settings = settings
    app.state.engine = engine
    app.state.session_factory = session_factory

    app.add_middleware(
        SessionMiddleware,
        secret_key=settings.secret_key,
        session_cookie="autorent_session",
        max_age=8 * 60 * 60,
        same_site="lax",
        https_only=settings.session_https_only,
    )
    app.mount(
        "/static", StaticFiles(directory=Path(__file__).parent / "web" / "static"), name="static"
    )

    app.include_router(routes_home.router, include_in_schema=False)
    app.include_router(routes_auth.router, include_in_schema=False)
    app.include_router(routes_customer.router, include_in_schema=False)
    app.include_router(routes_employee.router, include_in_schema=False)

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    # Błędy domenowe (np. wygasły token CSRF -> 403) jako strona błędu po polsku.
    @app.exception_handler(DomainError)
    async def domain_error(request: Request, exc: DomainError):
        return render(
            request,
            "error.html",
            exc.status_code,
            code=exc.status_code,
            message=exc.message,
        )

    # Strona wymagająca zalogowania otwarta bez sesji -> logowanie z powrotem na tę stronę.
    @app.exception_handler(LoginRequired)
    async def login_required(request: Request, exc: LoginRequired):
        return RedirectResponse(f"/login?next={request.url.path}", status_code=303)

    return app


app = create_app()
