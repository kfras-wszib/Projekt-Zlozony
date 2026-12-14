# Sprint 0 – Sprint Review

- **Data:** 2026-12-14 · **Forma:** asynchronicznie w Trello (karta „Sprint Review – Sprint 0”) · **Prowadzi:** Karol Adamski (SM)
- **Uczestnicy:** Kamil Druzgała (PO), Konrad Frąś (interesariusz), Karol Adamski, Szymon Kijanka, Maciej Drechny, Jakub Czapik
- **Cel sprintu:** Zespół gotowy do pracy, temat zatwierdzony · **Osiągnięty:** tak (bramka B1 – potwierdzenie prowadzącego na najbliższych zajęciach)
- **Tag przyrostu:** `v0.0`

## Przyrost Sprintu 0

| Element | Kto | Dowód | Decyzja PO |
|---|---|---|---|
| Repozytorium + README ze składem zespołu i rolami | Jakub | PR #1 | przyjęty |
| Szkielet aplikacji: warstwy, konfiguracja z env, `GET /health`, 3 testy | Jakub | PR #2 | przyjęty |
| CI: `lint-test` + `docker-build` przy każdym PR i pushu na `main` | Szymon | PR #3 | przyjęty |
| Dokumentacja Scrum: DoD, plan sprintów, podział pracy, backlog, szablony | Karol | PR #4 | przyjęty |
| Karta projektu | Kamil | PR #5 | przyjęty |
| Product Backlog w Trello: 21 historyjek + 5 Won't, MoSCoW, SP, kryteria akceptacji | Kamil | Trello, `product-backlog.md` | przyjęty |
| Temat i zakres MVP zaakceptowane przez interesariusza | Konrad | Trello (13.12), PR #6 | przyjęty |
| Definition of Done | Karol, Maciej | `definition-of-done.md` | przyjęty |

## Decyzja PO
Kamil Druzgała (PO): **przyrost Sprintu 0 przyjęty – z uwagami** (komentarz w Trello, 14.12).

## Uwagi / do domknięcia na początku Sprintu 1
- tag `v0.0` – po uzupełnieniu notatek (Karol)
- usunięcie `__pycache__` z repozytorium (Jakub) – **zrobione 14.12, PR #7**
- ochrona gałęzi `main` + scalenie PR #6 (Konrad) – **zrobione 14.12** (ruleset: PR + 1 approve + checki `lint-test`, `docker-build`)
- `review.md` i `retro.md` w repozytorium – uzupełnione z komentarzy w Trello (Karol) – **ten plik**
- bramka B1 – potwierdzenie tematu przez prowadzącego na najbliższych zajęciach

## Uwagi interesariusza (Konrad Frąś, z Retro)
- zamykać karty w Trello dopiero po wydarzeniu i z dowodem (link do PR / notatki)
- jedna data końca sprintu w repozytorium i w Trello

## Zmiany w Product Backlogu po Review
- US-03 Oferta z filtrami (5 SP) przeniesiona ze Sprintu 1 do Sprintu 2 (decyzja PO na Planningu S1), kategoria MoSCoW bez zmian (Must).

## Metryki
- Zaplanowane zadania: 8 · Ukończone: 8 (Sprint 0 bez story points)
- Wykres spalania: `burndown.png` (otwarte zadania na koniec dnia, wg dat przeniesienia kart do „Gotowe”)
