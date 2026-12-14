# Sprint 0 – Retrospektywa

- **Data:** 2026-12-14 · **Forma:** asynchronicznie w Trello (karta „Retrospektywa – Sprint 0”), Continue / Start / Stop
- **Prowadzi:** Karol Adamski (SM) · **Wpisy:** 6/6 osób (Karol, Kamil, Konrad, Szymon, Maciej, Jakub)

## 1. Przegląd działań z poprzedniej retrospektywy
– (pierwszy sprint)

## 2. Co działało dobrze (Continue)
- praca przez gałęzie i PR-y z review innej osoby, numer zadania w tytule PR (Szymon, Kamil, Konrad, Jakub)
- statusy i linki do PR na kartach w Trello (Karol, Jakub)
- Definition of Done i podział pracy ustalone na początku (Maciej)
- CI z linterem i testami od pierwszych dni (Maciej, Szymon)
- dokumentacja Scrum i szablony przygotowane z góry, przypomnienia SM (Konrad, Kamil)

## 3. Co poprawić (Start / Stop)
- **brak ochrony `main`** – PR dało się scalić bez zatwierdzenia (Szymon, Jakub, Konrad)
- **review czekało** na osoby online o innych porach (Jakub, Maciej)
- **przesuwanie końca sprintu** 11.12 → 13.12 → 14.12 i różne daty w repo i w Trello (Karol, Kamil, Konrad)
- **Daily i notatki z wydarzeń odkładane** na później (Maciej, Konrad)
- karty przenoszone do „Gotowe”, zanim wszystkie punkty z opisu były zrobione, i karty zostawiane w „Code review / PR” po scaleniu (Karol, Kamil, Konrad)
- pliki generowane (`__pycache__`) trafiły do repo (Szymon, Jakub)
- na Trello podano wyniki testów z wersji referencyjnej zamiast z naszego repo (Szymon) – skorygowane 14.12
- repozytorium założone późno (Jakub)

## 4. Działania na Sprint 1

| Działanie | Właściciel | Jak sprawdzimy |
|---|---|---|
| Ochrona `main`: PR + 1 approve + zielone CI | Konrad | ustawienia repo – **zrobione 14.12** |
| Review PR w ciągu 24 h od prośby | wszyscy (pilnuje Karol) | czas od otwarcia PR do approve na GitHubie |
| Jedna data końca sprintu (repo = Trello) bez przesuwania; notatki z Review/Retro tego samego dnia; Daily 2×/tydz. od każdego | Karol | karta Daily, pliki w `docs/scrum/sprinty/sprint-1/` |

**Dodatkowo:** sekcja „Jak pushować” w README (Szymon); `git status` przed commitem, bez `git add .` (każdy).

Retrospektywa Sprintu 1 zaczyna się od sprawdzenia tych działań.
