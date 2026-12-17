# Dokument architektury – AutoRent

Wersja: 1.0 · Powstał w Sprincie 1, aktualizowany przy każdej zmianie architektury.
Diagramy w Mermaid (renderują się bezpośrednio na GitHubie) i odpowiadają kodowi w gałęzi `main`.

## 1. Diagramy C4

### 1.1 Diagram kontekstu (C4 poziom 1)

```mermaid
flowchart TB
    klient["👤 <b>Klient</b><br/>[Osoba]<br/>Przegląda ofertę, rezerwuje auta,<br/>zarządza swoimi rezerwacjami"]
    gosc["👤 <b>Gość</b><br/>[Osoba]<br/>Przegląda ofertę, zakłada konto"]
    prac["👤 <b>Pracownik wypożyczalni</b><br/>[Osoba]<br/>Zarządza flotą i rezerwacjami"]
    sys["<b>AutoRent</b><br/>[System oprogramowania]<br/>Rezerwacja samochodów, obsługa floty<br/>i cyklu najmu"]
    integr["⚙️ <b>Przyszły klient API</b><br/>[System zewnętrzny, opcjonalny]<br/>np. aplikacja mobilna (W-03)"]

    gosc -- "HTTPS (przeglądarka)" --> sys
    klient -- "HTTPS (przeglądarka)" --> sys
    prac -- "HTTPS (przeglądarka)" --> sys
    integr -. "REST/JSON /api/v1" .-> sys

    classDef person fill:#08427b,color:#fff,stroke:#052e56
    classDef system fill:#1168bd,color:#fff,stroke:#0b4884
    classDef ext fill:#999,color:#fff,stroke:#6b6b6b
    class klient,gosc,prac person
    class sys system
    class integr ext
```

System w tym wydaniu **nie korzysta z systemów zewnętrznych** (płatności W-01 i powiadomienia W-02
są świadomie poza zakresem). Jedyny przewidziany punkt integracji to REST API.

### 1.2 Diagram kontenerów (C4 poziom 2)

```mermaid
flowchart TB
    user["👤 Klient / Pracownik<br/>[Osoba]"]

    subgraph boundary["AutoRent – docker-compose"]
        web["<b>Aplikacja webowa</b><br/>[Kontener: Python 3.12, FastAPI, Uvicorn]<br/>Serwuje strony HTML (Jinja2)<br/>i REST API /api/v1, zawiera logikę biznesową"]
        db[("<b>Baza danych</b><br/>[Kontener: PostgreSQL 16]<br/>Użytkownicy, samochody, rezerwacje<br/>(wolumen pgdata)")]
    end

    user -- "HTTPS, HTML + formularze<br/>cookie sesji" --> web
    user -. "JSON /api/v1, /docs" .-> web
    web -- "SQL (SQLAlchemy + psycopg 3)<br/>TCP 5432" --> db

    classDef person fill:#08427b,color:#fff
    classDef container fill:#438dd5,color:#fff
    classDef dbc fill:#438dd5,color:#fff
    class user person
    class web container
    class db dbc
```

### 1.3 Diagram komponentów aplikacji (C4 poziom 3)

```mermaid
flowchart TB
    subgraph pres["Warstwa prezentacji"]
        webr["web/routes_*.py<br/>HTML (Jinja2), CSRF, flash"]
        apir["api/routes.py<br/>REST /api/v1 (JSON, OpenAPI)"]
        deps["deps.py<br/>sesja, bieżący użytkownik, role"]
    end
    subgraph logic["Warstwa logiki biznesowej"]
        svc["services/<br/>AuthService · CarService<br/>ReservationService · StatsService"]
        dom["domain/<br/>pricing · rules · enums · errors"]
        sch["schemas.py<br/>walidacja wejścia (Pydantic)"]
    end
    subgraph data["Warstwa dostępu do danych"]
        repo["repositories/<br/>UserRepository · CarRepository<br/>ReservationRepository"]
        mod["models.py<br/>User · Car · Reservation (ORM)"]
    end
    pg[("PostgreSQL")]

    webr --> deps
    apir --> deps
    webr --> svc
    apir --> svc
    webr --> sch
    apir --> sch
    svc --> dom
    svc --> repo
    repo --> mod
    mod --> pg
```

Zależności idą tylko „w dół”. Moduł `domain` nie importuje niczego z frameworka ani bazy –
dzięki temu reguły cenowe i reguły rezerwacji są testowane bez bazy danych.

## 2. Styl architektoniczny

**Monolit modułowy w architekturze warstwowej** (prezentacja → logika biznesowa → dostęp do danych)
z dwoma adapterami prezentacji: serwerowo renderowanym HTML oraz REST API. Obie warstwy prezentacji
wywołują **te same serwisy**, więc reguły biznesowe istnieją w jednym miejscu.

Uzasadnienie:
- zespół 6 osób i jeden semestr – jeden deployowalny kontener + baza to najmniejsza złożoność
  uruchomieniowa (W9), brak problemów spójności między usługami;
- wyraźne warstwy spełniają W6 i pozwalają dzielić pracę między osoby (każdy moduł ma właściciela);
- wyjątki domenowe (`NotFound`, `Conflict`, `Forbidden`…) są tłumaczone na HTTP dopiero w warstwie
  prezentacji, więc serwisy nie zależą od FastAPI.

Rozważane alternatywy (SPA + API, mikroserwisy, architektura heksagonalna) – patrz [ADR-001](adr/ADR-001-styl-architektury.md).

## 3. Model domeny i danych

### 3.1 Model domeny (diagram klas)

```mermaid
classDiagram
    direction LR

    class User {
        +int id
        +str email
        +str password_hash
        +str full_name
        +str phone
        +Role role
        +datetime created_at
    }
    class Car {
        +int id
        +str brand
        +str model
        +int year
        +str registration_number
        +CarCategory category
        +Transmission transmission
        +FuelType fuel_type
        +int seats
        +Decimal daily_price
        +CarStatus status
        +str description
        +display_name() str
    }
    class Reservation {
        +int id
        +date start_date
        +date end_date
        +Decimal total_price
        +Decimal late_fee
        +ReservationStatus status
        +str notes
        +date picked_up_at
        +date returned_at
    }

    class Role {
        <<enumeration>>
        CUSTOMER
        EMPLOYEE
    }
    class CarStatus {
        <<enumeration>>
        AVAILABLE
        IN_SERVICE
        RETIRED
    }
    class ReservationStatus {
        <<enumeration>>
        PENDING
        CONFIRMED
        REJECTED
        CANCELLED
        PICKED_UP
        COMPLETED
    }

    class AuthService {
        +register(data, role) User
        +authenticate(data) User
        +get_user(user_id) User
        +update_profile(user_id, data) User
    }
    class CarService {
        +search_offer(filter) list~Car~
        +list_fleet(filter) list~Car~
        +get(car_id) Car
        +get_offered(car_id) Car
        +create(data) Car
        +update(car_id, data) Car
        +set_status(car_id, status) Car
        +delete(car_id)
    }
    class ReservationService {
        +quote(car_id, start, end) QuoteOut
        +create(user, data) Reservation
        +list_for_user(user) list~Reservation~
        +cancel(user, reservation_id) Reservation
        +list_all(status) list~Reservation~
        +confirm(reservation_id) Reservation
        +reject(reservation_id) Reservation
        +pick_up(reservation_id) Reservation
        +return_car(reservation_id) Reservation
    }

    User "1" --> "0..*" Reservation : składa
    Car "1" --> "0..*" Reservation : dotyczy
    User ..> Role
    Car ..> CarStatus
    Reservation ..> ReservationStatus

    AuthService ..> User : zarządza
    CarService ..> Car : zarządza
    ReservationService ..> Reservation : zarządza
    ReservationService ..> Car : sprawdza dostępność
```

Enumy `CarCategory`, `Transmission` i `FuelType` pominięto dla czytelności – ich wartości są w ERD (sekcja 3.2).
Reguły cenowe (`domain/pricing.py`) i reguły rezerwacji (`domain/rules.py`) to funkcje bez stanu, a nie klasy.
`StatsService` (statystyki dla pracownika) tylko odczytuje dane i nie ma własnego modelu.

### 3.2 Model danych (ERD)

```mermaid
erDiagram
    USERS ||--o{ RESERVATIONS : "składa"
    CARS  ||--o{ RESERVATIONS : "dotyczy"

    USERS {
        int id PK
        varchar email UK "unikalny, małe litery"
        varchar password_hash "bcrypt"
        varchar full_name
        varchar phone
        varchar role "CUSTOMER | EMPLOYEE"
        timestamp created_at
    }
    CARS {
        int id PK
        varchar brand
        varchar model
        int year
        varchar registration_number UK
        varchar category "ECONOMY|COMPACT|SUV|VAN|PREMIUM"
        varchar transmission "MANUAL|AUTOMATIC"
        varchar fuel_type "PETROL|DIESEL|HYBRID|ELECTRIC"
        int seats
        numeric daily_price "10,2"
        varchar status "AVAILABLE|IN_SERVICE|RETIRED"
        text description
        timestamp created_at
    }
    RESERVATIONS {
        int id PK
        int user_id FK
        int car_id FK
        date start_date "dzień odbioru (włącznie)"
        date end_date "dzień zwrotu (wyłącznie)"
        numeric total_price "cena w chwili rezerwacji"
        numeric late_fee "opłata za spóźnienie"
        varchar status "PENDING|CONFIRMED|REJECTED|CANCELLED|PICKED_UP|COMPLETED"
        text notes
        timestamp created_at
        date picked_up_at
        date returned_at
    }
```

Indeksy: `users.email`, `cars.registration_number` (unikalne), `cars.status`, `cars.category`,
`cars.daily_price`, `reservations.user_id`, `reservations.car_id`, `reservations.status`.

**Maszyna stanów rezerwacji** (`app/domain/rules.py`, `ALLOWED_TRANSITIONS`):

```mermaid
stateDiagram-v2
    [*] --> PENDING: klient rezerwuje
    PENDING --> CONFIRMED: pracownik potwierdza
    PENDING --> REJECTED: pracownik odrzuca
    PENDING --> CANCELLED: klient / pracownik anuluje
    CONFIRMED --> PICKED_UP: wydanie auta (od dnia odbioru)
    CONFIRMED --> CANCELLED: anulowanie (klient tylko przed dniem odbioru)
    PICKED_UP --> COMPLETED: zwrot (+ ewentualna opłata za spóźnienie)
    REJECTED --> [*]
    CANCELLED --> [*]
    COMPLETED --> [*]
```

Statusy blokujące auto w terminie: `PENDING`, `CONFIRMED`, `PICKED_UP`.

## 4. Diagramy sekwencji

### 4.1 US-05 – Klient rezerwuje samochód

```mermaid
sequenceDiagram
    autonumber
    actor K as Klient
    participant W as web/routes_customer
    participant S as schemas (parse)
    participant RS as ReservationService
    participant D as domain (rules, pricing)
    participant CR as CarRepository
    participant RR as ReservationRepository
    participant DB as PostgreSQL

    K->>W: POST /cars/{id}/reserve (daty, csrf_token)
    W->>W: read_form() – weryfikacja CSRF, customer() – rola
    W->>S: parse(ReservationInput, form)
    alt dane niepoprawne
        S-->>W: ValidationFailed(field_errors)
        W-->>K: 422 + formularz z komunikatami przy polach
    end
    W->>RS: create(user, data)
    RS->>CR: get_for_update(car_id)
    CR->>DB: SELECT … FROM cars WHERE id=? FOR UPDATE
    RS->>D: validate_period(start, end, today)
    RS->>RR: count_overlapping(car, start, end, BLOCKING_STATUSES)
    RR->>DB: SELECT count(*) … start_date < end AND end_date > start
    alt termin zajęty
        RS-->>W: Conflict
        W-->>K: 409 + „Samochód jest już zarezerwowany…”
    else termin wolny
        RS->>D: calculate_price(daily_price, start, end)
        RS->>RR: add(Reservation[PENDING])
        RR->>DB: INSERT INTO reservations … + COMMIT
        RS-->>W: reservation
        W-->>K: 303 → /reservations/my + komunikat „czeka na potwierdzenie”
    end
```

### 4.2 US-11 / US-12 – Pracownik potwierdza, wydaje i przyjmuje auto

```mermaid
sequenceDiagram
    autonumber
    actor P as Pracownik
    participant W as web/routes_employee
    participant RS as ReservationService
    participant D as domain (rules, pricing)
    participant DB as PostgreSQL

    P->>W: POST /admin/reservations/{id}/confirm
    W->>W: CSRF + employee() (inaczej 403)
    W->>RS: confirm(id)
    RS->>DB: SELECT reservation
    RS->>D: ensure_transition(PENDING → CONFIRMED)
    RS->>RS: sprawdź car.status == AVAILABLE
    RS->>DB: UPDATE status=CONFIRMED + COMMIT
    W-->>P: 303 → lista + „Rezerwacja potwierdzona”

    P->>W: POST /admin/reservations/{id}/pickup
    W->>RS: pick_up(id)
    RS->>D: ensure_transition(CONFIRMED → PICKED_UP)
    alt dziś < start_date
        RS-->>W: ValidationFailed
        W-->>P: komunikat „najwcześniej w dniu rozpoczęcia najmu”
    else
        RS->>DB: UPDATE status=PICKED_UP, picked_up_at=today
    end

    P->>W: POST /admin/reservations/{id}/return
    W->>RS: return_car(id)
    RS->>D: ensure_transition(PICKED_UP → COMPLETED)
    RS->>D: calculate_late_fee(daily_price, end_date, today)
    RS->>DB: UPDATE status=COMPLETED, returned_at, late_fee
    W-->>P: komunikat (z kwotą opłaty, jeśli spóźnienie)
```

### 4.3 US-02 – Logowanie

```mermaid
sequenceDiagram
    autonumber
    actor U as Użytkownik
    participant W as web/routes_auth
    participant A as AuthService
    participant UR as UserRepository
    participant SEC as security (bcrypt)

    U->>W: POST /login (email, hasło, csrf_token)
    W->>A: authenticate(LoginInput)
    A->>UR: get_by_email(email)
    A->>SEC: verify_password(hasło, hash lub hash-atrapa)
    alt niepoprawne
        A-->>W: AuthenticationFailed
        W-->>U: 401 „Nieprawidłowy e-mail lub hasło.”
    else poprawne
        W->>W: session.clear() i zapis user_id w sesji
        W-->>U: 303 → /cars (klient) lub /admin/reservations (pracownik)
    end
```

## 5. Specyfikacja interfejsów

### 5.1 Interfejs między warstwami (serwisy)

| Serwis | Metody publiczne | Zgłaszane wyjątki |
|---|---|---|
| `AuthService` | `register(RegisterInput, role)`, `authenticate(LoginInput)`, `get_user(id)`, `update_profile(id, ProfileInput)` | `Conflict`, `AuthenticationFailed`, `NotFound` |
| `CarService` | `search_offer(CarFilter)`, `list_fleet()`, `get(id)`, `get_offered(id)`, `create(CarInput)`, `update(id, CarInput)`, `set_status(id, CarStatus)`, `delete(id)` | `NotFound`, `Conflict`, `ValidationFailed` |
| `ReservationService` | `quote(car_id, start, end)`, `create(user, ReservationInput)`, `list_for_user(user)`, `cancel(user, id)`, `list_all(status)`, `confirm(id)`, `reject(id)`, `pick_up(id)`, `return_car(id)` | `NotFound`, `Conflict`, `Forbidden`, `ValidationFailed` |
| `StatsService` | `summary() -> Stats` | – |

Mapowanie wyjątków na HTTP (`app/main.py`): `ValidationFailed` 422 · `AuthenticationFailed` 401 ·
`Forbidden` 403 · `NotFound` 404 · `Conflict` 409. Odpowiedź błędu API:
`{"detail": "komunikat", "errors": {"pole": "komunikat przy polu"}}`.

### 5.2 REST API `/api/v1`

Pełna, generowana automatycznie dokumentacja OpenAPI: `GET /docs` (Swagger UI) i `GET /openapi.json`.
Uwierzytelnianie: cookie sesji `autorent_session` ustawiane przez `/auth/login`.

| Metoda | Ścieżka | Rola | Wejście | Odpowiedź (sukces) | Błędy |
|---|---|---|---|---|---|
| POST | `/api/v1/auth/register` | – | `RegisterInput` {email, password, full_name, phone} | 201 `UserOut` + sesja | 409, 422 |
| POST | `/api/v1/auth/login` | – | `LoginInput` {email, password} | 200 `UserOut` + sesja | 401, 422 |
| POST | `/api/v1/auth/logout` | – | – | 204 | – |
| GET | `/api/v1/auth/me` | zalogowany | – | 200 `UserOut` | 401 |
| GET | `/api/v1/cars` | – | query: category, transmission, max_price, min_seats, start_date, end_date, sort | 200 `CarOut[]` (tylko dostępne) | 422 |
| GET | `/api/v1/cars/{car_id}` | – | – | 200 `CarOut` | 404 |
| GET | `/api/v1/cars/{car_id}/quote` | – | query: start_date, end_date | 200 `QuoteOut` {days, total_price, discount_applied} | 404, 422 |
| POST | `/api/v1/reservations` | klient | `ReservationInput` {car_id, start_date, end_date, notes} | 201 `ReservationOut` | 401, 403, 404, 409, 422 |
| GET | `/api/v1/reservations/my` | klient | – | 200 `ReservationOut[]` | 401, 403 |
| POST | `/api/v1/reservations/{id}/cancel` | właściciel / pracownik | – | 200 `ReservationOut` | 403, 404, 409 |
| GET | `/api/v1/admin/cars` | pracownik | – | 200 `CarOut[]` (cała flota) | 401, 403 |
| POST | `/api/v1/admin/cars` | pracownik | `CarInput` | 201 `CarOut` | 409, 422 |
| PUT | `/api/v1/admin/cars/{car_id}` | pracownik | `CarInput` | 200 `CarOut` | 404, 409, 422 |
| PATCH | `/api/v1/admin/cars/{car_id}/status` | pracownik | `{status}` | 200 `CarOut` | 404, 422 |
| DELETE | `/api/v1/admin/cars/{car_id}` | pracownik | – | 204 | 404, 409 (ma rezerwacje) |
| GET | `/api/v1/admin/reservations` | pracownik | query: status | 200 `ReservationOut[]` | 401, 403 |
| POST | `/api/v1/admin/reservations/{id}/confirm` | pracownik | – | 200 `ReservationOut` | 404, 409 |
| POST | `/api/v1/admin/reservations/{id}/reject` | pracownik | – | 200 `ReservationOut` | 404, 409 |
| POST | `/api/v1/admin/reservations/{id}/pickup` | pracownik | – | 200 `ReservationOut` | 404, 409, 422 |
| POST | `/api/v1/admin/reservations/{id}/return` | pracownik | – | 200 `ReservationOut` (z `late_fee`) | 404, 409 |
| GET | `/api/v1/admin/stats` | pracownik | – | 200 {cars_by_status, reservations_by_status, revenue_total, utilization_percent, top_cars} | 401, 403 |
| GET | `/health` | – | – | 200 `{"status":"ok"}` | – |

### 5.3 Interfejs HTML (warstwa prezentacji)

| Ścieżka | Rola | Funkcja |
|---|---|---|
| `GET/POST /register`, `GET/POST /login`, `POST /logout` | – | konto i sesja |
| `GET/POST /profile` | zalogowany | edycja danych (US-18) |
| `GET /cars`, `GET /cars/{id}` | – | oferta, filtry, szczegóły |
| `POST /cars/{id}/reserve` | klient | rezerwacja |
| `GET /reservations/my`, `POST /reservations/{id}/cancel` | klient | moje rezerwacje |
| `GET /admin/cars`, `GET/POST /admin/cars/new`, `GET/POST /admin/cars/{id}/edit`, `POST /admin/cars/{id}/status`, `POST /admin/cars/{id}/delete` | pracownik | CRUD floty |
| `GET /admin/reservations`, `POST /admin/reservations/{id}/{confirm\|reject\|pickup\|return\|cancel}` | pracownik | obsługa rezerwacji |
| `GET /admin/stats` | pracownik | statystyki |

## 6. Stos technologiczny

| Element | Wybór | Uzasadnienie |
|---|---|---|
| Język | **Python 3.12** | Znany całemu zespołowi z zajęć; czytelny – każdy jest w stanie wyjaśnić kod na odbiorze. |
| Framework web | **FastAPI** | Walidacja przez Pydantic, automatyczna dokumentacja OpenAPI (US-16), system zależności upraszczający autoryzację, `TestClient` do testów integracyjnych. ([ADR-002](adr/ADR-002-stos-technologiczny.md)) |
| Szablony UI | **Jinja2** (SSR) | Brak osobnego projektu frontendowego i procesu budowania; formularze działają bez JavaScriptu. |
| ORM | **SQLAlchemy 2** | Dojrzały, niezależny od bazy – produkcyjnie PostgreSQL, w testach SQLite w pamięci. |
| Baza danych | **PostgreSQL 16** | Relacyjne dane z kluczami obcymi, transakcje i blokady wierszy (`SELECT … FOR UPDATE`) przeciw podwójnym rezerwacjom. ([ADR-003](adr/ADR-003-baza-danych.md)) |
| Hashowanie haseł | **bcrypt** (cost 12) | Standard dla haseł; wolne, z solą – odporne na ataki słownikowe (W10). |
| Sesje | **Starlette SessionMiddleware** (podpisane cookie) | Prosta obsługa HTML i API jednym mechanizmem. ([ADR-004](adr/ADR-004-uwierzytelnianie.md)) |
| Testy | **pytest**, **pytest-cov**, **httpx/TestClient** | Testy jednostkowe i integracyjne, raport pokrycia w CI. |
| Styl kodu | **ruff** (lint + format) | Jedno szybkie narzędzie zamiast flake8 + black + isort. |
| Uruchomienie | **Docker + docker-compose** | Jedno polecenie na czystym środowisku (W9). |
| CI | **GitHub Actions** | Repozytorium i tablica na GitHubie; lint, testy, próg pokrycia, build obrazu przy każdym PR. |

## 7. Zapisy decyzji architektonicznych (ADR)

| ADR | Decyzja |
|---|---|
| [ADR-001](adr/ADR-001-styl-architektury.md) | Monolit modułowy w architekturze warstwowej z SSR + REST API |
| [ADR-002](adr/ADR-002-stos-technologiczny.md) | Python + FastAPI + Jinja2 |
| [ADR-003](adr/ADR-003-baza-danych.md) | PostgreSQL + SQLAlchemy, schemat tworzony przez `create_all` |
| [ADR-004](adr/ADR-004-uwierzytelnianie.md) | Sesja w podpisanym cookie zamiast JWT, CSRF dla formularzy |
| [ADR-005](adr/ADR-005-zapobieganie-podwojnym-rezerwacjom.md) | Zapobieganie podwójnym rezerwacjom: walidacja w serwisie + blokada wiersza |

## 8. Realizacja wymagań niefunkcjonalnych

| NFR | Jak zrealizowano |
|---|---|
| NFR-01 Wydajność | Dostępność liczona jednym zapytaniem SQL z podzapytaniem `NOT EXISTS` (bez pętli w Pythonie); indeksy na `cars.status`, `cars.category`, `cars.daily_price`, `reservations.car_id`, `reservations.status`. Test na 1000 rekordach. |
| NFR-02 Bezpieczeństwo haseł | `app/security.py`: bcrypt z solą, cost 12; hash nigdy nie trafia do odpowiedzi (`UserOut` go nie zawiera). Sekrety (`SECRET_KEY`, hasło bazy, hasła kont demo) tylko w zmiennych środowiskowych; `.env` w `.gitignore`, w repo jest wyłącznie `.env.example`. Logowanie dla nieistniejącego konta porównuje hasło z hashem-atrapą, więc czas odpowiedzi nie zdradza, czy e-mail istnieje. |
| NFR-03 Autoryzacja | Zależności `customer()/employee()` (HTML) i `api_customer()/api_employee()` (API) przy każdym chronionym endpoincie; serwisy dodatkowo sprawdzają właściciela rezerwacji. Po zalogowaniu sesja jest czyszczona (ochrona przed session fixation). Cookie `SameSite=Lax`, `HttpOnly`, opcjonalnie `Secure` (`SESSION_HTTPS_ONLY`). Każdy formularz POST zawiera token CSRF porównywany `secrets.compare_digest`. Jinja2 automatycznie escapuje dane (ochrona przed XSS), ORM parametryzuje zapytania (ochrona przed SQL injection). |
| NFR-04 Użyteczność | Rezerwacja: oferta → szczegóły → „Zarezerwuj” (3 kroki). Funkcja `polish_errors()` tłumaczy każdy błąd walidacji na komunikat po polsku przy polu; formularz zachowuje wpisane dane. |
| NFR-05 Dostępność | Każde pole ma `<label for>`, błędy powiązane przez `aria-describedby` i `aria-invalid`, komunikaty w `role="alert"`, link „Przejdź do treści”, widoczny fokus; paleta kolorów dobrana pod kontrast ≥ 4,5:1; układ oparty na CSS Grid z `auto-fill`, działa od 360 px. |
| NFR-06 Niezawodność | PostgreSQL z wolumenem `pgdata`; healthcheck bazy i `depends_on: service_healthy`; seed danych demo tylko przy pustej bazie (restart nie dubluje danych). |
| NFR-07 Utrzymywalność | Warstwy z jednym kierunkiem zależności; `ruff` w CI; `--cov-fail-under=60` dla `app/domain` i `app/services`. |
| NFR-08 Przenośność | `Dockerfile` + `docker-compose.yml`; konfiguracja wyłącznie ze zmiennych środowiskowych; `make up`. |
