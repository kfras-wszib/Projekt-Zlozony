# Wypożyczalnia Samochodów

System rezerwacji samochodów dla małej wypożyczalni. Projekt zaliczeniowy „Projekt złożony”,
prowadzony w Scrumie z priorytetyzacją MoSCoW.

## Skład zespołu i role Scrum

|Rola|Osoba|
|-|-|
|Product Owner|Kamil Druzgała|
|Scrum Master|Karol Adamski|
|Developers|Szymon Kijanka, Maciej Drechny, Jakub Czapik (PO i SM również programują)|
|Klient / interesariusz (rola symulowana)|Konrad Frąś|

Zmiany ról zapisujemy w dokumentacji Scrum (`docs/scrum/`).

## Status

Sprint 0 – szkielet aplikacji (warstwy, konfiguracja ze zmiennych środowiskowych, `GET /health`).
Funkcje biznesowe dochodzą w kolejnych zadaniach i sprintach.

## Uruchomienie lokalne

Wymagany Python 3.12+.

```bash
python -m venv .venv \&\& source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -r requirements-dev.txt
cp .env.example .env                                  # Windows: copy .env.example .env
uvicorn app.main:app --reload
```

Sprawdzenie: http://localhost:8000/health → `{"status":"ok"}` oraz http://localhost:8000/docs.

## Testy i jakość

```bash
pytest --cov=app --cov-report=term-missing
ruff check . \&\& ruff format --check .
```

## Struktura projektu

```
app/
  domain/        reguły biznesowe bez zależności od frameworka
  services/      przypadki użycia (logika biznesowa)
  repositories/  dostęp do danych
  web/           prezentacja HTML
  api/           prezentacja REST
  config.py      konfiguracja wyłącznie ze zmiennych środowiskowych
  main.py        złożenie aplikacji
tests/           unit + integration
```

## Zasady pracy z repozytorium

* GitHub Flow: gałęzie `feature/T-xx-opis` lub `feature/US-xx-opis`, bez commitów bezpośrednio do `main`.
* Każda zmiana przez Pull Request zatwierdzony przez co najmniej jedną inną osobę, z numerem zadania w tytule.
* Sekrety (`.env`) nie trafiają do repozytorium; wzór konfiguracji to `.env.example`.



