"""Punkt wejścia aplikacji – składanie warstw (composition root).

T-05: przy starcie tworzone są tabele (User, Car, Reservation) i, jeśli włączono
SEED_DEMO_DATA, dane demonstracyjne. Kolejne warstwy dochodzą w następnych zadaniach.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import Settings
from app.database import init_db, make_engine, make_session_factory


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

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
