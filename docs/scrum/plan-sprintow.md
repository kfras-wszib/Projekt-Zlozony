# Plan sprintów

6 sprintów: Sprint 0 (4.12–14.12) i Sprint 1 (14.12–18.12) skrócone, pozostałe po 2 tygodnie.
> Zmiana: koniec Sprintu 0 przesunięty z 11.12 na 14.12 (decyzja zespołu); od Sprintu 1 data końca sprintu nie jest przesuwana (działanie z Retro S0).
> Zmiana 18.12 (Planning S2, decyzja PO): koniec Sprintu 2 ustalony na 3.01.2027 zamiast 1.01 (Nowy Rok); koniec Sprintu 3 (MVP, B3) bez zmian – 15.01.
Sprinty następują bezpośrednio po sobie – w dniu końca sprintu kolejno: Sprint Review → Retrospektywa → Sprint Planning następnego sprintu.
Odbiór w tygodniach 11–12 (13.02–26.02.2027). **MVP (cały zakres Must have) działa na koniec Sprintu 3, czyli 15.01.**
Bramki sprawdza zespół na Sprint Review – decyzję podejmuje PO, dowodem są pliki w repozytorium i karty w Trello (prowadzący nie uczestniczy w Review – ustalenie z prowadzącym, 18.12); niezaliczona bramka → brakujące elementy na początek kolejnego sprintu.
Jeśli semestr jest krótszy, łączymy Sprinty 4 i 5.

Pojemność: 6 osób; prognozowane velocity ok. 12–16 SP na sprint implementacyjny (weryfikowane po S1–S2).

| Sprint | Tygodnie | Cel sprintu | Zakres | Tag | Bramka |
|---|---|---|---|---|---|
| **S0** | 1 (4.12–14.12) | Zespół gotowy do pracy, temat zatwierdzony | Karta projektu, role, DoD, repozytorium z ochroną `main`, tablica, T-01–T-03 (szkielet + CI) | `v0.0` | **B1:** temat i karta projektu zatwierdzone |
| **S1** | 2 (14.12 po Retro S0 – 18.12) | Wymagania i architektura gotowe, użytkownik może się zarejestrować i zalogować | Analiza wymagań, dokument architektury + ADR, T-04–T-06, US-01, US-02 (6 SP) – decyzja PO na Planningu 14.12: US-03 przeniesiona do S2 | `v0.1` | **B2:** analiza wymagań i architektura w `docs/` |
| **S2** | 3–4 (18.12 po Retro S1 – 3.01) | Klient może zarezerwować wolne auto | US-03, US-08, US-04, US-05, US-06, US-09 (25 SP) | `v0.2` | – |
| **S3** | 5–6 (3.01 po Retro S2 – 15.01) | MVP: pełny cykl rezerwacji z obsługą pracownika | US-07, US-10, US-11, T-07; stabilizacja, testy integracyjne (11 SP) | `v0.3` | **B3:** cały zakres M działa (MVP) |
| **S4** | 7–8 (15.01–29.01) | Pełna obsługa najmu i API | US-12, US-13, US-14, US-15, US-16 (15 SP) | `v0.4` | – |
| **S5** | 9–10 (29.01–12.02) | Produkt gotowy do odbioru | US-17, US-20, US-18, US-21, US-19 (13 SP), T-08, poprawki z Review | `v1.0` | Odbiór końcowy (13.02–26.02) |

> S2 ma najwięcej punktów, bo w S1 zespół poświęca czas na analizę i architekturę. Jeśli velocity z S1
> okaże się niższe, PO przesuwa US-09 (i ewentualnie US-06) do S3 (bez zmiany kategorii MoSCoW).

## Rozbicie Sprintu 2 na zadania (przykład dla Sprint Backlogu)

| Historyjka | Zadania | Osoba |
|---|---|---|
| US-08 Dodanie auta | schemat `CarInput` + walidacja · `CarService.create` + testy · formularz `admin/car_form.html` · endpoint API `POST /admin/cars` | Dev E |
| US-04 Dostępność | warunek nakładania w `rules.py` + testy · zapytanie `NOT EXISTS` w `CarRepository.search` · pola dat w filtrze oferty | Dev A |
| US-05 Rezerwacja | `pricing.calculate_price` + testy · `rules.validate_period` + testy · `ReservationService.create` (blokada wiersza, kolizje) · formularz w `car_detail.html` · `POST /api/v1/reservations` · ADR-005 | Dev D (+ Dev C review) |
| US-06 Moje rezerwacje | `ReservationRepository.list_for_user` · szablon `my_reservations.html` · `GET /api/v1/reservations/my` | Dev D |
| US-09 Edycja auta | `CarService.update` (unikalność rejestracji) + testy · formularz edycji | Dev E |
| Wspólne | aktualizacja diagramów sekwencji i ERD · test integracyjny przepływu rezerwacji | Dev F, Dev E |

## Wydarzenia w każdym sprincie

| Wydarzenie | Kiedy | Ślad (gdzie) |
|---|---|---|
| Sprint Planning | 1. dzień sprintu | karta „🎯 Sprint Planning” w Trello (cel w nazwie listy sprintu) i `sprinty/sprint-N/planning.md` |
| Daily Scrum | min. 2× w tygodniu (np. pon. i czw.), asynchronicznie na Teams/Discordzie | wpisy wg `szablony/daily.md`; eksport na koniec sprintu do `sprinty/sprint-N/daily.md` |
| Backlog Refinement | w połowie sprintu (~30 min) | zaktualizowane SP i kryteria akceptacji w issue |
| Sprint Review | ostatni dzień, na zajęciach | `sprinty/sprint-N/review.md` (uwagi interesariusza) |
| Retrospektywa | po Review | `sprinty/sprint-N/retro.md` – zaczynamy od sprawdzenia działań z poprzedniej |
| Po sprincie | – | tag `v0.N`, eksport backlogu `backlog.csv`, wykres `burndown.png`, aktualizacja `velocity.csv` |
