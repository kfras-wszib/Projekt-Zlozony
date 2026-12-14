# Sprint 1 – Sprint Planning

- **Data:** 2026-12-14 · **Forma:** asynchronicznie w Trello (karta „🎯 Sprint Planning – Sprint 1”) · **Decyzja:** Kamil Druzgała (PO)
- **Okres sprintu:** od 2026-12-14 (po Retro S0) do 2026-12-18 (Sprint Review)
- **Pojemność zespołu:** 6 osób, 5 dni · **Velocity z poprzedniego sprintu:** – (Sprint 0 bez SP)

## Cel sprintu
> Wymagania i architektura gotowe (bramka B2), użytkownik może się zarejestrować i zalogować.

Bramka **B2**: analiza wymagań i dokument architektury w `docs/`. Przyrost: tag `v0.1`.

## Wybrane pozycje backlogu

| ID | Pozycja | MoSCoW | SP | Osoby |
|---|---|---|---|---|
| – | Analiza wymagań MoSCoW (B2) | – | – | Kamil, Konrad |
| – | Dokument architektury + ADR (B2) | – | – | Szymon, Maciej, Jakub |
| US-01 | Rejestracja konta klienta | M | 3 | Szymon |
| US-02 | Logowanie / wylogowanie, role | M | 3 | Szymon |
| T-04 | Dockerfile + docker-compose (PostgreSQL) | – | – | Jakub |
| T-05 | Modele danych User/Car/Reservation + seed | – | – | Jakub, Szymon |
| T-06 | Szablon bazowy HTML, CSS, flash, CSRF | – | – | Maciej (przejęte od Szymona na Planningu) |

**Razem:** 6 SP historyjek + zadania techniczne i dokumentacja B2.

**Decyzje PO:** US-03 Oferta z filtrami (5 SP) przeniesiona do Sprintu 2 – sprint ma 5 dni, priorytetem jest bramka B2; kategoria MoSCoW bez zmian (Must), MVP nadal na koniec Sprintu 3.

## Ryzyka / zależności
- Krótki sprint (5 dni) – bramka B2 ma pierwszeństwo przed historyjkami.
- US-01 i US-02 zależą od T-05 (modele danych) i T-06 (szablon bazowy).
- Architektura powinna powstać przed implementacją historyjek (wymaganie przedmiotu).

## Działania z poprzedniej retrospektywy uwzględnione w tym sprincie
- ochrona `main` (Konrad) – zrobione 14.12
- review PR w ciągu 24 h (wszyscy, pilnuje Karol)
- jedna data końca sprintu bez przesuwania, notatki z wydarzeń tego samego dnia, Daily 2×/tydz. od każdego (Karol)
