"""Konfiguracja aplikacji – wyłącznie ze zmiennych środowiskowych (brak sekretów w kodzie, W10)."""

import os
import secrets
from dataclasses import dataclass, field


def _bool(name: str, default: bool) -> bool:
    return os.getenv(name, str(default)).strip().lower() in {"1", "true", "yes", "tak"}


@dataclass
class Settings:
    database_url: str = field(
        default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./autorent.db")
    )
    # Brak SECRET_KEY w środowisku => losowy klucz (sesje unieważnią się po restarcie).
    secret_key: str = field(
        default_factory=lambda: os.getenv("SECRET_KEY") or secrets.token_urlsafe(32)
    )
    session_https_only: bool = field(default_factory=lambda: _bool("SESSION_HTTPS_ONLY", False))
    seed_demo_data: bool = field(default_factory=lambda: _bool("SEED_DEMO_DATA", True))
    demo_customer_password: str | None = field(
        default_factory=lambda: os.getenv("DEMO_CUSTOMER_PASSWORD")
    )
    demo_employee_password: str | None = field(
        default_factory=lambda: os.getenv("DEMO_EMPLOYEE_PASSWORD")
    )
