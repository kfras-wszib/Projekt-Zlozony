# ADR-003: PostgreSQL + SQLAlchemy; schemat tworzony przy starcie

- **Status:** propozycja (zatwierdzenie przez review PR) · **Data:** <uzupełnić po zatwierdzeniu> · **Autorzy:** Szymon Kijanka, Maciej Drechny, Jakub Czapik

## Kontekst
Dane są relacyjne (użytkownik – rezerwacja – samochód) i wymagają spójności: rezerwacja musi
wskazywać istniejące auto i użytkownika, a dwie rezerwacje nie mogą zająć tego samego auta w tym
samym czasie. Dane muszą przetrwać restart (W2). Testy mają działać szybko i bez serwera bazy.

## Decyzja
- Produkcyjnie **PostgreSQL 16** w kontenerze z wolumenem `pgdata`.
- **SQLAlchemy 2** (ORM) + sterownik **psycopg 3**; w testach **SQLite w pamięci**.
- Schemat tworzony przez `Base.metadata.create_all()` przy starcie aplikacji.
- Kwoty jako `NUMERIC(10,2)` / `Decimal` (bez błędów zaokrągleń typu float).
- Enumy zapisywane jako `VARCHAR` z walidacją (łatwiejsza zmiana listy wartości niż natywny ENUM).

## Rozważane alternatywy
| Alternatywa | Dlaczego odrzucona |
|---|---|
| MongoDB | Brak kluczy obcych i transakcji wielodokumentowych „z pudełka” – trudniej zagwarantować spójność rezerwacji. |
| MySQL / MariaDB | Równie dobra opcja; PostgreSQL wybrany ze względu na znajomość w zespole i lepsze wsparcie typów. |
| SQLite także produkcyjnie | Słabe wsparcie współbieżnych zapisów i blokad wierszy. |
| Migracje Alembic od początku | Dodatkowe narzędzie i pliki migracji; schemat w tym wydaniu jest mały i stabilny. |

## Konsekwencje
- (+) Integralność referencyjna i transakcje; blokada `FOR UPDATE` przy rezerwacji (ADR-005).
- (+) Szybkie testy na SQLite.
- (−) `create_all` nie zmienia istniejących tabel – zmiana schematu po wdrożeniu wymaga
  `docker compose down -v` lub dodania Alembic (zapisane jako dług techniczny).
- (−) Różnice SQLite/PostgreSQL (np. `FOR UPDATE` ignorowane w SQLite) – scenariusz uruchamiany ręcznie na PostgreSQL przed każdym tagiem wersji.
