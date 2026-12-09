# Podział pracy i wprowadzanie kodu do repozytorium

Każdy musi mieć widoczne commity i PR-y, a ocena indywidualna zależy od historii commitów i zadań.
Dlatego kod jest podzielony na obszary z jednym właścicielem, a każdy obszar trafia do `main`
**przyrostowo, w sprincie zaplanowanym w backlogu, przez PR z review innej osoby**.

## Właściciele obszarów

Oznaczenia w backlogu: **Dev A** – Kamil Druzgała · **Dev B** – Karol Adamski · **Dev C** – Szymon Kijanka · **Dev D** – Maciej Drechny · **Dev E** – Jakub Czapik · **Dev F** – Konrad Frąś

| Osoba | Rola | Historyjki | Pliki (główne) | Testy |
|---|---|---|---|---|
| Dev A | Product Owner | US-03, US-04, US-15, US-19 | `services/car_service.py` (`search_offer`), `repositories/cars.py` (`search`), `web/routes_customer.py` (`/cars`), `templates/cars_list.html`, `car_detail.html` | `test_services.py` (oferta), `test_persistence_and_performance.py` (wydajność) |
| Dev B | Scrum Master | T-01, T-03, US-18 (programuje w mniejszym zakresie – główne zadanie to proces Scrum) | `.github/` (CI, szablon PR), `web/routes_auth.py` + `templates/profile.html` (profil) | testy profilu w `test_web.py` |
| Dev C | Developer | US-01, US-02, US-16, T-06 | `security.py`, `services/auth_service.py`, `deps.py`, `web/common.py`, `web/routes_auth.py`, `templates/base.html`, `login.html`, `register.html`, `static/style.css`, `api/routes.py` | `test_security_and_schemas.py`, `test_web.py` (logowanie, CSRF), `test_api.py` (OpenAPI, CRUD API) |
| Dev D | Developer | US-05, US-06, US-07, US-13, US-21 | `domain/pricing.py`, `domain/rules.py`, `services/reservation_service.py` (część klienta), `repositories/reservations.py`, `templates/my_reservations.html` | `test_pricing.py`, `test_rules.py`, `test_services.py` (rezerwacje) |
| Dev E | Developer | T-02, T-04, US-08, US-09, US-10, US-14 | `main.py`, `config.py`, `database.py`, `Dockerfile`, `docker-compose.yml`, `models.py`, `schemas.py` (`CarInput`), `services/car_service.py` (CRUD), `web/routes_employee.py` (flota), `templates/admin/cars.html`, `car_form.html`, `seed.py` | `test_services.py` (CRUD floty) |
| Dev F | Interesariusz | US-11, US-12, US-17, US-20, T-07 | `services/reservation_service.py` (część pracownika), `services/stats_service.py`, `web/routes_employee.py` (rezerwacje, statystyki), `templates/admin/reservations.html`, `stats.html` | `test_api.py` (przepływ end-to-end, autoryzacja), `test_persistence_and_performance.py` (restart) |

Dokumentację dzielimy tak samo: analizę wymagań prowadzi PO (Dev A) z Interesariuszem (Dev F),
architekturę i ADR – Dev C, D i E, dokumentację Scrum – SM (Dev B).

## Przepływ pracy (GitHub Flow)

```bash
git switch main && git pull
git switch -c feature/US-05-rezerwacja
# ... praca, małe commity:
git commit -m "US-05: walidacja terminu rezerwacji (#14)"
git push -u origin feature/US-05-rezerwacja
# PR na GitHubie: tytuł "US-05: Rezerwacja z wyliczeniem ceny", w opisie "Closes #14"
# review i zatwierdzenie przez inną osobę, zielone CI -> "Squash and merge" lub "Merge"
```

Na koniec sprintu (po akceptacji PO na Review):

```bash
git switch main && git pull
git tag -a v0.2 -m "Sprint 2: klient może zarezerwować wolne auto"
git push origin v0.2
```

## Kolejność wprowadzania kodu (zgodna z planem sprintów)

| Sprint | PR (przykładowe) |
|---|---|
| S0 | szkielet aplikacji + `/health` (E) · CI (B) · szablon PR (B) |
| S1 | Docker + PostgreSQL (E) · modele i seed (E) · bezpieczeństwo, rejestracja, logowanie (C) · szablony bazowe i CSS (C) · oferta z filtrami (A) |
| S2 | CRUD: dodawanie i edycja auta (E) · dostępność w terminie (A) · reguły i ceny (D) · rezerwacja (D) · moje rezerwacje (D) |
| S3 | anulowanie (D) · usuwanie/wycofanie auta (E) · potwierdzanie/odrzucanie (F) · testy integracyjne (F) |
| S4 | wydanie/zwrot (F) · rabat (D) · status serwisu (E) · szczegóły auta (A) · REST API + OpenAPI (C) |
| S5 | statystyki i opłata za spóźnienie (F) · profil (B) · wycena API (D) · sortowanie (A) |

## Zasady

- Każdy PR ≤ ~400 linii zmian, z testami do nowej logiki; review robi osoba z innego obszaru.
- Każdy musi rozumieć swój kod i umieć go wyjaśnić na odbiorze (zasada 11 wymagań) – przed odbiorem
  robimy wewnętrzną sesję „przejdź przez swój moduł” (po 10 min na osobę).
- Użycie narzędzi AI (w tym do przygotowania szkieletu kodu i dokumentacji) odnotowujemy w raporcie końcowym, sekcja 5.
- Kod zapożyczony (np. ze Stack Overflow) oznaczamy komentarzem ze źródłem.
