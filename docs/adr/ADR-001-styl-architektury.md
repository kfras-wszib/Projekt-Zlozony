# ADR-001: Monolit modułowy w architekturze warstwowej (SSR + REST API)

- **Status:** propozycja (zatwierdzenie przez review PR) · **Data:** <uzupełnić po zatwierdzeniu> · **Autorzy:** Szymon Kijanka, Maciej Drechny, Jakub Czapik

## Kontekst
Sześcioosobowy zespół ma w jeden semestr zbudować działającą aplikację, którą prowadzący uruchomi
jednym poleceniem (W9). Wymagane jest oddzielenie logiki biznesowej od prezentacji i dostępu do
danych (W6) oraz możliwość podziału pracy tak, by każdy miał własny obszar kodu.

## Decyzja
Jedna aplikacja (jeden kontener) z warstwami: **prezentacja** (`web/` – HTML, `api/` – REST),
**logika biznesowa** (`services/`, `domain/`), **dostęp do danych** (`repositories/`, `models.py`).
Obie warstwy prezentacji korzystają z tych samych serwisów. Reguły domenowe (`domain/`) nie zależą
od frameworka ani bazy.

## Rozważane alternatywy
| Alternatywa | Dlaczego odrzucona |
|---|---|
| SPA (React) + osobne REST API | Dwa projekty, dwa procesy budowania, CORS; większy próg wejścia dla części zespołu. |
| Mikroserwisy (np. konta, flota, rezerwacje) | Złożone wdrożenie i spójność danych między usługami – nieproporcjonalne do skali. |
| Pełna architektura heksagonalna (porty i adaptery dla repozytoriów) | Więcej abstrakcji i kodu „klejącego”; warstwy + czysty moduł `domain` dają podobną testowalność taniej. |

## Konsekwencje
- (+) Jedno wdrożenie, prosty `docker-compose`, brak problemów z CORS.
- (+) Każda warstwa/moduł ma właściciela w zespole; reguły biznesowe testowane bez bazy.
- (+) REST API pozwala w przyszłości dodać aplikację mobilną (W-03) bez zmian w logice.
- (−) Skalowanie tylko całości (wystarczające dla małej wypożyczalni).
- (−) Interfejs HTML jest mniej „dynamiczny” niż SPA (przeładowania stron).
