# Konfiguracja narzędzi (GitHub + Trello)

## 1. Repozytorium
1. Utwórz repozytorium (np. `autorent`), dodaj wszystkich członków zespołu i prowadzącego.
2. **Settings → Branches → Add branch ruleset** dla `main`:
   - Require a pull request before merging, **Required approvals: 1**
   - Require status checks to pass: `lint-test`, `docker-build`
   - Block force pushes
3. **Settings → Actions → General**: zezwól na Actions (CI uruchomi się przy każdym PR).

## 2. Tablica Scrum – Trello

Tablica **„Wypożyczalnia Samochodów”** (dostęp: cały zespół + prowadzący).

| Lista | Zawartość |
|---|---|
| 📌 Informacje o projekcie | zespół i role, harmonogram i bramki, Definition of Done, wymagania W1–W10 |
| Product Backlog | historyjki US-xx i zadania T-xx uporządkowane przez PO; etykieta MoSCoW, SP w tytule, kryteria akceptacji w opisie |
| Sprint N (daty) · Cel: … | Sprint Backlog bieżącego sprintu – cel sprintu w nazwie listy, karta „🎯 Sprint Planning”, Daily, Review, Retro |
| W trakcie → Code review / PR → Gotowe | przepływ pracy; do „Gotowe” tylko po spełnieniu DoD |

Etykiety: 🔴 Must have · 🟠 Should have · 🟡 Could have · ⚫ Won't have · 🔵 Techniczne.

Zasady:
- każda karta ma przypisaną osobę i termin; numer karty (US-xx / T-xx) jest w nazwie gałęzi, commitach i tytule PR,
- na Sprint Planning PO przenosi wybrane karty z „Product Backlog” na listę nowego sprintu,
- Daily: komentarze na karcie „Daily Scrum – wpisy Sprintu N”,
- Backlog Refinement: aktualizacja SP i kryteriów akceptacji bezpośrednio w kartach.

## 3. Eksport na koniec sprintu
- menu tablicy → **Drukuj, eksportuj i udostępnij → Eksportuj jako JSON** (lub zrzut ekranu listy „Product Backlog”)
  → `docs/scrum/sprinty/sprint-N/`,
- `burndown.csv` uzupełniany przez SM (data, pozostałe SP) → `python scripts/burndown.py docs/scrum/sprinty/sprint-N`,
- wiersz w `docs/scrum/velocity.csv` → `python scripts/velocity.py docs/scrum/velocity.csv`.
