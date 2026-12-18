# Sprint 1 – Sprint Review

- **Data:** 2026-12-18 · **Forma:** na żywo · **Prowadzi:** Karol Adamski (SM)
- **Uczestnicy:** Kamil Druzgała (PO), Konrad Frąś (interesariusz), Karol Adamski, Szymon Kijanka, Maciej Drechny, Jakub Czapik – 6/6
- **Cel sprintu:** Wymagania i architektura gotowe (bramka B2), użytkownik może się zarejestrować i zalogować · **Osiągnięty:** tak
- **Tag przyrostu:** `v0.1` · **Bramka B2:** zaliczona (decyzja PO; prowadzący nie uczestniczy w Review)

## Przyrost Sprintu 1

| Element | Kto | Dowód | Decyzja PO |
|---|---|---|---|
| Analiza wymagań MoSCoW: persony, 21 historyjek + 5 Won't, GWT, 9 NFR, diagram przypadków użycia (B2) | Kamil, Konrad | `docs/02-analiza-wymagan.md`, PR #12 | przyjęty |
| Dokument architektury (C4 1–3, diagram klas, ERD, sekwencje) + ADR-001–005 (B2) | Maciej, Jakub | `docs/03-architektura.md`, `docs/adr/`, PR #13 | przyjęty |
| T-04 docker-compose: PostgreSQL 16, healthcheck, wolumen | Jakub | PR #10 | przyjęty |
| T-05 modele User/Car/Reservation + seed danych demo | Jakub | PR #11 | przyjęty |
| T-06 szablon bazowy HTML/CSS, komunikaty flash, CSRF | Maciej | PR #9 | przyjęty |
| US-01 Rejestracja konta klienta (3 SP) | Szymon | PR #14 | przyjęty |
| US-02 Logowanie / wylogowanie, role (3 SP) | Szymon | PR #15 | przyjęty |

Jakość na `main` po sprincie: CI zielone (`lint-test`, `docker-build`), 54 testy, pokrycie 98%, ruff bez uwag.

## Decyzja PO
Kamil Druzgała (PO): **przyrost Sprintu 1 przyjęty w całości** (7/7 pozycji), bramka B2 zaliczona.

## Uwagi interesariusza
- Konrad (17.12, review PR #12): dodać kryterium do US-10 – auto z przyszłymi aktywnymi rezerwacjami nie może zostać wycofane (nieblokujące).
- demo US-01/US-02 (18.12): brak uwag

## Niezrealizowane (wracają do backlogu)
- brak

## Zmiany w Product Backlogu po Review
- brak zmian priorytetów MoSCoW
- do decyzji PO: dopisanie kryterium akceptacji do US-10 (uwaga Konrada z 17.12)

## Metryki
- Zaplanowane SP: 6 · Ukończone SP (velocity): 6 – `velocity.csv`, `velocity.png`
- Wykres spalania: `burndown.png` – 6 SP do 16.12, oba US scalone 17.12 wieczorem
