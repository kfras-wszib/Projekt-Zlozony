# Definition of Done

Ustalona w Sprincie 0. Zespół może ją rozszerzać, nie może zawężać minimum z wymagań przedmiotu.
Zmiany DoD zapisujemy na dole pliku (data, sprint, powód).

Historyjka / zadanie jest **Done**, gdy:

1. Kod spełnia **wszystkie kryteria akceptacji** historyjki (docs/02-analiza-wymagan.md, sekcja 4).
2. Zmiana przeszła przez **pull request** zatwierdzony przez **co najmniej 1 inną osobę**; komentarze z review rozwiązane.
3. Dla nowej logiki są **testy**, a **wszystkie testy przechodzą**.
4. **Pipeline CI jest zielony**: `ruff check`, `ruff format --check`, testy, pokrycie logiki ≥ 60%, build obrazu Docker.
5. **Dokumentacja zaktualizowana**, jeśli zmiana jej dotyczy (README, analiza wymagań, diagramy/ADR w docs/).
6. Funkcja **zaprezentowana i zaakceptowana przez Product Ownera** (status „Done” na tablicy ustawia PO).

Rozszerzenia zespołu:

7. Commit i PR zawierają identyfikator zadania (np. `US-05`, `#14`).
8. Komunikaty dla użytkownika są po polsku; brak sekretów w kodzie.
9. Funkcja sprawdzona ręcznie na PostgreSQL (`docker compose up`) przed tagiem wersji.

## Historia zmian DoD

| Data | Sprint | Zmiana | Powód |
|---|---|---|---|
| 2026-12-09 | S0 | Pierwsza wersja: minimum z wymagań + rozszerzenia 7–9 | Propozycja SM (Karol Adamski), zaakceptowana przez Macieja Drechnego (SMS) – czeka na potwierdzenie w Trello |
