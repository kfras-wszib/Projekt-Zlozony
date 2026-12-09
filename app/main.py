"""Punkt wejścia aplikacji – składanie warstw (composition root).

Na etapie T-02 aplikacja ma tylko endpoint /health; kolejne warstwy dochodzą w następnych zadaniach.
"""

from fastapi import FastAPI

from app.config import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    app = FastAPI(
        title="Wypożyczalnia Samochodów",
        version="0.0.1",
        description="System rezerwacji samochodów dla małej wypożyczalni.",
    )
    app.state.settings = settings

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
