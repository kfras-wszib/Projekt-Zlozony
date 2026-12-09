from app.config import Settings


def test_settings_read_from_environment(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///./test.db")
    monkeypatch.setenv("SECRET_KEY", "klucz-testowy")
    monkeypatch.setenv("SEED_DEMO_DATA", "false")
    settings = Settings()
    assert settings.database_url == "sqlite:///./test.db"
    assert settings.secret_key == "klucz-testowy"
    assert settings.seed_demo_data is False


def test_secret_key_is_random_when_missing(monkeypatch):
    monkeypatch.delenv("SECRET_KEY", raising=False)
    assert Settings().secret_key != Settings().secret_key
