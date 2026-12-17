# ADR-002: Python 3.12 + FastAPI + Jinja2

- **Status:** propozycja (zatwierdzenie przez review PR) · **Data:** <uzupełnić po zatwierdzeniu> · **Autorzy:** Szymon Kijanka, Maciej Drechny, Jakub Czapik

## Kontekst
Każdy członek zespołu musi programować i umieć wyjaśnić kod na odbiorze. Potrzebna jest walidacja
danych z czytelnymi komunikatami (W5), dokumentacja API (US-16) i łatwe testy integracyjne (W7).

## Decyzja
Python 3.12, **FastAPI** (routing, wstrzykiwanie zależności, OpenAPI), **Pydantic** (walidacja),
**Jinja2** (szablony HTML renderowane po stronie serwera), **pytest** + `TestClient`.

## Rozważane alternatywy
| Alternatywa | Dlaczego odrzucona |
|---|---|
| Django | Dużo „magii” i konwencji (admin, ORM, formularze) – trudniej pokazać własną warstwę logiki biznesowej; panel admina zrobiłby za nas część CRUD. |
| Flask | Brak wbudowanej walidacji i OpenAPI – trzeba by dobierać i spinać wiele rozszerzeń. |
| Java + Spring Boot | Najlepiej poznany tylko przez część zespołu; dłuższy start i więcej konfiguracji. |
| Node.js + Express | Brak dominującej znajomości w zespole; walidację i dokumentację API trzeba składać samodzielnie. |

## Konsekwencje
- (+) Dokumentacja OpenAPI bez dodatkowej pracy (`/docs`).
- (+) Te same schematy Pydantic walidują formularze HTML i JSON API.
- (−) Komunikaty Pydantic są po angielsku – potrzebna własna funkcja `polish_errors()`.
- (−) Jinja2 nie daje interaktywności SPA (akceptowalne dla zakresu).
